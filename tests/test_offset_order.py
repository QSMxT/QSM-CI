"""`offset_order` on the PDF, iSMV, LBV and TFI wrappers reaches qsmxt, and is never dropped.

`qsm-ci run --set offset_order=N` must pass `--bf-offset-order N` to `qsmxt bgremove` (PDF, iSMV,
LBV: the polynomial removed from the local field) or `--tfi-offset-order N` to `qsmxt invert tfi`.
The default, `auto`, is QSM.rs's single-echo rule value with one echo (3; TFI 2) and 0 otherwise;
an explicit number wins. A qsmxt with the flag gets it even at 0, since from QSMxT v13.3.0 an
omitted flag means QSMxT's own single-echo default (on). A qsmxt without the flag makes run.sh fail
rather than run without a non-zero setting. Wiring only: a stand-in `qsmxt` records every call.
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
# QSM.rs's single-echo rules: bgremove.single-echo-offset, tfi.single-echo-offset.
AUTO = {"pdf-qsmrs": 3, "ismv-qsmrs": 3, "lbv-qsmrs": 3, "tfi-qsmrs": 2}

pytestmark = pytest.mark.skipif(shutil.which("jq") is None, reason="run.sh scripts need jq")


def _run(algo: str, tmp_path: Path, config: dict | None, help_text: str, te=(0.004,)):
    inp, out, bin_ = tmp_path / "in", tmp_path / "out", tmp_path / "bin"
    for d in (inp, out, bin_):
        d.mkdir(exist_ok=True)
    (inp / "params.json").write_text(json.dumps({
        "B0": 3.0, "B0_dir": [0, 0, 1], "TE": list(te), "voxel_size": [1, 1, 1]}))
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


def _flag_value(calls, flag):
    assert len(calls) == 1, calls
    words = calls[0].split()
    return int(words[words.index(flag) + 1]) if flag in words else 0


@pytest.mark.parametrize("algo", WRAPPERS)
def test_auto_takes_the_single_echo_rule_value_with_one_echo_and_0_otherwise(algo, tmp_path):
    flag = WRAPPERS[algo]
    current = f"--field-strength --depth --n-cg {flag}"
    for config in (None, {"offset_order": "auto"}, {"tol": 1e-3}):
        code, calls = _run(algo, tmp_path, config, current)
        assert code == 0 and _flag_value(calls, flag) == AUTO[algo], (config, calls)
        code, calls = _run(algo, tmp_path, config, current, te=(0.004, 0.012, 0.02))
        assert code == 0 and _flag_value(calls, flag) == 0, (config, calls)


@pytest.mark.parametrize("algo", WRAPPERS)
def test_an_explicit_number_wins_over_auto(algo, tmp_path):
    flag = WRAPPERS[algo]
    current = f"--field-strength --depth --n-cg {flag}"
    code, calls = _run(algo, tmp_path, {"offset_order": 0}, current)
    assert code == 0 and _flag_value(calls, flag) == 0, calls
    code, calls = _run(algo, tmp_path, {"offset_order": 1}, current, te=(0.004, 0.012))
    assert code == 0 and _flag_value(calls, flag) == 1, calls


@pytest.mark.parametrize("algo", WRAPPERS)
def test_0_is_passed_explicitly_when_qsmxt_has_the_flag(algo, tmp_path):
    """Leaving the flag out at 0 lets QSMxT v13.3.0+ apply its single-echo default."""
    flag = WRAPPERS[algo]
    current = f"--field-strength --depth --n-cg {flag}"
    for config, te in (({"offset_order": 0}, (0.004,)), (None, (0.004, 0.012))):
        code, calls = _run(algo, tmp_path, config, current, te=te)
        assert code == 0 and f"{flag} 0" in calls[0], (config, calls)


@pytest.mark.parametrize("algo", WRAPPERS)
def test_a_qsmxt_without_the_flag_fails_rather_than_dropping_the_setting(algo, tmp_path):
    old = "--field-strength --depth --n-cg"
    for config in ({"offset_order": 2}, None):   # explicit, or auto on one echo
        code, calls = _run(algo, tmp_path, config, old)
        assert code != 0 and calls == [], (config, calls)
    # Auto on several echoes needs no flag.
    code, calls = _run(algo, tmp_path, None, old, te=(0.004, 0.012))
    assert code == 0 and len(calls) == 1, calls


@pytest.mark.parametrize("algo", WRAPPERS)
def test_offset_order_is_a_declared_parameter_defaulting_to_auto(algo):
    doc = yaml.safe_load((ROOT / "algorithms" / algo / "algorithm.yml").read_text())
    p = [p for p in doc["parameters"] if p["name"] == "offset_order"]
    assert len(p) == 1 and p[0]["default"] == "auto"
