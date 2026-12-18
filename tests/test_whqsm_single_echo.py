"""whqsm-qsmrs's alpha1 and mu1 (`auto` by default).

With one echo in params.json TE, `auto` passes QSM.rs's one-echo values (rules
whqsm.single-echo-alpha1 and whqsm.single-echo-mu1: --alpha1 2e-3 --mu1 2e-1). With several echoes
it passes multi_echo_alpha1 / multi_echo_mu1 when set, and otherwise nothing (QSMxT's defaults). An
explicit number wins on every input. The flags exist in every qsmxt the wrapper supports, so no
version probe. Wiring only: a stand-in `qsmxt` records every call.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
ONE, FOUR = (0.004,), (0.004, 0.012, 0.02, 0.028)

pytestmark = pytest.mark.skipif(shutil.which("jq") is None, reason="run.sh scripts need jq")


def _flags(tmp_path: Path, config: dict | None, te) -> dict:
    """The --alpha1 and --mu1 that run.sh passes to `qsmxt invert whqsm` (absent: not passed)."""
    inp, out, bin_ = tmp_path / "in", tmp_path / "out", tmp_path / "bin"
    for d in (inp, out, bin_):
        d.mkdir(exist_ok=True)
    (inp / "params.json").write_text(json.dumps({
        "B0": 3.0, "B0_dir": [0, 0, 1], "TE": list(te), "voxel_size": [1, 1, 1]}))
    cfg = inp / "config.json"
    cfg.unlink(missing_ok=True)
    if config is not None:
        cfg.write_text(json.dumps(config))
    log = tmp_path / "qsmxt.calls"
    log.unlink(missing_ok=True)
    fake = bin_ / "qsmxt"
    fake.write_text(f'#!/usr/bin/env bash\n'
                    f'case "$*" in *--help*) echo "--field-strength --weight"; exit 0;; esac\n'
                    f'printf "%s\\n" "$*" >> "{log}"\n')
    fake.chmod(0o755)
    env = {**os.environ, "PATH": f"{bin_}{os.pathsep}{os.environ['PATH']}"}
    r = subprocess.run(["bash", str(ROOT / "algorithms" / "whqsm-qsmrs" / "run.sh"), str(inp), str(out)],
                       check=False, env=env, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    calls = [c for c in log.read_text().splitlines() if c.startswith("invert")]
    assert len(calls) == 1, calls
    words = calls[0].split()
    return {f: float(words[words.index(f) + 1]) for f in ("--alpha1", "--mu1") if f in words}


def test_auto_takes_the_one_echo_values_with_one_echo_and_qsmxt_defaults_otherwise(tmp_path):
    for config in (None, {"alpha1": "auto", "mu1": "auto"}, {"beta": 150}):
        assert _flags(tmp_path, config, ONE) == {"--alpha1": 2e-3, "--mu1": 2e-1}, config
        assert _flags(tmp_path, config, FOUR) == {}, config


def test_an_explicit_number_wins_on_every_input(tmp_path):
    for te in (ONE, FOUR):
        assert _flags(tmp_path, {"alpha1": 6e-4, "mu1": 6e-2}, te) == {"--alpha1": 6e-4, "--mu1": 6e-2}
    # One set, the other auto.
    assert _flags(tmp_path, {"alpha1": 1e-3}, ONE) == {"--alpha1": 1e-3, "--mu1": 2e-1}
    assert _flags(tmp_path, {"alpha1": 1e-3}, FOUR) == {"--alpha1": 1e-3}


def test_the_multi_echo_values_apply_only_with_several_echoes(tmp_path):
    config = {"multi_echo_alpha1": "6e-4", "multi_echo_mu1": "6e-2"}
    assert _flags(tmp_path, config, FOUR) == {"--alpha1": 6e-4, "--mu1": 6e-2}
    assert _flags(tmp_path, config, ONE) == {"--alpha1": 2e-3, "--mu1": 2e-1}
    assert _flags(tmp_path, {"multi_echo_alpha1": "none", "multi_echo_mu1": "none"}, FOUR) == {}


def test_the_parameters_are_declared_with_auto_defaults():
    doc = yaml.safe_load((ROOT / "algorithms" / "whqsm-qsmrs" / "algorithm.yml").read_text())
    defaults = {p["name"]: p["default"] for p in doc["parameters"]}
    assert (defaults["alpha1"], defaults["mu1"]) == ("auto", "auto")
    assert (defaults["multi_echo_alpha1"], defaults["multi_echo_mu1"]) == ("none", "none")


def test_the_flat_in_mask_variant_asks_for_6e_4_only_with_several_echoes(tmp_path):
    campaign = yaml.safe_load((ROOT / "scripts" / "repro_campaign.yml").read_text())
    s = campaign["variants"]["whqsm-qsmrs.flatinmask"]["set"]
    assert "alpha1" not in s and "mu1" not in s, s
    assert _flags(tmp_path, s, FOUR) == {"--alpha1": 6e-4, "--mu1": 6e-2}
    assert _flags(tmp_path, s, ONE) == {"--alpha1": 2e-3, "--mu1": 2e-1}
