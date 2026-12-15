"""qsm_ci/containers.py — the two pure functions that decide what a container is handed.

`_gpu_flags` is the only thing standing between a CPU-only CI host and a `docker run --gpus all`
that fails outright, and `_param_env` is how a `run.sh` with no `jq` learns the echo times. Both
are pure and mockable, but were reachable only through a real docker/podman/apptainer until now
(#235, #236).
"""
from __future__ import annotations

import json

import pytest

from qsm_ci import containers


# --- _gpu_flags: the QSMCI_GPU opt-in ----------------------------------------------------------

@pytest.fixture
def gpu_env(monkeypatch):
    """Set QSMCI_GPU to an arbitrary value, or unset it with None."""
    def set_to(value):
        if value is None:
            monkeypatch.delenv("QSMCI_GPU", raising=False)
        else:
            monkeypatch.setenv("QSMCI_GPU", value)
    return set_to


@pytest.mark.parametrize("runner", ["docker", "podman", "apptainer", "local"])
def test_gpu_is_off_unless_asked_for(gpu_env, runner):
    """CI never sets QSMCI_GPU, so this default is what keeps scoring byte-identical."""
    gpu_env(None)
    assert containers._gpu_flags(runner) == []


@pytest.mark.parametrize("value", ["0", "false", "no", "off", "", "  ", "maybe"])
def test_a_non_truthy_qsmci_gpu_leaves_gpu_off(gpu_env, value):
    gpu_env(value)
    assert containers._gpu_flags("docker") == []


@pytest.mark.parametrize("value", ["1", "true", "yes", "on", "TRUE", " Yes "])
def test_a_truthy_qsmci_gpu_is_accepted_in_any_casing(gpu_env, value):
    gpu_env(value)
    assert containers._gpu_flags("docker") == ["--gpus", "all"]


@pytest.mark.parametrize("runner,flags", [
    ("docker", ["--gpus", "all"]),
    ("podman", ["--device", "nvidia.com/gpu=all"]),
    ("apptainer", ["--nv"]),
    ("local", []),                      # no container: nothing to pass through
    ("something-else", []),
])
def test_each_runner_gets_its_own_gpu_spelling(gpu_env, runner, flags):
    """A docker flag handed to podman is a hard `unknown flag` failure, not a fallback."""
    gpu_env("1")
    assert containers._gpu_flags(runner) == flags


# --- _param_env: Layer B, params.json -> QSMCI_* env --------------------------------------------

def _inputs(tmp_path, params=None, config=None):
    """An input directory holding params.json / config.json (str written verbatim, dict as JSON)."""
    d = tmp_path / "inputs"
    d.mkdir()
    for name, obj in (("params.json", params), ("config.json", config)):
        if obj is not None:
            (d / name).write_text(obj if isinstance(obj, str) else json.dumps(obj))
    return d


def test_param_env_exports_the_whole_acquisition(tmp_path):
    d = _inputs(tmp_path, params={"TE": [0.004, 0.012, 0.02], "B0": 7,
                                  "B0_dir": [0, 0, 1], "voxel_size": [1.0, 1.0, 1.0]})
    assert containers._param_env(d) == {
        "QSMCI_TE": "0.004 0.012 0.02",
        "QSMCI_TE0": "0.004",           # the single-echo convenience, so run.sh needn't split
        "QSMCI_B0": "7",
        "QSMCI_B0_DIR": "0 0 1",
        "QSMCI_VOXEL_SIZE": "1.0 1.0 1.0",
    }


def test_set_overrides_become_prefixed_and_uppercased(tmp_path):
    d = _inputs(tmp_path, params={"TE": [0.01], "B0": 3}, config={"lambda": 0.05, "n_iter": 10})
    env = containers._param_env(d)
    assert env["QSMCI_SET_LAMBDA"] == "0.05"
    assert env["QSMCI_SET_N_ITER"] == "10"


def test_no_inputs_means_no_variables(tmp_path):
    assert containers._param_env(tmp_path / "does-not-exist") == {}
    assert containers._param_env(_inputs(tmp_path)) == {}


def test_absent_fields_are_omitted_rather_than_exported_empty(tmp_path):
    """An empty QSMCI_TE reads as "no echoes" to a shell script; absence is the honest signal."""
    d = _inputs(tmp_path, params={"TE": [], "B0": None, "B0_dir": [], "voxel_size": []})
    assert containers._param_env(d) == {}


def test_a_zero_b0_is_still_exported(tmp_path):
    """`is not None` rather than a truthiness test — 0 is a value, not an absence."""
    d = _inputs(tmp_path, params={"B0": 0})
    assert containers._param_env(d)["QSMCI_B0"] == "0"


@pytest.mark.parametrize("bad", ["{not json", "", "[]"])
def test_unparseable_json_is_survived_not_raised(tmp_path, bad):
    """Layer A (the JSON files themselves) is still mounted, so Layer B degrades rather than dies."""
    d = _inputs(tmp_path, params=bad, config=bad)
    assert containers._param_env(d) == {}
