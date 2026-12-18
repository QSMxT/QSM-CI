"""`offset_order` on the PDF, iSMV, LBV and TFI wrappers reaches qsmxt, and is never dropped.

`qsm-ci run --set offset_order=N` must pass `--bf-offset-order N` to `qsmxt bgremove` (PDF, iSMV,
LBV: the polynomial removed from the local field) or `--tfi-offset-order N` to `qsmxt invert tfi`.
At 0, or with no config.json, no flag is passed. A qsmxt without the flag makes run.sh fail
rather than run without the setting. Wiring only: a stand-in `qsmxt` records every call.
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
WRAPPERS = {"pdf-qsmrs": "--bf-offset-order", "ismv-qsmrs": "--bf-offset-order",
            "lbv-qsmrs": "--bf-offset-order", "tfi-qsmrs": "--tfi-offset-order"}

pytestmark = pytest.mark.skipif(shutil.which("jq") is None, reason="run.sh scripts need jq")


def _run(algo: str, tmp_path: Path, config: dict | None, help_text: str):
    inp, out, bin_ = tmp_path / "in", tmp_path / "out", tmp_path / "bin"
    for d in (inp, out, bin_):
        d.mkdir(exist_ok=True)
    (inp / "params.json").write_text(json.dumps({
        "B0": 3.0, "B0_dir": [0, 0, 1], "TE": [0.004], "voxel_size": [1, 1, 1]}))
    cfg = inp / "config.json"
    if config is None:
        cfg.unlink(missing_ok=True)
    else:
        cfg.write_text(json.dumps(config))
    log = tmp_path / "qsmxt.calls"
    log.unlink(missing_ok=True)
    fake = bin_ / "qsmxt"
    # `--help` calls are how the wrappers probe the qsmxt version.
    fake.write_text(f'#!/usr/bin/env bash\n'
                    f'case "$*" in *--help*) echo "{help_text}"; exit 0;; esac\n'
                    f'printf "%s\\n" "$*" >> "{log}"\n')
    fake.chmod(0o755)
    env = {**os.environ, "PATH": f"{bin_}{os.pathsep}{os.environ['PATH']}"}
    r = subprocess.run(["bash", str(ROOT / "algorithms" / algo / "run.sh"), str(inp), str(out)],
                       check=False, env=env, capture_output=True, text=True)
    calls = log.read_text().splitlines() if log.exists() else []
    return r.returncode, [c for c in calls if c.startswith(("bgremove", "invert"))]


@pytest.mark.parametrize("algo", WRAPPERS)
def test_offset_order_is_passed_only_when_set(algo, tmp_path):
    flag = WRAPPERS[algo]
    current = f"--field-strength --depth --n-cg {flag}"
    for config in (None, {"offset_order": 0}, {"tol": 1e-3}):
        code, calls = _run(algo, tmp_path, config, current)
        assert code == 0 and len(calls) == 1 and flag not in calls[0], (config, calls)
    code, calls = _run(algo, tmp_path, {"offset_order": 3}, current)
    assert code == 0 and len(calls) == 1 and f" {flag} 3 " in calls[0] + " ", calls


@pytest.mark.parametrize("algo", WRAPPERS)
def test_a_qsmxt_without_the_flag_fails_rather_than_dropping_the_setting(algo, tmp_path):
    code, calls = _run(algo, tmp_path, {"offset_order": 2}, "--field-strength --depth --n-cg")
    assert code != 0 and calls == [], calls


@pytest.mark.parametrize("algo", WRAPPERS)
def test_offset_order_is_a_declared_parameter_defaulting_to_0(algo):
    doc = yaml.safe_load((ROOT / "algorithms" / algo / "algorithm.yml").read_text())
    p = [p for p in doc["parameters"] if p["name"] == "offset_order"]
    assert len(p) == 1 and p[0]["default"] == 0
