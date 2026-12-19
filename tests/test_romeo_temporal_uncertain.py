"""`temporal_uncertain_unwrapping` on romeo-qsmrs reaches qsmxt, and is never dropped.

`qsm-ci run --set temporal_uncertain_unwrapping=T` must pass `--romeo-temporal-uncertain-unwrapping T`
to `qsmxt fieldmap romeo` (0 included: QSMxT's default is 0.5 from v12.3.0); unset, no flag is
passed and qsmxt's default applies. A qsmxt without the flag makes run.sh fail rather than run
without the setting. Wiring only: a stand-in `qsmxt` records every call.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
FLAG = "--romeo-temporal-uncertain-unwrapping"

pytestmark = pytest.mark.skipif(shutil.which("jq") is None, reason="run.sh scripts need jq")


def _run(tmp_path: Path, config: dict | None, help_text: str):
    inp, out, bin_ = tmp_path / "in", tmp_path / "out", tmp_path / "bin"
    for d in (inp, out, bin_):
        d.mkdir(exist_ok=True)
    (inp / "params.json").write_text(json.dumps({"B0": 3.0, "B0_dir": [0, 0, 1], "TE": [0.004, 0.012]}))
    cfg = inp / "config.json"
    if config is None:
        cfg.unlink(missing_ok=True)
    else:
        cfg.write_text(json.dumps(config))
    log = tmp_path / "qsmxt.calls"
    log.unlink(missing_ok=True)
    fake = bin_ / "qsmxt"
    fake.write_text(f'#!/usr/bin/env bash\n'
                    f'case "$*" in *--help*) echo "{help_text}"; exit 0;; esac\n'
                    f'printf "%s\\n" "$*" >> "{log}"\n')
    fake.chmod(0o755)
    env = {**os.environ, "PATH": f"{bin_}{os.pathsep}{os.environ['PATH']}"}
    r = subprocess.run(["bash", str(ROOT / "algorithms" / "romeo-qsmrs" / "run.sh"), str(inp), str(out)],
                       check=False, env=env, capture_output=True, text=True)
    calls = log.read_text().splitlines() if log.exists() else []
    return r.returncode, [c for c in calls if c.startswith("fieldmap")]


def test_the_setting_reaches_qsmxt_0_included(tmp_path):
    for v in (0, 0.5):
        code, calls = _run(tmp_path, {"temporal_uncertain_unwrapping": v}, f"--field-mask-output {FLAG}")
        assert code == 0 and f"{FLAG} {v}" in calls[0], calls


def test_unset_passes_no_flag(tmp_path):
    code, calls = _run(tmp_path, None, f"--field-mask-output {FLAG}")
    assert code == 0 and FLAG not in calls[0], calls


def test_a_qsmxt_without_the_flag_fails_rather_than_dropping_the_setting(tmp_path):
    code, calls = _run(tmp_path, {"temporal_uncertain_unwrapping": 0}, "--field-mask-output")
    assert code != 0 and calls == [], calls
