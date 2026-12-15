"""Guard: web/js/app.js describes every metric key the leaderboard data actually carries (#229).

`METRICS` is what the site uses to label, format, rank and explain a number. A key that is missing
from it renders as a bare column with no tooltip, no unit and no better/worse arrow — which is why
`results.html` grew its own parallel catalogues (`CHISEP_COLS`, `INVIVO_COLS`) for the χ-separation
and STI keys that were never added here. This test makes the omission fail instead.

The catalogue is evaluated with node rather than parsed, because most of it is *generated* (the
para_/dia_/_sti families are derived from the base entries) — a regex would only re-implement, and
so could only agree with, the derivation it is meant to check.
"""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parent.parent
APP_JS = ROOT / "web" / "js" / "app.js"
INDEX = ROOT / "results" / "index.json"

# app.js is a classic script for a browser: it registers DOM listeners at load and publishes itself
# on `window`. These stubs are the whole of what it touches before `window.QSM` is assigned.
SHIM = """
globalThis.window = globalThis;
globalThis.location = { hostname: "example.org", pathname: "/results.html", search: "" };
globalThis.localStorage = { getItem() { return null; }, setItem() {}, removeItem() {} };
globalThis.matchMedia = () => ({ matches: false, addEventListener() {}, addListener() {} });
const el = () => ({ style: {}, dataset: {}, innerHTML: "", textContent: "",
                    classList: { add() {}, remove() {}, toggle() {}, contains() { return false; } },
                    setAttribute() {}, appendChild() {}, addEventListener() {},
                    querySelector() { return null; }, querySelectorAll() { return []; } });
globalThis.document = { addEventListener() {}, getElementById() { return null; },
                        querySelector() { return null; }, querySelectorAll() { return []; },
                        createElement: el, documentElement: el(), head: el(), body: el() };
"""


@pytest.fixture(scope="module")
def metrics():
    """web/js/app.js's METRICS catalogue, as the browser would build it."""
    node = shutil.which("node")
    assert node, "node is required to evaluate web/js/app.js (it is what the site runs on)"
    script = SHIM + APP_JS.read_text() + "\nconsole.log(JSON.stringify(window.QSM.METRICS));\n"
    out = subprocess.run([node, "--input-type=module", "-e", script],
                         capture_output=True, text=True, timeout=60)
    assert out.returncode == 0, f"web/js/app.js failed to evaluate:\n{out.stderr}"
    return json.loads(out.stdout)


@pytest.fixture(scope="module")
def data_keys():
    """Every metric key that appears on at least one scored run in results/index.json."""
    assert INDEX.exists(), f"{INDEX} is missing — the published leaderboard data"
    doc = json.loads(INDEX.read_text())
    runs = doc if isinstance(doc, list) else doc.get("runs", doc)
    keys = set()
    for r in runs:
        keys.update(k for k, v in (r.get("metrics") or {}).items() if v is not None)
    assert keys, "no metric keys found in results/index.json"
    return keys


def test_every_published_metric_is_described(metrics, data_keys):
    missing = sorted(data_keys - set(metrics))
    assert not missing, (
        f"results/index.json carries metric keys that web/js/app.js METRICS does not describe: "
        f"{missing}. Add them to METRICS (or, if they are a per-source/per-reference variant of an "
        f"existing metric, to METRIC_FAMILIES so they are generated).")


def test_every_entry_is_renderable(metrics):
    """The four fields every consumer reads: a table header, a tooltip, a unit and a sort direction."""
    for key, m in metrics.items():
        assert m.get("label"), f"{key} has no label"
        assert m.get("desc"), f"{key} has no desc (it is the column tooltip)"
        assert m.get("better") in ("higher", "lower"), f"{key} has no better: higher|lower"
        assert isinstance(m.get("dp"), int), f"{key} has no decimal-place count"


def test_the_derived_families_cover_the_keys_that_only_occur_derived(metrics, data_keys):
    """`mspe`/`mev` never occur bare — they exist only so the para_/dia_ forms can be generated."""
    for bare in ("mspe", "mev"):
        assert bare in metrics, f"{bare} is the base entry its derived forms are built from"
        assert bare not in data_keys, (
            f"{bare} now occurs as a bare key in index.json; it was previously χ-separation-only, "
            "so check whether the catalogue comment in app.js still holds")
    assert {"para_mspe", "dia_mspe", "dia_mev"} <= set(metrics)


def test_derived_entries_are_tagged_and_stay_out_of_the_default_column_order(metrics):
    """A family key belongs only to the page that asks for it: leaking into the default order would
    add ~30 columns to the main leaderboard the moment a χ-separation run appeared in it."""
    derived = [k for k in metrics if k.endswith("_sti") or k.startswith(("para_", "dia_"))]
    assert derived, "the derived families are missing entirely"
    untagged = sorted(k for k in derived if not metrics[k].get("family"))
    # para_leak/dia_leak predate the families and are deliberately untagged (they are already
    # columns on the χ-separation table); everything else must carry its family.
    assert untagged == ["dia_leak", "para_leak"], f"unexpectedly untagged derived metrics: {untagged}"
