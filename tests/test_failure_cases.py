"""Failure cases (results/failure_cases.json, scripts/failure_cases.py): the checked-in list is valid,
the payload writers leave every failure case out of every pooled value, and the site's loader
(web/js/reproBin.js) masks a payload written before a case was listed to exactly what the writers
would have produced."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

import failure_cases as fc
import repro_format as rf

ROOT = Path(__file__).resolve().parent.parent
WEB_JS = ROOT / "web" / "js"


# ---- the checked-in list ----------------------------------------------------------------------------

def test_committed_list_is_valid_and_names_real_results():
    doc = fc.load()
    assert doc["cases"], "results/failure_cases.json lists no cases"
    reg = json.loads((ROOT / "scripts" / "datasets.json").read_text())
    live = {a["slug"] for a in json.loads((ROOT / "web" / "algorithms.json").read_text())["algorithms"]}
    for c in doc["cases"]:
        assert c["acquisition"] in reg, c
        assert all(s in live for s in c["pipeline"].split("+")), c
    for r in doc["reasons"].values():
        assert len(r["explanation"]) < 400      # a short method description, not a write-up


@pytest.mark.parametrize("doc, msg", [
    ({"reasons": {}, "cases": [{"pipeline": "p", "acquisition": "a", "reason": "x"}]}, "unknown reason"),
    ({"reasons": {"x": {"label": "L", "explanation": "E"}},
      "cases": [{"pipeline": "p", "acquisition": "a", "reason": "x"}] * 2}, "listed twice"),
    ({"reasons": {"x": {"label": "L", "explanation": "E"}}, "cases": [{"pipeline": "p", "reason": "x"}]}, "lacks acquisition"),
    ({"reasons": {"x": {"label": "L"}}, "cases": []}, "needs a label and an explanation"),
    ({"cases": []}, "need a `reasons` object"),
])
def test_invalid_lists_are_refused(doc, msg):
    with pytest.raises(ValueError, match=msg):
        fc.validate(doc)


def test_a_missing_list_is_an_error_not_an_empty_one(tmp_path):
    with pytest.raises(FileNotFoundError):
        fc.load(tmp_path / "failure_cases.json")


# ---- the payload writers --------------------------------------------------------------------------

@pytest.mark.parametrize("group", list(rf.REPRO_GROUPS))
def test_fits_leave_out_every_pair_on_a_failure_case(repro_payload_failures, group):
    base, out, failures = repro_payload_failures
    name = rf.payload_names(group)["repro"]
    idx = json.loads((out / name).read_text())
    was, now = rf.load_repro(base / name), rf.load_repro(out / name)
    failed = fc.keys(failures)
    applied = {(c["pipeline"], c["acquisition"]) for c in idx["failure_cases"]}
    assert applied and applied <= failed
    assert all(a in idx["acquisitions"] for _, a in applied)
    hit = 0
    for i, pid in enumerate(idx["pipelines"]):
        n_fail = 0
        for p in idx["pairs"]:
            on_failure = (pid, p["a"]) in failed or (pid, p["b"]) in failed
            before = was["pipelines"][pid][p["class"]].get(p["group"], {}).get(p["key"])
            after = now["pipelines"][pid][p["class"]].get(p["group"], {}).get(p["key"])
            if on_failure:
                n_fail += 1
                assert after is None
                hit += before is not None
            else:
                assert after == before          # every other pair is untouched
        s = {f: v[i] for f, v in idx["summary"].items()}
        assert s["n_failure"] == n_fail
        assert s["n_possible"] == len(idx["pairs"])
        kept = sum(s[f"{c}_n_pairs"] for c in rf.CLASSES)
        assert kept + s["n_rejected"] + s["n_no_recon"] + s["n_failure"] == s["n_possible"]
    assert hit > 0                              # some left-out pair had a fit before


@pytest.mark.parametrize("group", list(rf.REPRO_GROUPS))
def test_regions_leave_out_failure_cases(repro_payload_failures, group):
    base, out, failures = repro_payload_failures
    name = rf.payload_names(group)["regions"]
    failed = fc.keys(failures)
    was = {(r["p"], r["a"]): r["m"] for r in rf.load_regions(base / name)["runs"]}
    now = {(r["p"], r["a"]): r["m"] for r in rf.load_regions(out / name)["runs"]}
    assert set(was) & failed and not set(now) & failed
    assert now == {k: v for k, v in was.items() if k not in failed}
    assert json.loads((out / name).read_text())["failure_cases"]


# ---- the site's loader ----------------------------------------------------------------------------

# Decodes a payload as the pages do, with the failure index, and prints per-pipeline summary, rejected
# pairs and fit NaN pattern, plus the regional runs.
SCRIPT = r"""
const fs = require("fs"), path = require("path");
const F = require(path.join(process.argv[1], "failureCases.js")), B = require(path.join(process.argv[1], "reproBin.js"));
const dir = process.argv[2], reproName = process.argv[3], regionsName = process.argv[4];
const failures = F.failureIndex(JSON.parse(fs.readFileSync(process.argv[5], "utf8")));
const read = (name) => JSON.parse(fs.readFileSync(path.join(dir, name), "utf8"));
const buffers = (desc) => Object.fromEntries(B.reproBinFiles(desc).map((f) => {
  const b = fs.readFileSync(path.join(dir, f.file));
  return [f.file, b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength)];
}));
const nn = (v) => (v === v ? v : null);
const idx = read(reproName);
const pending = B.reproFailuresPending(idx, failures);
const d = B.reproFromIndex(idx, B.reproDecodeColumns(idx.fits, buffers(idx.fits)), failures);
const summaryOnly = B.reproFromIndex(idx, null, failures);
const pipes = {};
for (const [id, node] of Object.entries(d.pipelines)) {
  const { row, rejected, failures: fl, failuresPending, ...summary } = node;
  pipes[id] = { summary, rejected, failures: fl.map((f) => [f.acquisition, f.label, f.note]),
                pendingWithoutFits: !!summaryOnly.pipelines[id].failuresPending,
                slope: d.pairs.map((p, j) => nn(d.fits.slope[row * d.nPairs + j])) };
}
const ri = read(regionsName), reg = B.reproRegionsFromIndex(ri, B.reproDecodeColumns(ri.values, buffers(ri.values)), failures);
const runs = [];
for (const [p, acqs] of Object.entries(reg.runs)) for (const a of Object.keys(acqs)) runs.push([p, a]);
console.log(JSON.stringify({ pending, pipes, runs: runs.sort() }));
"""


def _decode(out, group, failures_path):
    node = shutil.which("node")
    if not node:
        pytest.skip("node not installed")
    names = rf.payload_names(group)
    res = subprocess.run([node, "-e", SCRIPT, str(WEB_JS), str(out), names["repro"], names["regions"],
                          str(failures_path)], capture_output=True, text=True, check=True)
    return json.loads(res.stdout)


@pytest.mark.parametrize("group", list(rf.REPRO_GROUPS))
def test_site_masks_an_old_payload_exactly_as_the_writers_would(repro_payload_failures, group):
    base, out, failures = repro_payload_failures
    fpath = out / "failure_cases.json"
    masked = _decode(base, group, fpath)        # written before the cases: the site masks them
    written = _decode(out, group, fpath)        # written with them: nothing left to mask
    assert masked["pending"] is True and written["pending"] is False
    assert masked["runs"] == written["runs"]
    assert set(masked["pipes"]) == set(written["pipes"])
    for pid, m in masked["pipes"].items():
        w = written["pipes"][pid]
        assert m["slope"] == w["slope"], pid
        assert m["rejected"] == w["rejected"], pid
        assert m["failures"] == w["failures"]
        assert not w["pendingWithoutFits"]
        assert m["pendingWithoutFits"] == bool(m["failures"])
        for f, v in w["summary"].items():
            if isinstance(v, float):            # the mean: JS rounds half up, numpy to even
                assert m["summary"][f] == pytest.approx(v, abs=1.5e-4), (pid, f)
            else:
                assert m["summary"][f] == v, (pid, f)
    marked = {pid for pid, m in masked["pipes"].items() if m["failures"]}
    assert "romeo-qsmrs+vsharp-qsmrs+rts-qsmrs" in marked
    assert ["iqsm"] == [p for p in marked if any(f[2] for f in masked["pipes"][p]["failures"])]


def test_site_marks_nothing_without_failure_cases(repro_payload, tmp_path):
    out, _ = repro_payload
    empty = tmp_path / "failure_cases.json"
    empty.write_text(json.dumps({"reasons": {}, "cases": []}))
    group = next(iter(rf.REPRO_GROUPS))
    got = _decode(out, group, empty)
    assert got["pending"] is False
    assert not any(p["failures"] for p in got["pipes"].values())
