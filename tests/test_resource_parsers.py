"""qsm_ci/resources.py — the `<engine> stats` field parsers (#235, #236).

These turn docker/podman text into the peak-memory and CPU-core numbers the leaderboard publishes.
They are deliberately total: profiling must never perturb or sink the run it measures, so anything
unparseable has to come back as None (a skipped sample) rather than raise inside the sampler thread.
"""
from __future__ import annotations

import pytest

from qsm_ci.resources import _parse_bytes, _parse_cpu_perc, _parse_mem_usage


@pytest.mark.parametrize("tok,expected", [
    ("0B", 0.0),
    ("512B", 512.0),
    ("1.5KB", 1500.0),
    ("2MB", 2e6),
    ("1.2GB", 1.2e9),
    ("3TB", 3e12),
    # docker's default is binary units, and the 7.4% gap between GB and GiB is the difference
    # between an honest peak-RSS figure and one that quietly understates a 30 GiB method.
    ("1KiB", 1024.0),
    ("1MiB", 1024.0 ** 2),
    ("1.5GiB", 1.5 * 1024 ** 3),
    ("2TiB", 2 * 1024.0 ** 4),
])
def test_sizes_parse_in_both_decimal_and_binary_units(tok, expected):
    assert _parse_bytes(tok) == pytest.approx(expected)


@pytest.mark.parametrize("tok", ["1 GiB", "  1GiB  ", "1gib", "1GIB"])
def test_spacing_and_casing_are_tolerated(tok):
    assert _parse_bytes(tok) == pytest.approx(1024.0 ** 3)


@pytest.mark.parametrize("tok", ["--", "", "   ", "N/A", "GiB", "1.2.3GiB", "-1GiB", "1e3GiB"])
def test_an_unparseable_size_is_a_skipped_sample_not_an_exception(tok):
    """docker emits "--" for a container that has already exited; the sampler polls right up to
    that moment, so this is the ordinary end-of-run case, not a malformed-input case."""
    assert _parse_bytes(tok) is None


def test_an_unknown_unit_is_read_as_bytes():
    """The multiplier table falls back to 1 rather than dropping the sample: a wrong unit costs a
    scale factor, a dropped sample can cost the peak."""
    assert _parse_bytes("100XB") == 100.0


@pytest.mark.parametrize("field,expected", [
    ("1.5GiB / 30GiB", 1.5 * 1024 ** 3),
    ("512MiB/2GiB", 512 * 1024 ** 2),        # podman omits the spaces
    ("0B / 0B", 0.0),
])
def test_mem_usage_takes_the_used_side(field, expected):
    """MemUsage is "<used> / <limit>"; charging a method its host's limit would rank every run
    on the same host identically."""
    assert _parse_mem_usage(field) == pytest.approx(expected)


@pytest.mark.parametrize("field", ["-- / --", "", "/ 30GiB"])
def test_an_unparseable_mem_usage_is_skipped(field):
    assert _parse_mem_usage(field) is None


@pytest.mark.parametrize("field,expected", [
    ("0.00%", 0.0),
    ("100.00%", 1.0),
    ("380.00%", 3.8),                        # summed across cores: >100% means multi-core
    ("  12.5 % ", 0.125),
    ("7", 0.07),                             # a bare number, should the engine drop the sign
])
def test_cpu_percent_becomes_cores(field, expected):
    assert _parse_cpu_perc(field) == pytest.approx(expected)


@pytest.mark.parametrize("field", ["--", "", "   ", "N/A%", "%"])
def test_an_unparseable_cpu_percent_is_skipped(field):
    assert _parse_cpu_perc(field) is None
