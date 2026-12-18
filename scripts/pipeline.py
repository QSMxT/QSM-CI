#!/usr/bin/env python3
"""QSM-CI pipeline runner — isolated + composed evaluation.

Discovers stage submissions under algorithms/, runs them on a dataset, scores each produced
artifact with qsm-eval, and writes results/ entries. The `local` runner runs submissions directly
via their run.sh (no Docker) so it works locally; the `docker` runner (CI) delegates each run to the
installed `qsm-ci run` CLI, which pulls the prebuilt image, mounts run.sh, and injects QSMCI_* env
vars — one run path shared with the CLI, so the two harnesses can't drift.

Modes (see stages.yml):
  isolated  — feed each stage/span its GROUND-TRUTH consumed artifacts; score its outputs vs GT.
  composed  — chain bfr -> dipole (and spans) starting from GT totalfield; score the final chimap.
              bfr outputs are cached and reused across dipole methods (the N×M matrix).

Usage:
  python scripts/pipeline.py --dataset data/sim/dev [--mode isolated|composed|both] [--track sim]
                             [--phantom <scripts/datasets.json key>]
"""

from __future__ import annotations

import argparse
import concurrent.futures as _cf
import importlib
import importlib.metadata
import json
import math
import os
import platform
import shutil
import signal
import subprocess
import sys
import threading
import time
from collections import deque
from contextlib import contextmanager
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
EVAL = ROOT / "eval" / "qsm_eval.py"

# Single source of truth for the stage graph + artifact tables (checked vs stages.yml by
# tests/test_stages_sync.py) — previously a third divergent copy lived here. Put the repo root on
# sys.path so `qsm_ci` resolves straight from the checkout even when the package isn't pip-installed
# in the interpreter running this script (CI installs it; a bare `python scripts/pipeline.py` may
# not). qsm_ci.stages is pure literals — no yaml/heavy deps.
sys.path.insert(0, str(ROOT))
from qsm_ci.runner import _consumes  # noqa: E402
from qsm_ci.containers import _human, _kill_process_tree, timeout_s  # noqa: E402
from qsm_ci.stages import STAGES, ARTIFACT_FILE, ARTIFACT_KIND, optional_products, scorable  # noqa: E402
# Shared scoring/sweep primitives (scripts/scoring.py, also used by sweep.py + combo_sweep.py) — one
# home for the `qsm-ci run` argv builder, the GT source map, the --shard partition, and the qsm_eval
# argv, so the scorer and the sweeps can't drift. Pure literals/argv assembly — no heavy deps at
# import. scripts/ goes on sys.path too so this resolves however the script is loaded (run as
# `python scripts/pipeline.py`, or exec'd from its file by the tests).
sys.path.insert(0, str(Path(__file__).resolve().parent))
from scoring import (  # noqa: E402
    cli_run_argv, gt_sources as _gt_sources, parse_shard, shard_owns, shard_partition, eval_argv,
    INPUT_LEVELS, level_sources, inputs_suffix,
)
import merge_index  # noqa: E402  (sibling: the one upsert policy for results/index.json)
from provenance import method_commit, row_methods  # noqa: E402,F401  (scored_at / method_versions)

# Independent submission runs (each a Docker container + a scoring subprocess) are executed
# concurrently, bounded by QSM_CI_JOBS. The cap is deliberately conservative: MATLAB MCR runs on
# the 205^3 volume peak at a few GB each, so 4 keeps well under the runner's ~31 GB. Set 1 for
# fully-serial behaviour. Threads are fine — the actual work is in subprocess.run (GIL released).
JOBS = max(1, int(os.environ.get("QSM_CI_JOBS", "4")))


def _pmap(items, fn):
    """Apply fn to each item, up to JOBS at a time, YIELDING each result as soon as its task
    finishes (completion order, not input order). fn must handle its own errors (return a value,
    never raise) so one bad task can't sink the batch.

    It yields rather than returns a list because every caller appends the results to a RunsFile,
    which flushes per row: a CI job killed at its wall-clock cap (or cancelled) must already have
    every finished row on disk. It used to return `list(ex.map(...))`, so a stage's rows reached the
    runs file only when the WHOLE stage was done: f-whqsm (score run 44438127054) scored 28 of its
    108 composed cells in 6 h, hit the cap mid-stage and published none of them. Completion order,
    not input order, so one slow task cannot hold back rows that finished after it.

    On early exit (the consumer stops, or KeyboardInterrupt), tasks not yet started are cancelled;
    running ones are waited for, as before."""
    items = list(items)
    if JOBS <= 1 or len(items) <= 1:
        for x in items:
            yield fn(x)
        return
    ex = _cf.ThreadPoolExecutor(max_workers=JOBS)
    try:
        for fut in _cf.as_completed([ex.submit(fn, x) for x in items]):
            yield fut.result()
    finally:
        ex.shutdown(wait=True, cancel_futures=True)

# Memory: a method whose container needs most of the runner declares `memory_gb:` (its measured peak,
# GB) in algorithm.yml, and its container then starts only when the declared needs of the containers
# already running leave room for it (any other run counts DEFAULT_RUN_GB). Without this, two containers
# of a hosted job (QSM_CI_JOBS=2, 16 GB) could both be heavy: fit-ppm-complex-qsmrs~bfrnet-qsmrs cells
# were OOM-killed (exit 137) with BFRnet (QSM.rs) at a 12.4 GB peak beside another run. On a hosted
# runner BFRnet now runs alone; on the 31 GB self-hosted box it still shares. A container always
# starts when nothing else is running, and waiters start in arrival order, so a heavy run is never
# starved by a stream of light ones. QSMCI_MEM_GB overrides the budget (default: the machine's
# memory less RESERVE_GB for the scorer and the OS).
DEFAULT_RUN_GB = 4.0
RESERVE_GB = 1.5


def memory_budget_gb() -> float:
    env = os.environ.get("QSMCI_MEM_GB")
    if env:
        return float(env)
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemTotal:"):
                return int(line.split()[1]) * 1024 / 1e9 - RESERVE_GB
    except (OSError, ValueError, IndexError):
        pass
    return float("inf")


def memory_need_gb(algo: dict) -> float:
    v = algo.get("memory_gb")
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 else DEFAULT_RUN_GB


class MemoryGate:
    """Admits containers while their declared memory fits the budget (see DEFAULT_RUN_GB), FIFO."""

    def __init__(self, budget_gb: float):
        self.budget, self.used, self.running = budget_gb, 0.0, 0
        self._cv, self._queue = threading.Condition(), deque()

    @contextmanager
    def hold(self, algo: dict):
        gb, me = memory_need_gb(algo), object()
        with self._cv:
            self._queue.append(me)
            while not (self._queue[0] is me and (self.running == 0 or self.used + gb <= self.budget)):
                self._cv.wait()
            self._queue.popleft()
            self.used += gb
            self.running += 1
            self._cv.notify_all()
        try:
            yield
        finally:
            with self._cv:
                self.used -= gb
                self.running -= 1
                self._cv.notify_all()


MEMORY_GATE = MemoryGate(memory_budget_gb())

# Stage graph / artifact tables: STAGES, ARTIFACT_FILE, ARTIFACT_KIND are imported once from
# qsm_ci.stages (top of file) — single source of truth, checked against stages.yml by
# tests/test_stages_sync.py. Previously duplicated here, which was a third copy free to drift.

# Emitting per-run recon/truth/error NIfTIs (for the web viewer) is threaded explicitly as an
# `emit_volumes_on` boolean parameter through score()/_emit_composed_resources()/run_isolated()/
# run_composed() — main() reads it from --emit-volumes and passes it down. No module-global state.


def write_run_regions(run_id, regions_obj) -> None:
    """Write one run's per-region stats to results/<id>/regions.json — the per-run artifact the web
    submission page fetches, and the findings view pulls per isolated run. It is published to Hugging
    Face alongside the run's volumes and referenced by `regions_url` in index.json, exactly like
    resources.json/resources_url — so the ~3.6 MB of all-runs regional data never bloats the committed
    index or git history. `regions_obj` is the component-keyed block {chi|para|dia: {labels, recon,
    truth}}; an empty/falsy block writes nothing."""
    if not regions_obj:
        return
    d = ROOT / "results" / run_id
    d.mkdir(parents=True, exist_ok=True)
    (d / "regions.json").write_text(json.dumps(regions_obj, indent=2) + "\n")


# Where a composed pipeline's INTERMEDIATE maps are staged for publishing. Unlike recon/truth/error
# these don't belong to a run — the total field belongs to the field-mapping method and the local
# field to the (field-mapping, background-removal) pair, so every pipeline built on that column shares
# one file. They are keyed by column and namespaced by phantom, and named with the basename they take
# on the Hub, so publishing is a straight directory upload.
INTERMEDIATE_DIR = "_intermediates"


def emit_intermediate(phantom: str, name: str, src: Path) -> None:
    """Stage one per-column intermediate map under results/_intermediates/<phantom>/<name>.nii.gz.

    Best-effort and idempotent: two shards owning different columns of the same field-mapping method
    both write that method's total field, and the copy is small next to the run itself."""
    if not phantom or not Path(src).exists():
        return
    d = ROOT / "results" / INTERMEDIATE_DIR / phantom
    d.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, d / f"{name}.nii.gz")


# Where the ground-truth volumes the viewer shows are staged for publishing. ONE copy per
# (phantom, artifact) — results/_truth/<phantom>/<artifact>.nii.gz — not one per run: every run on a
# phantom scores against the same truth, and publish_volumes.py uploads it to the Hub once as
# truth/<phantom>/<artifact>.nii.gz. Each run dir gets a tiny truth.ref pointer (the path relative to
# results/) so the publisher knows which shared file a run's `volumes.truth` URL must point at.
TRUTH_DIR = "_truth"


def truth_phantom(truth: Path) -> str:
    """The phantom directory a ground-truth file is staged (and published) under: the
    scripts/datasets.json key whose `path` is the dataset holding `truth`
    (<dataset>/{groundtruth,inputs}/<artifact>.nii.gz).

    Every registered dataset lives at data/<key>/scoring, so the dataset dir's own name ("scoring")
    is the same for all of them. Keying on it put every phantom's truth at truth/scoring/<artifact> on
    the Hub, where each χ-separation phantom's chi-para / chi-dia overwrote the others' (and the
    in-vivo chimap collided with the in-silico one), so the viewer could show another phantom's
    truth. The registry key is unique per phantom, and the same for every input level (gt and l3
    score against the one groundtruth/ dir). It matches publish_volumes.truth_name, which names a
    legacy per-run truth by the row's phantom. A dataset outside the registry (data/sim/dev, a test
    fixture) keeps its own directory name."""
    ds = Path(truth).parent.parent
    for key, entry in load_datasets().items():
        if (ROOT / entry["path"]).resolve() == ds.resolve():
            return key
    return ds.name


def _stage_truth(truth: Path) -> Path:
    """Copy `truth` (<dataset>/{groundtruth,inputs}/<artifact>.nii.gz) into the shared
    results/_truth/<phantom>/<artifact>.nii.gz slot, once, and return that path (see truth_phantom)."""
    truth = Path(truth)
    dest = ROOT / "results" / TRUTH_DIR / truth_phantom(truth) / truth.name
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(truth, dest)
    return dest


def emit_volumes(run_id, recon, truth, mask=None, resources=None, suffix=""):
    """Write recon / error volumes under results/<run_id>/ for the NiiVue viewer, plus a pointer to
    the run's (shared) ground-truth volume.

    The error map is the signed difference recon - truth, zeroed outside the raw brain mask so the
    background stays clean (the viewer shows it with a diverging red↔blue colormap). `suffix` names a
    second volume set on the same run — χ-separation uses "-dia" for its χ− source so the viewer's
    χ+/χ− toggle can load recon-dia.nii.gz etc. alongside the plain χ+ set.

    The truth itself is NOT copied per run (it used to be, which put hundreds of identical copies
    of each phantom's χ map on the Hub): it is staged once via _stage_truth and the run dir carries
    truth{suffix}.ref = its path relative to results/."""
    import nibabel as nib
    d = ROOT / "results" / run_id
    d.mkdir(parents=True, exist_ok=True)
    shutil.copy(recon, d / f"recon{suffix}.nii.gz")
    shared = _stage_truth(truth)
    (d / f"truth{suffix}.ref").write_text(shared.relative_to(ROOT / "results").as_posix() + "\n")
    if resources is not None and Path(resources).exists():
        shutil.copy(resources, d / "resources.json")  # memory/CPU-over-time trace for the graph
    r, t = nib.load(str(recon)), nib.load(str(truth))
    err = (r.get_fdata() - t.get_fdata()).astype("float32")
    if mask is not None:
        err[nib.load(str(mask)).get_fdata() <= 0.5] = 0.0
    nib.save(nib.Nifti1Image(err, r.affine), str(d / f"error{suffix}.nii.gz"))


def _load_resources(path) -> "dict | None":
    """Read a stage's resources.json (as written by qsm_ci.runner._ResourceSampler), or None if it's
    missing/unreadable — a stage may legitimately produce no trace (a sub-2s run, or the local runner
    which doesn't sample), and that must never sink the composed run."""
    try:
        p = Path(path)
        if not p.exists():
            return None
        return json.loads(p.read_text())
    except Exception:  # noqa: BLE001 — profiling is best-effort
        return None


def concat_resources(stages: list) -> "dict | None":
    """Concatenate per-stage resource traces into one series for a composed run.

    `stages` is a list of `(name, resources_path, duration_s)` in EXECUTION ORDER — the field-mapping
    → BFR → dipole sequence, each with the same measured wall-time pipeline.py already sums for the
    composed run's `runtime_s`. Each stage's own resources.json (memory/CPU over time) is loaded and:

      - its `t[]` samples are offset by the cumulative wall-time of all PRIOR stages (their measured
        durations), so the combined timeline's span matches `runtime_s` and the graph lines up with
        the metrics/NiiVue image on the submission page;
      - `mem_bytes` / `cpu_cores` are concatenated in the same order;
      - `mem_peak_bytes` / `cpu_cores_max` are the max over all stages;
      - a `stages` field records each stage's `{name, t_start, t_end}` boundary (front-end may mark
        stage transitions; it can also ignore it).

    A stage with no samples (e.g. a <2s run, or none captured) contributes zero points but its
    duration still advances the offset, so later stages — and the total span — stay aligned with
    `runtime_s`. Returns None only when there are no stages at all."""
    if not stages:
        return None
    t_all: list = []
    mem_all: list = []
    cpu_all: list = []
    bounds: list = []
    peak = 0.0
    cpu_max = 0.0
    interval = None
    runner = None
    offset = 0.0
    for name, path, duration in stages:
        try:
            dur = float(duration)
        except (TypeError, ValueError):
            dur = 0.0
        data = _load_resources(path) or {}
        st = data.get("t") or []
        sm = data.get("mem_bytes") or []
        sc = data.get("cpu_cores") or []
        n = min(len(st), len(sm), len(sc))  # only keep aligned samples
        for i in range(n):
            t_all.append(round(offset + float(st[i]), 3))
            mem_all.append(sm[i])
            cpu_all.append(sc[i])
        if data.get("mem_peak_bytes"):
            peak = max(peak, float(data["mem_peak_bytes"]))
        elif sm:
            peak = max(peak, float(max(sm[:n] or sm)))
        if data.get("cpu_cores_max") is not None:
            cpu_max = max(cpu_max, float(data["cpu_cores_max"]))
        elif sc:
            cpu_max = max(cpu_max, float(max(sc[:n] or sc)))
        if interval is None and data.get("interval_s") is not None:
            interval = data["interval_s"]
        if runner is None and data.get("runner"):
            runner = data["runner"]
        bounds.append({"name": name, "t_start": round(offset, 3), "t_end": round(offset + dur, 3)})
        offset += dur
    return {
        "interval_s": interval if interval is not None else 1.0,
        "t": t_all,
        "mem_bytes": mem_all,
        "cpu_cores": cpu_all,
        "mem_peak_bytes": peak,
        "cpu_cores_max": cpu_max,
        # mean over the whole concatenated timeline (all stages), so composed runs summarise the same
        # way isolated ones do — see qsm_ci.resources for the interpretation.
        "cpu_cores_avg": (sum(cpu_all) / len(cpu_all)) if cpu_all else 0,
        "sampler": "docker-stats",
        "runner": runner or "docker",
        "stages": bounds,
        "composed": True,
    }


def _emit_composed_resources(run_id: str, stages: list, emit_volumes_on: bool) -> None:
    """Write the concatenated composed-run trace to results/<run_id>/resources.json, replacing the
    single-stage copy emit_volumes() left there. Only writes when emit_volumes_on is set (the same
    gate that produces the viewer volumes) and there's a real trace to write. Never raises into the
    run — a failed profile write must not fail the pipeline."""
    if not emit_volumes_on:
        return
    try:
        doc = concat_resources(stages)
        if not doc or not doc.get("t"):
            return  # no samples at all (e.g. every stage <2s, or the local runner) — leave as-is
        d = ROOT / "results" / run_id
        d.mkdir(parents=True, exist_ok=True)
        (d / "resources.json").write_text(json.dumps(doc))
    except Exception:  # noqa: BLE001 — profiling is best-effort
        pass


# ---------------------------------------------------------------------------------------------------
# Dataset / phantom registry (scripts/datasets.json) — the single source of truth for every scoring
# dataset. Keyed by phantom id; each entry carries the TRACK whose method family runs on it
# (sim = the QSM pipeline, chisep = χ-separation, invivo = the 2016 dipole challenge), how to locate
# its OSF zip (osf_file literal id and/or osf_env secret name), its local path, a human label, an
# `active` flag (only active phantoms get CI matrix entries), and `default: true` on exactly one
# phantom per track (the default keeps the legacy run-id namespace; the others get a -<phantom>
# suffix so their runs never collide in results/index.json).
# ---------------------------------------------------------------------------------------------------

def load_datasets() -> dict:
    """Load the phantom registry. QSMCI_DATASETS_FILE points it at a fixture registry in tests."""
    p = Path(os.environ.get("QSMCI_DATASETS_FILE") or (ROOT / "scripts" / "datasets.json"))
    return json.loads(p.read_text())


def default_phantom(track: str) -> "str | None":
    """The registry key of `track`'s default phantom (the one that keeps legacy run ids)."""
    for k, v in load_datasets().items():
        if v.get("track") == track and v.get("default"):
            return k
    return None


def phantom_suffix(phantom: "str | None") -> str:
    """Run-id namespace for a phantom: a track's DEFAULT phantom keeps the historical bare ids
    (backward compatible — a re-score overwrites the existing leaderboard entry in place), while a
    non-default phantom of the same track appends `-<phantom-id>` so its runs live in a disjoint id
    space. No phantom given (legacy invocation) means the default phantom: no suffix."""
    if not phantom:
        return ""
    return "" if load_datasets()[phantom].get("default") else f"-{phantom}"


# A method's `field_strength:` (tesla) matches a phantom's B0 within this band: the band QSM.rs uses for
# R2PRIMEnet's trained field (qsm_core::relaxometry::B0_TOLERANCE_T), so QSM-CI and QSMxT agree on
# what counts as "at 3 T" / "at 7 T".
FIELD_TOLERANCE_T = 0.3


def _field_strength(doc: dict, slug: str) -> "float | None":
    """A method's declared `field_strength:` — the B0 (T) its trained weights are only valid at (e.g.
    R2PRIMEnet-7T: 7). None = any field strength."""
    v = doc.get("field_strength")
    if v is None:
        return None
    if isinstance(v, bool) or not isinstance(v, (int, float)) or v <= 0:
        raise SystemExit(f"{slug}/algorithm.yml: field_strength must be a positive number of tesla, not {v!r}")
    return float(v)


def field_matches(method_fs: "float | None", b0: "float | None") -> bool:
    """Can a method declaring `method_fs` run on data at `b0`? An undeclared field strength runs
    everywhere; an unknown B0 cannot rule a method out (fail open: never a silent skip on a guess)."""
    return method_fs is None or b0 is None or abs(float(b0) - method_fs) <= FIELD_TOLERANCE_T


def phantom_field_strength(phantom: "str | None", params: "Path | None" = None) -> "float | None":
    """B0 (T) of a phantom: its scripts/datasets.json `field_strength`, else the dataset's params.json
    `B0`. With both, a disagreement is flagged (the registry wins: it is what scripts/prune_inapplicable.py
    reads when it removes rows, so planning and pruning use the same number)."""
    reg = load_datasets().get(phantom, {}) if phantom else {}
    declared = reg.get("field_strength")
    measured = None
    if params is not None and Path(params).exists():
        try:
            measured = json.loads(Path(params).read_text()).get("B0")
        except (json.JSONDecodeError, OSError):
            measured = None
    if declared is not None and measured is not None and abs(float(declared) - float(measured)) > FIELD_TOLERANCE_T:
        print(f"::warning::{phantom}: scripts/datasets.json field_strength {declared} T disagrees with "
              f"params.json B0 {measured} T; using the registry value")
    b0 = declared if declared is not None else measured
    return float(b0) if b0 is not None else None


def _yaml_scalar(v) -> str:
    """Render a parsed YAML scalar as the bare token the old regex captured (`\\S+`).

    The previous parser read `stage:`/`image:`/`tuned:`/list items straight out of the text as
    strings, so every consumer downstream expects a `str`. yaml.safe_load instead coerces `520`→int,
    `0.00015`→float, etc. Stringifying restores the old type/shape without a lossy re-parse — and for
    every value in the repo's ymls `str(safe_load(tok)) == tok` (ints, plain floats, and `NeM`
    exponents alike), so the tuned/optional/stage strings are byte-identical to the regex output."""
    return str(v)


def _tuned_overrides(doc: dict, dataset: str = "sim", phantom: "str | None" = None) -> dict:
    """Extract `{param: tuned_value}` for a dataset (`sim` / `invivo` / `chisep`) from a parsed
    algorithm.yml `parameters:` block — the settings optimised on that dataset (each parameter may
    carry a `tuned:` alongside its `default:`). `tuned` is either a per-dataset MAP
    (`tuned: {sim: .., invivo: .., chisep: ..}`) or a legacy SCALAR (which applies to the in-silico/sim
    dataset only). So sim keeps reading the existing scalar tunings, and a method only gets an
    in-vivo / chi-sep tuned variant once it declares `tuned.invivo` / `tuned.chisep`.

    With multiple phantoms per track, the map may ALSO be keyed by a specific phantom id
    (`tuned: {chisep: .., ridani-3t-aniso: ..}`). Lookup order per parameter: the exact `phantom` id
    key -> the track-family `dataset` key -> the legacy scalar (sim only). So a method tuned on the
    default chisep phantom keeps applying that tuning to every chisep-track phantom until it declares
    a phantom-specific value.

    Values are returned as strings (they flow into `overrides` -> config.json / `--set`, which expect
    the raw token). YAML handles the unindented list items (`- name:` at column 0, as the MATLAB ymls
    write them) that the old regex needed a special workaround for."""
    params = doc.get("parameters")
    if not isinstance(params, list):
        return {}
    out = {}
    for item in params:
        if not isinstance(item, dict) or "name" not in item or "tuned" not in item:
            continue
        t = item["tuned"]
        if isinstance(t, dict):
            val = t.get(phantom) if phantom is not None else None
            if val is None:
                val = t.get(dataset)
        else:
            val = t if dataset == "sim" else None
        if val is None:
            continue
        out[_yaml_scalar(item["name"])] = _yaml_scalar(val)
    return out


def discover_algorithms(track: str = "sim", phantom: "str | None" = None,
                        include: "set | None" = None) -> list[dict]:
    # `track` selects which dataset's tuned params each method carries: a chi-separation method is only
    # ever scored on a chisep-track phantom (→ "chisep"), otherwise the in-vivo run uses "invivo" and
    # everything else "sim". So the tuned variant a run expands is the one optimised on ITS dataset.
    # `phantom` (a scripts/datasets.json key) further narrows that: a `tuned:` map keyed with the exact
    # phantom id wins over the track-family key (see _tuned_overrides).
    algos = []
    # QSMCI_ALGORITHMS_DIR lets a harness test point discovery at a fixture method set (tests/methods)
    # instead of the real algorithms/ tree — so the orchestration (discover -> isolated/composed ->
    # score -> index) can be smoke-tested end-to-end on the local runner without any real container.
    algos_root = Path(os.environ.get("QSMCI_ALGORITHMS_DIR") or (ROOT / "algorithms"))
    for d in sorted(algos_root.glob("*/")):
        spec = d / "algorithm.yml"
        if d.name.startswith("_") or not spec.exists():
            continue
        try:
            doc = yaml.safe_load(spec.read_text())
        except yaml.YAMLError:
            # A malformed yaml the old regex parser might have limped past — skip rather than crash
            # the whole discovery, matching the old `if not stage: continue` graceful behaviour.
            continue
        if not isinstance(doc, dict) or doc.get("stage") is None:
            continue
        # A submission may declare `ci_skip: true` to stay in the repo (reviewable code/weights) but
        # NOT be scored — e.g. it needs a runner tier QSM-CI doesn't have yet (DIP-UP is GPU-only; CPU
        # is impractical). Discovery is the single choke point for every mode (shard sweep, --focus,
        # composed, local), so skipping here makes the method invisible to the whole scorer. Un-skip
        # once the required runner exists.
        # `parity_only: true` is the same for scoring: an original kept only as the reference of a
        # port parity pair (scripts/parity.py, docs/parity.md), never scored. `include` names slugs
        # to discover whatever these flags say: parity.py runs the pair it was asked to.
        if (doc.get("ci_skip") or doc.get("parity_only")) and d.name not in (include or ()):
            continue
        s = _yaml_scalar(doc["stage"])
        if s not in STAGES:  # a clear message instead of a KeyError traceback out of discovery
            raise SystemExit(f"{d.name}/algorithm.yml: stage '{s}' is not a known stage/span "
                             f"(one of: {', '.join(sorted(STAGES))})")
        image = doc.get("image")
        # CALL runner._consumes rather than reimplementing it: the scorer must mount and pass
        # exactly the flags `qsm-ci run` accepts, or it passes one the CLI rejects (or omits one the
        # CLI now requires) and the run DNFs. This was a hand-copied mirror until a change to
        # `inputs:` semantics landed on one side only — an `inputs:` list naming an artifact from
        # outside the stage contract (MEDI's magnitude) was dropped here, so --magnitude went
        # unpassed to a CLI that had just started requiring it.
        def _scalars(key):
            v = doc.get(key)
            return [_yaml_scalar(a) for a in v] if isinstance(v, list) else None

        manifest = {"stage": s, "slug": d.name, "inputs": _scalars("inputs"),
                    "optional_inputs": _scalars("optional_inputs"), "baseline": doc.get("baseline")}
        consumes = _consumes(manifest)
        algos.append({
            "slug": d.name, "dir": d, "stage": s,
            "name": _yaml_scalar(doc.get("name")) if doc.get("name") is not None else d.name,
            "image": _yaml_scalar(image) if image is not None else None,
            "consumes": consumes, "produces": STAGES[s]["produces"],
            # Products only some runs write (stages.yml `optional_produces:`; a toolbox pipeline's
            # χ+/χ−). Parity compares them when both sides wrote them; scoring does not read them.
            "optional_produces": optional_products(s),
            # Extras that only some datasets ship (an `optional_inputs:` artifact outside the method's
            # own stage contract, e.g. DECOMPOSE's chimap-echoes, a baseline's dseg, or a toolbox
            # pipeline's r2prime, which in-vivo datasets lack): mounted when the dataset has one,
            # skipped when it doesn't (prepare_input / cli_run_argv). Magnitude and the method's own
            # contract stay required of the dataset, so a dataset missing them is still a DNF, not a
            # silent downgrade.
            "optional": [a for a in consumes if a in set(manifest["optional_inputs"] or ())
                         and a != "magnitude" and a not in STAGES[s]["consumes"]],
            "tuned": _tuned_overrides(doc, "chisep" if s in ("chi-separation", "r2prime-generation")
                                      else ("invivo" if track == "invivo" else "sim"), phantom),
            # Optional per-method smoke-crop size (voxels): a slow per-voxel method (e.g. DECOMPOSE)
            # can shrink the --smoke gate's central box so the PR check stays fast; None = CLI default.
            "smoke_box": doc.get("smoke_box"),
            # Optional per-method parameter overrides applied ONLY on the --smoke gate (merged over the
            # variant's params before the run). Lets an expensive iterative/DL method cut its work for
            # the "does it run?" PR check while score.yml (no --smoke) still uses the full defaults —
            # e.g. MoDIP caps its per-subject optimization to a few epochs here, 500 when scored.
            "smoke_params": doc.get("smoke_params") or {},
            # Optional per-method wall-clock budget (minutes) for ONE run. Without it a run gets the
            # CONTRACT default (2 h) — see qsm_ci.containers.timeout_s. score_plan.py reads the same
            # key for the JOB cap; a method whose single inversion legitimately takes longer than 2 h
            # must raise both. 0 disables the per-run cap (the job cap still applies).
            "timeout_minutes": doc.get("timeout_minutes"),
            # Optional composed-matrix subset for a dipole method too expensive to invert every
            # (field-map × bfr) column: `compose: {fieldmaps: [gt, romeo-qsmrs], bfrs: [vsharp-qsmrs]}`
            # keeps only those combos (either key may be omitted = unrestricted). None = the full matrix.
            "compose": _compose_spec(doc, d.name),
            # Optional B0 (T) a method's trained weights are only valid at (R2PRIMEnet-7T: 7). The
            # GRE-only grid only composes it on phantoms at that field strength (run_chisep_composed),
            # and its isolated run is still scored everywhere.
            "field_strength": _field_strength(doc, d.name),
            # Optional measured peak memory (GB) of one run: MEMORY_GATE keeps a heavy container from
            # sharing a runner it does not fit on beside another.
            "memory_gb": doc.get("memory_gb"),
        })
    return algos


def _compose_spec(doc: dict, slug: str) -> "dict | None":
    """Parse `compose:` — see discover_algorithms. Malformed → SystemExit (a silent typo would
    silently drop a method's whole composed matrix)."""
    c = doc.get("compose")
    if c is None:
        return None
    if not isinstance(c, dict) or not c or any(k not in ("fieldmaps", "bfrs") for k in c):
        raise SystemExit(f"{slug}/algorithm.yml: compose: must be a map with fieldmaps: and/or bfrs: lists")
    out = {}
    for k in ("fieldmaps", "bfrs"):
        if k in c:
            if not isinstance(c[k], list) or not c[k]:
                raise SystemExit(f"{slug}/algorithm.yml: compose.{k} must be a non-empty list of slugs")
            out[k] = {_yaml_scalar(x) for x in c[k]}
    return out


def composes(d: dict, tfk: str, bfr_slug: str) -> bool:
    """May dipole `d` be composed on the (total-field source, bfr) column? Always, unless the method
    restricts its matrix with `compose:`."""
    c = d.get("compose")
    if not c:
        return True
    return tfk in c.get("fieldmaps", {tfk}) and bfr_slug in c.get("bfrs", {bfr_slug})


def prepare_input(consumes: list[str], sources: dict[str, Path], dest: Path,
                  optional: "list[str] | tuple" = ()) -> None:
    """Populate dest with the consumed artifacts under their canonical filenames. An artifact in
    `optional` (the method's `optional_inputs:`) is skipped when the dataset doesn't have it."""
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for art in consumes:
        src = sources.get(art)
        if (src is None or not Path(src).exists()) and art in optional:
            continue
        if src is None or not Path(src).exists():
            # A plain Exception, NOT SystemExit: every per-run guard is `except Exception`, and a
            # SystemExit (a BaseException) escaped them all — one method wanting an artifact the
            # dataset lacks used to kill the whole shard mid-stage with no DNF row and no index flush.
            raise FileNotFoundError(f"missing source artifact '{art}' (looked for {src})")
        shutil.copy(src, dest / ARTIFACT_FILE[art])


# How long after the CLI's own deadline the scorer's backstop fires. Only reached when the CLI
# itself is wedged: normally the CLI kills the container, prints the reason and exits non-zero first.
_TIMEOUT_GRACE_S = 120.0


def _wait(proc: subprocess.Popen, budget: "float | None", limit: "float | None") -> None:
    """Wait for `proc`, killing its whole process group if `budget` seconds pass.

    Raises TimeoutError (short message — it becomes `dnf_reason`, which the leaderboard shows) or
    CalledProcessError, both of which the run loops already catch and turn into a DNF row for THIS
    run. That is the point of enforcing the cap here rather than leaning on the GitHub job timeout,
    which kills the shard and leaves its other runs with no rows at all.
    """
    try:
        rc = proc.wait(timeout=budget)
    except subprocess.TimeoutExpired:
        _kill_process_tree(proc, print)
        raise TimeoutError(f"timed out after {_human(limit or budget)} wall-clock limit") from None
    if rc != 0:
        raise subprocess.CalledProcessError(rc, proc.args)


def run_algo(algo: dict, input_dir: Path, output_dir: Path, runner: str = "local",
             overrides: "dict | None" = None) -> float:
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True)
    # A campaign's parity version is its base submission with fixed settings (repro_campaign.py);
    # explicit overrides still win over them.
    if algo.get("preset"):
        overrides = {**algo["preset"], **(overrides or {})}
    with MEMORY_GATE.hold(algo):   # waits (untimed) until this container's memory fits beside the others
        return _run_algo(algo, input_dir, output_dir, runner, overrides)


def _run_algo(algo: dict, input_dir: Path, output_dir: Path, runner: str,
              overrides: "dict | None") -> float:
    limit = timeout_s(algo.get("timeout_minutes"))
    t0 = time.time()
    if runner != "local":
        # Delegate to the installed `qsm-ci` CLI (a console script) rather than reimplementing the
        # container run here. The CLI resolves the folder, pulls the prebuilt image, mounts run.sh
        # read-only, and injects the QSMCI_* env vars (TE/B0/…) — the very env vars this scorer used
        # to omit, which DNF'd submissions that read acquisition params through them.
        # Ask the CLI's container runner to trace this run's memory/CPU over time into the output dir
        # (resources.json); score()/emit_volumes() later copy it next to the viewer volumes.
        env = {**os.environ, "QSMCI_RESOURCES_OUT": str(output_dir / "resources.json")}
        # The CLI enforces the cap itself (it owns the container name, so it can kill the container
        # and not just the client). Hand it the per-method budget via the env var it already reads,
        # and keep an outer cap a grace period later purely as a backstop for a wedged CLI process.
        # Always set the var, never just inherit it: a method that declares `timeout_minutes: 0`
        # means "no cap", and leaving an ambient $QSMCI_TIMEOUT in place would re-impose one.
        env["QSMCI_TIMEOUT"] = "0" if limit is None else str(limit)
        outer = None if limit is None else limit + _TIMEOUT_GRACE_S
        _wait(subprocess.Popen(cli_run_argv(algo, input_dir, output_dir, ARTIFACT_FILE, runner,
                                            overrides), env=env, start_new_session=True), outer, limit)
    else:
        if overrides:  # run.sh reads overrides from $IN/config.json (mirrors `qsm-ci run --set`)
            (input_dir / "config.json").write_text(json.dumps(overrides))
        _wait(subprocess.Popen(["bash", str(algo["dir"] / "run.sh"), str(input_dir), str(output_dir)],
                               start_new_session=True), limit, limit)
    return time.time() - t0


# Largest cluster of zero voxels inside the mask that _valid_mask still treats as values: a stored
# phase can be exactly 0 (Siemens phase has a level at exactly 0 rad), and a single-echo field map is
# then exactly 0 ppm there too. Such voxels lie scattered through the brain in clusters of a few
# voxels; a region a stage really dropped inside the brain is bigger than this.
VALID_MASK_MAX_ISOLATED_ZEROS = 8


def _valid_mask(volume: Path, base_mask: Path, out: Path, stage_mask: "Path | None" = None) -> Path:
    """Write the region of `base_mask` where a stage actually produced a value.

    Eroding stages (SHARP/V-SHARP/RESHARP/iSMV, Laplacian field-mapping, …) zero exactly the voxels
    they drop, so a field/χ's non-zero support is the stage's valid region. Threading this as the
    mask into the next stage stops a dipole from deconvolving a zero-field rim (which smears a blurry
    boundary). It is NOT the score mask: every run is scored over the full brain mask, so the rim a
    pipeline lost along the way counts against its final map.

    A zero (or non-finite) voxel counts as dropped when its cluster of such voxels touches the
    outside of `base_mask` (the rim, or a hole in the mask) or is bigger than
    VALID_MASK_MAX_ISOLATED_ZEROS voxels. A small cluster surrounded by values is a value that happens
    to be 0 and stays in: a single-echo field map is exactly 0 wherever the stored phase is, and
    holing the mask there made the next stage erode around each such voxel.

    `stage_mask`, when the stage wrote one (a field map's `fieldmask.nii.gz`), narrows the result
    further: it is the stage's own word on where its output is defined. Empty result → keep the base
    mask so the next stage still runs rather than crashing."""
    import nibabel as nib
    import numpy as np
    from scipy import ndimage

    v = nib.load(str(volume))
    data = v.get_fdata()
    valid = np.isfinite(data) & (data != 0)
    base = nib.load(str(base_mask)).get_fdata() > 0.5
    zero = base & ~valid
    if zero.any():
        conn = np.ones((3, 3, 3), bool)
        lab, n = ndimage.label(zero, structure=conn)
        size = np.bincount(lab.ravel(), minlength=n + 1)
        rim = ndimage.binary_dilation(~base, structure=conn, border_value=1) & zero
        touches = np.zeros(n + 1, bool)
        touches[np.unique(lab[rim])] = True
        keep = ~touches & (size <= VALID_MASK_MAX_ISOLATED_ZEROS)
        keep[0] = False
        valid |= keep[lab]
    m = valid & base
    if stage_mask is not None and Path(stage_mask).exists():
        m &= nib.load(str(stage_mask)).get_fdata() > 0.5
    if not m.any():
        m = base
    nib.save(nib.Nifti1Image(m.astype(np.uint8), v.affine), str(out))
    return out


def _finite(v) -> bool:
    """True if v is a real, finite number — a usable metric, not None/NaN/inf."""
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _fmt(v, spec: str = ".4f") -> str:
    """Format a metric, or 'n/a' when it's missing/non-finite — so a NaN output can't crash a print."""
    return format(v, spec) if _finite(v) else "n/a"


def score(recon: Path, artifact: str, gt_dir: Path, mask: Path, out_json: Path, meta: dict,
          emit_volumes_on: bool = False, truth: "Path | None" = None) -> dict:
    kind = ARTIFACT_KIND[artifact]
    # The reference defaults to gt_dir/<canonical file>; `truth` overrides it for artifacts whose
    # reference is NOT a groundtruth/ file — a generated r2prime scores against the phantom's true
    # R2′, which is an INPUT of the χ-separation datasets (inputs/r2prime.nii.gz).
    truth = truth if truth is not None else gt_dir / ARTIFACT_FILE[artifact]
    raw_mask = mask  # the full brain mask — also masks the viewer's error map
    # Score over the FULL brain mask: a voxel the method dropped (an eroded rim) or failed on counts
    # as error against the truth there, so covering the brain is rewarded over eroding it. (Runs used
    # to be scored only on their own non-zero support, which made erosion free; the scorer now also
    # reports `coverage` so the two effects can be told apart.) The valid-support mask is still what
    # a composed pipeline threads into its NEXT stage — see _valid_mask.
    seg = gt_dir / "dseg.nii.gz"
    component = {"chi-para": "para", "chi-dia": "dia"}.get(artifact)  # χ-sep source for region metrics
    # The in-vivo (2016 challenge) dataset DOES ship a dseg, but it follows a different label scheme
    # (0–11) than the sim phantom's tissue/blood/DGM/calcification labels, so its region metrics would
    # be meaningless. Withhold the seg for that track → the scorer's no-seg chi branch (global
    # NRMSE/HFEN/correlation/XSIM only), which is exactly the in-vivo metric set.
    use_seg = kind in ("chi", "chisep") and seg.exists() and meta["track"] != "invivo"
    # χ− per-ROI MSPE + orientation analysis (MEV) need the fibre-bundle WM sub-ROI atlas and the
    # fibre-to-B0 angle map, shipped in groundtruth as wm_rois.nii.gz / theta.nii.gz (the Ridani
    # reproduction datasets carry them; others don't → those χ− metrics are simply omitted).
    dia = kind == "chisep" and component == "dia"
    wm_rois = gt_dir / "wm_rois.nii.gz"
    theta = gt_dir / "theta.nii.gz"
    cmd = eval_argv(sys.executable, EVAL, recon, truth, kind, mask,
                    artifact, out_json, stage=meta["stage"], name=meta["name"], track=meta["track"],
                    runtime=meta.get("runtime"),
                    seg=seg if use_seg else None,
                    component=component,
                    wm_rois=wm_rois if (dia and wm_rois.exists()) else None,
                    theta=theta if (dia and theta.exists()) else None)
    subprocess.run(cmd, check=True)
    result = json.loads(out_json.read_text())
    # Per-region descriptive stats (present when the scorer got a seg): key the block by source —
    # 'chi' for a QSM map, 'para'/'dia' for a χ-sep component — so every run's `regions` payload has
    # one shape. It is written to a PER-RUN file results/<id>/regions.json (published to HF with the
    # run's volumes, then referenced by regions_url in index.json — exactly like resources.json), not
    # into index.json. For a plain QSM run we write it here and drop it from the row; a χ-sep
    # component keeps it on the returned row so _score_chisep can fold χ+ and χ− into ONE per-run file.
    if "regions" in result:
        result["regions"] = {component or "chi": result["regions"]}
        if component is None and "id" in meta:
            write_run_regions(meta["id"], result.pop("regions"))
    # A scorable recon yields finite metrics; an all-NaN / empty output makes the scorer emit
    # null/NaN. Record that as a clear DNF (not a metric-less "ok" row, and without crashing the
    # caller's formatted print) so the failure is legible instead of a cryptic format-string error.
    # An empty / all-NaN map is NOT a DNF: qsm_eval scores missing voxels as 0, so it lands as a real
    # row with coverage 0 and a near-zero score — which says exactly what happened, whereas "DNF"
    # reads as a crash. DNF is kept for outputs the scorer genuinely cannot evaluate.
    primary = (result.get("metrics") or {}).get("xsim" if kind in ("chi", "chisep") else "nrmse")
    if _finite(primary):
        result["status"] = "ok"
    else:
        result["status"] = "DNF"
        result["dnf_reason"] = "non-finite output (unscorable)"
    result.update({k: meta[k] for k in ("id", "slug", "mode", "variant", "params") if k in meta})
    if "combo" in meta:
        result["combo"] = meta["combo"]
    if emit_volumes_on and "id" in meta:
        # The container runner (docker/podman path) writes resources.json beside the recon in the
        # run's output dir; carry it into results/<id>/ so the web viewer can graph it.
        res = recon.parent / "resources.json"
        emit_volumes(meta["id"], recon, truth, raw_mask,
                     resources=res if res.exists() else None)
    return result


def id_suffix(track: str) -> str:
    """Run-id namespace for a track. The QSM sim track keeps the historical bare ids (`<slug>-iso`,
    `<slug>-cmp`, …) so a re-score overwrites the existing leaderboard entry in place; every other
    track (currently just `invivo`) appends `-<track>` so its runs live in a disjoint id space and
    never collide with the sim entries in results/index.json."""
    return "" if track == "sim" else f"-{track}"


# Tracks with NO ground truth (e.g. `repro` — the multi-scanner harmonization acquisitions): the
# composed matrix runs from raw inputs only (no gt total-field source), and each run's χ map is
# validated + archived by collect() instead of scored — the evaluation happens ACROSS runs
# (test-retest / inter-scanner agreement), after all acquisitions are reconstructed.
NO_GT_TRACKS = {"repro"}


def collect(recon: Path, mask: Path, meta: dict) -> dict:
    """No-ground-truth 'scoring': validate one run's χ map and archive it for cross-run analysis.

    Reproducibility-track runs are compared with EACH OTHER (same subject, different scanner/
    protocol/run), so there is nothing to score per run. Check the output is usable, record cheap
    within-mask stats, and keep the chimap under results/<id>/recon.nii.gz where the reproducibility
    evaluator and the web viewer find it."""
    import nibabel as nib
    import numpy as np
    row = {"name": meta["name"], "track": meta["track"], "stage": meta["stage"],
           "mode": meta["mode"], "runtime_s": round(meta.get("runtime") or 0.0, 1)}
    row.update({k: meta[k] for k in ("id", "slug", "variant", "params", "combo") if k in meta})
    try:
        data = nib.load(str(recon)).get_fdata()
        m = nib.load(str(mask)).get_fdata() > 0.5
        vals = data[m][np.isfinite(data[m])]
        if vals.size == 0 or not np.any(vals):
            row.update({"status": "DNF", "dnf_reason": "non-finite output (unusable)"})
            return row
        row["status"] = "ok"
        row["metrics"] = {"chi_mean": round(float(vals.mean()), 6),
                          "chi_sd": round(float(vals.std()), 6)}
        d = ROOT / "results" / meta["id"]
        d.mkdir(parents=True, exist_ok=True)
        shutil.copy(recon, d / "recon.nii.gz")
        res = recon.parent / "resources.json"
        if res.exists():
            shutil.copy(res, d / "resources.json")
    except Exception as e:  # noqa: BLE001 — one bad run must not sink the batch
        row.update({"status": "DNF", "dnf_reason": str(e)})
    return row


# Secondary reference for the in-vivo track: the STI χ33 map is scored by re-running the SAME dipole
# recon through the scorer against groundtruth/chimap-sti.nii.gz, and its metrics are merged into the
# primary (COSMOS) run under a `_sti` suffix. There is no second recon — just a second scoring pass.
STI_REFERENCE = "chimap-sti.nii.gz"


def score_secondary(recon: Path, gt_dir: Path, mask: Path, out_json: Path, meta: dict,
                    ref_file: str, suffix: str) -> dict:
    """Score `recon` against a SECONDARY ground-truth reference (`gt_dir/ref_file`) and return its
    metrics keyed with `suffix` appended (e.g. `nrmse` -> `nrmse_sti`). Used by the in-vivo track to
    add the STI χ33 reference alongside the primary COSMOS reference without a second recon. Returns
    {} if the reference file is absent (secondary is optional — primary behaviour is untouched)."""
    ref = gt_dir / ref_file
    if not ref.exists():
        return {}
    kind = ARTIFACT_KIND["chimap"]
    cmd = eval_argv(sys.executable, EVAL, recon, ref, kind, mask, "chimap", out_json,  # full mask, as score()
                    stage=meta["stage"], name=meta["name"], track=meta["track"],
                    runtime=meta.get("runtime"))
    subprocess.run(cmd, check=True)
    metrics = (json.loads(out_json.read_text()).get("metrics") or {})
    return {f"{k}{suffix}": v for k, v in metrics.items()}


def dnf(rid, slug, name, stage, mode, track, combo=None, variant="default", reason=None):
    """A did-not-finish row. `reason` (the exception text, or "upstream … DNF") lands in dnf_reason
    so the leaderboard can say WHY, not just that it failed."""
    e = {"name": name, "track": track, "stage": stage, "mode": mode,
         "status": "DNF", "metrics": {}, "id": rid, "slug": slug, "variant": variant}
    if combo:
        e["combo"] = combo
    if reason:
        e["dnf_reason"] = str(reason)
    return e


class Failed:
    """What a composed upstream stage (field-mapping / bfr / R2′ generation) returns instead of its
    output when it DNFs: the key its downstream combos are built from, plus the reason — so the
    caller can emit a DNF row for every pipeline that would have consumed it. Before this, a failed
    upstream stage simply returned None and its pipelines were skipped, which left every PREVIOUS
    score for those pipeline ids sitting in index.json as "ok" — indistinguishable from fresh."""
    def __init__(self, key, reason):
        self.key, self.reason = key, str(reason)


def _stamp_phantom(rows: list, phantom: "str | None") -> list:
    """Record which phantom (scripts/datasets.json key) each run row was scored on. Only stamped when
    --phantom was given; older index entries (and legacy invocations) carry no field, and consumers
    treat absence as the track's default phantom."""
    if phantom:
        for r in rows:
            r["phantom"] = phantom
    return rows


def _stamp_inputs(rows: list, level: "str | None") -> list:
    """Record the χ-separation input level each row was scored on (`inputs: "l3"`). Rows scored on the
    dataset's own (ground-truth) inputs carry no field, as every existing row; consumers treat absence
    as "gt"."""
    if level and level != "gt":
        for r in rows:
            r["inputs"] = level
    return rows


def _stamp_resource_summary(run):
    """Copy the resource summary — peak memory, avg + peak CPU — from a run's resources.json onto the
    run row, next to runtime_s, so the leaderboard and findings figures read it directly instead of
    fetching the full time-series. Best-effort: a run with no trace (a sub-2s run, or the local runner
    which doesn't sample) simply leaves the fields absent, and the figure drops it from those axes."""
    try:
        p = ROOT / "results" / run["id"] / "resources.json"
        if not p.exists():
            return
        d = json.loads(p.read_text())
    except Exception:  # noqa: BLE001 — profiling is best-effort; never sink a run over it
        return
    for k in ("mem_peak_bytes", "cpu_cores_avg", "cpu_cores_max"):
        if d.get(k):
            run[k] = d[k]


def _clear_dnf_results(run):
    """A DNF run must not inherit the PREVIOUS run's artifacts. results/<id>/ is gitignored scratch,
    but a self-hosted runner reuses its workspace, so the recon/error volumes, resources.json and
    regions.json of the last successful run of this id are still sitting there. Nothing on the DNF
    path writes that directory, so publish_volumes.py would upload the old volumes and attach their
    URLs to the new DNF row, and _stamp_resource_summary would stamp the old peak memory onto it —
    a failed run showing a working viewer and a plausible memory figure. Delete the directory."""
    if run.get("status") != "DNF":
        return
    d = ROOT / "results" / str(run.get("id") or "")
    if run.get("id") and d.is_dir():
        shutil.rmtree(d, ignore_errors=True)


_SCORING_ENV: "dict | None" = None


def scoring_env() -> dict:
    """The environment that computed this job's metrics: the interpreter plus the numeric stack.

    Read out of the MODULES THAT ARE ACTUALLY LOADED (`numpy.__version__`), not out of
    eval/requirements.txt — the requirement file states what was asked for, this states what ran.
    Metric values depend on the numpy/scipy build (#211): the requirements are pinned now, but the
    jobs that install them historically took whatever interpreter their runner defaulted to (3.10
    on the self-hosted scoring box, 3.12 hosted), and the rows already on the leaderboard were
    produced over months across all of them. Stamping it per row is what makes a published number
    say which environment produced it, and what will show whether an interpreter pin is really in
    effect on every runner.

    Best-effort per package: a package that is absent or exposes no `__version__` is simply left
    out rather than sinking a scored row over a version string. Computed once per process."""
    global _SCORING_ENV
    if _SCORING_ENV is None:
        env = {"python": platform.python_version()}
        # pillow is imported as PIL; qsm_eval's QC renders go through it, so its build is part of
        # the scoring environment too.
        for key, mod in (("numpy", "numpy"), ("scipy", "scipy"), ("nibabel", "nibabel"),
                         ("pillow", "PIL")):
            try:
                env[key] = str(importlib.import_module(mod).__version__)
            except Exception:  # noqa: BLE001 — not installed, or no __version__: fall back to the dist
                try:
                    env[key] = importlib.metadata.version(key)
                except Exception:  # noqa: BLE001 — nothing to record for this package
                    pass
        _SCORING_ENV = env
    return _SCORING_ENV


# Set by _on_sigint: this process is being stopped (Ctrl-C, or a runner that signals the step's
# process group on cancel). RunsFile then treats the job as torn down, exactly as for the marker.
_ABORTING = False


def _on_sigint(signum, frame):
    global _ABORTING
    _ABORTING = True
    signal.default_int_handler(signum, frame)   # still a KeyboardInterrupt, as before


class RunsFile(list):
    """The `runs` list of a --runs-out job, persisted after EVERY append/extend (atomic replace).

    A CI score job is killed at its wall-clock cap, or cancelled when a newer commit supersedes it.
    The runs file used to be written only at the very end, so a job that had finished 30 of its 34
    pipelines handed the merge job nothing. Now the rows already scored survive: the merge job
    publishes them (the row ids are complete, scored results), and `mark_done()` — written only when
    the run really finished — is what tells it whether the task is complete (see score_state.py).

    Teardown. When the job is cancelled (a newer run's copy of the task supersedes it) or hits its
    wall-clock cap, the runner stops the score step's shell but this process can outlive it, and
    score.yml's always() teardown then `docker kill`s the job's containers. Each killed container
    makes its `qsm-ci run` exit 1, which the run loops turn into a DNF row ("non-zero exit status
    1") — and the always() upload ships it, so merge used to publish DNF rows, with no `params`,
    for methods that were simply killed mid-run (run 40979461975: nltv/fansi-nltgv tuned in-vivo).
    The exit status cannot tell that kill from a genuine crash: a container that is OOM-killed
    also exits 137, and the CLI reports both as 1. So teardown is signalled explicitly instead:
    score.yml touches `runs-<id>.aborted` BEFORE it kills anything (and a SIGINT to this process
    does the same in-process). From then on a DNF row is not a result — it is dropped, the task
    gets no `.done` marker, and the id keeps its previous row until the superseding/next run
    rescores it. Rows scored before teardown, DNF ones included (a per-method timeout from _wait is
    a real result), are already on disk and are kept; so is an ok row that finishes during it."""

    def __init__(self, path: Path):
        super().__init__()
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        # A self-hosted runner reuses its workspace: an earlier job's marker must not abort this one.
        self.aborted_marker.unlink(missing_ok=True)
        self.flush()

    @property
    def aborted_marker(self) -> Path:
        return self.path.with_suffix(".aborted")

    def aborting(self) -> bool:
        """True once the job is being torn down (see the class docstring)."""
        return _ABORTING or self.aborted_marker.exists()

    def _results(self, rows: list) -> list:
        """The rows that are still results: during teardown a DNF is the kill, not the method."""
        if not self.aborting():
            return rows
        dropped = [r for r in rows if r.get("status") == "DNF"]
        for r in dropped:
            print(f"  teardown  {r.get('id')}: DNF during cancellation/cap not recorded "
                  f"({r.get('dnf_reason', '')}); it keeps its previous row", flush=True)
        return [r for r in rows if r.get("status") != "DNF"]

    def flush(self) -> None:
        tmp = self.path.with_name(self.path.name + ".tmp")
        tmp.write_text(json.dumps(list(self), indent=2) + "\n")
        tmp.replace(self.path)

    @staticmethod
    def stamp(row: dict) -> dict:
        """Tag a row with the CI run that scored it (QSMCI_RUN = "<run id>.<attempt>", QSMCI_SHA =
        the commit) AND with the environment that computed its metrics (`ci_env`, see scoring_env).

        Score runs overlap, so merge_index.py uses `ci_run` to make sure an OLDER run's merge
        landing late never overwrites a NEWER run's row (or its volumes on the Hub).

        `ci_env` goes on the ROW, not once per index.json, deliberately:
          * index.json is assembled by merge_index.py from the LATEST index on main plus the rows
            this run changed — a document-level key written here would be read off the current
            index and dropped, so it could not survive a merge at all;
          * its rows are not one environment. They are merged from many runs on different runners
            (self-hosted and hosted, historically different interpreters), so a single index-wide
            value would be false for most of them;
          * per row it also stays inside merge_index's changed-row diff: a rescore in a different
            environment registers as a changed row and is re-applied, instead of silently keeping
            the old row's provenance.
        The cost of repeating the same constant is small and bounded: over the current 1168 rows,
        +8% raw (2.15 -> 2.33 MiB) but only +3 KB gzipped (0.233 -> 0.236 MiB), which is what the
        website actually downloads.

        Stamped under exactly the same condition as `ci_run` — a CI run id is present, and the row
        is not already stamped by another run. The same stamp records WHEN the row was scored
        (`scored_at`, UTC) and which version of each method it ran (`method_versions`, see
        provenance.py) — the submission page shows both. Local runs stay unstamped (their rows are
        scratch and are never published) and an already-stamped row keeps the environment it was
        scored in."""
        run, sha = os.environ.get("QSMCI_RUN"), os.environ.get("QSMCI_SHA")
        if run and "ci_run" not in row:
            row["ci_run"] = run
            if sha:
                row["ci_sha"] = sha
            row["ci_env"] = dict(scoring_env())   # a copy per row: rows stay independent documents
            row["scored_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            versions = {s: v for s in row_methods(row) if (v := method_commit(s, sha))}
            if versions:
                row["method_versions"] = versions
        return row

    def append(self, row) -> None:
        self.extend([row])

    def extend(self, rows) -> None:
        rows = self._results(list(rows))
        if not rows:
            return
        super().extend(self.stamp(r) for r in rows)
        self.flush()

    def mark_done(self) -> "Path | None":
        """Write the `.done` marker and return it — or, during teardown, None: a task whose killed
        runs were dropped is NOT complete, and must be planned again."""
        self.flush()
        if self.aborting():
            return None
        marker = self.path.with_suffix(".done")
        marker.write_text(f"{len(self)}\n")
        return marker


def flush_index(runs):
    """Merge the current runs into results/index.json (replace matching ids) and write immediately,
    so a long run's progress is visible on the leaderboard as it goes. Per-region stats never travel
    on the rows — they are written to per-run results/<id>/regions.json files at score time (see
    write_run_regions) and surfaced via regions_url, so index.json stays lean.

    Upserts through merge_index.upsert — the same routine the CI merge job uses — so a rescore
    replaces rows where they already sit instead of moving them to the end of the file."""
    idx = ROOT / "results" / "index.json"
    idx.parent.mkdir(parents=True, exist_ok=True)
    for r in runs:
        _clear_dnf_results(r)
        _stamp_resource_summary(r)
    existing = json.loads(idx.read_text()).get("runs", []) if idx.exists() else []
    merged = merge_index.upsert(existing, runs)
    idx.write_text(json.dumps({"generated": None, "runs": merged}, indent=2) + "\n")
    return len(merged)


def load_index_runs(path: "Path | None" = None) -> list:
    try:
        return json.loads((path or ROOT / "results" / "index.json").read_text()).get("runs") or []
    except (OSError, ValueError):
        return []


# --resume: which rows a re-run would only reproduce. The rule lives in score_fresh.py, shared with
# score_plan.py (which leaves a lent-runner part whose every run is fresh unscheduled).
from score_fresh import RESUME_SCORER_PATHS, row_members  # noqa: E402,F401
import score_fresh  # noqa: E402


def _git_changed(base: str, head: str) -> "set[str] | None":
    """Files changed in base..head outside `[skip score]` commits, or None when git cannot tell."""
    return score_fresh.git_changed(base, head, ROOT)


def fresh_cell_ids(rows: list, head: str = "HEAD", changed=_git_changed, modes=("composed",)) -> frozenset:
    """--resume: ids of rows (composed cells by default; `modes` adds isolated runs) that re-running
    would only reproduce. A row is fresh when it scored OK in CI at a commit (`ci_sha`) that is an
    ancestor of `head`, and nothing it depends on changed since: no RESUME_SCORER_PATHS file, no file
    under algorithms/<m>/ for any method m it ran (which pins each method's image, run.sh and
    parameters), counting only commits without `[skip score]`. A cell a cancelled or capped job already
    published is then not run again when the next run re-plans that job. Anything git cannot answer
    counts as stale, so the worst case is re-running a cell, never keeping a stale score."""
    return score_fresh.fresh_ids(rows, head, changed, modes)


# ---------------------------------------------------------------------------------------------------
# Isolated evaluation: each stage/span fed its GROUND-TRUTH consumed artifacts, scored vs GT. Each
# (algorithm, variant) is an independent run, so they fan out over the pool (_pmap). Hoisted from
# main()'s nested closures — everything they used to capture (args, the GT source map, the GT dir,
# the raw mask, the track, the emit-volumes flag) is now passed explicitly.
# ---------------------------------------------------------------------------------------------------

def iso_variants(a: dict) -> list:
    """Expand an algorithm into its isolated runs: always its defaults, plus a second "tuned" variant
    when it declares `tuned:` params (same isolated inputs, overrides applied) so the leaderboard's
    default/tuned toggle has both. Each element is (algo, variant_name, overrides_or_None)."""
    vs = [("default", None)]
    if a.get("tuned"):
        vs.append(("tuned", a["tuned"]))
    return [(a, name, ov) for name, ov in vs]


# χ-separation folds its two produced source maps into one leaderboard row: χ+ → para_*, χ− → dia_*.
CHISEP_PREFIX = {"chi-para": "para", "chi-dia": "dia"}


def _qsm_eval():
    """The scorer module (eval/qsm_eval.py), imported in-process for the χ-sep metrics that need both
    source maps at once (the per-component metrics go through the scorer subprocess in score())."""
    if str(EVAL.parent) not in sys.path:
        sys.path.insert(0, str(EVAL.parent))
    return importlib.import_module("qsm_eval")


def _chisep_joint(odir, gt, mask) -> "dict | None":
    """The χ-separation metrics that need BOTH sources (qsm_eval.chisep_joint_metrics): split vs
    total error RMS (brain and region-weighted), the whole-brain regression leakage
    (para_leak / dia_leak) and the regional excess (dia_fe_excess, para_wm_excess,
    para_calc_excess). Region terms need groundtruth/dseg.nii.gz. Returns None if a map can't be
    read."""
    import numpy as np
    qe = _qsm_eval()
    try:
        rp, rd = qe.load(odir / ARTIFACT_FILE["chi-para"]), qe.load(odir / ARTIFACT_FILE["chi-dia"])
        gp, gd = qe.load(gt / ARTIFACT_FILE["chi-para"]), qe.load(gt / ARTIFACT_FILE["chi-dia"])
        m = (qe.load(mask) > 0.5).astype(np.uint8)
    except Exception:  # noqa: BLE001 — a missing/unreadable map just means "no joint numbers"
        return None
    seg_p = gt / "dseg.nii.gz"
    seg = np.rint(qe.load(seg_p)).astype(np.int32) if seg_p.exists() else None
    if seg is not None and seg.shape != m.shape:
        seg = None
    if not (rp.shape == rd.shape == gp.shape == gd.shape == m.shape):
        return None
    return qe.chisep_joint_metrics(rp, rd, gp, gd, m, seg)


def _score_chisep(a, sfx, variant, overrides, odir, gt, mask, rt, args,
                  rid=None, mode="isolated", stage=None, combo=None):
    """Score a χ-separation run's two source maps (χ+, χ−) and fold them into ONE leaderboard row with
    para_*/dia_* prefixed metrics and domain='chisep' — the chi-sep leaderboard shows one row per
    method with χ+ vs χ− columns, not two separate rows. A DNF in either component marks the row DNF.

    The defaults score an isolated run under the historical `<slug>-iso<sfx>` id; the GRE-only composed
    matrix (run_chisep_composed) passes its own `rid`, mode="composed", the combined stage string and a
    `combo` dict ({r2prime_generation, chi_separation}), reusing the same two-component fold.

    Metrics per source (scorer subprocess): xsim/nrmse/correlation, Ridani MSPE, region calibration;
    then the metrics needing both sources (_chisep_joint): split/total error RMS, the whole-brain
    regression leakage (para_leak / dia_leak) and the regional excess terms."""
    rid = rid or f"{a['slug']}-iso{sfx}"
    stage = stage or a["stage"]
    regobj = {}  # accumulate χ+ / χ− region blocks → ONE per-run results/<id>/regions.json below
    row = {"id": rid, "slug": a["slug"], "name": a.get("name", a["slug"]), "stage": stage, "mode": mode,
           "track": args.track, "runtime_s": rt, "variant": variant, "domain": "chisep",
           "kind": "chisep", "metrics": {}, "status": "ok"}
    if overrides:
        row["params"] = overrides
    if combo:
        row["combo"] = combo
    for art in a["produces"]:
        pfx = CHISEP_PREFIX.get(art, art)
        meta = {"id": f"{rid}-{pfx}", "slug": a["slug"], "name": a["slug"], "stage": stage,
                "mode": mode, "track": args.track, "runtime": rt, "variant": variant}
        # emit_volumes off: the two components would collide on one id; chi-sep viewer volumes are a
        # later feature. We only need each component's metrics here.
        r = score(odir / ARTIFACT_FILE[art], art, gt, mask,
                  args.work / f"{mode[:3]}_{rid}_{pfx}.json", meta, emit_volumes_on=False)
        for k, v in (r.get("metrics") or {}).items():
            row["metrics"][f"{pfx}_{k}"] = v
        if r.get("regions"):  # per-component regional stats ({'para': …} / {'dia': …})
            regobj.update(r["regions"])
        if r.get("status") == "DNF":
            row["status"], row["dnf_reason"] = "DNF", r.get("dnf_reason", "")
        m = r.get("metrics") or {}
        shown = ("DNF" if r.get("status") == "DNF"
                 else f"xsim={_fmt(m.get('xsim'))} nrmse={_fmt(m.get('nrmse'), '.2f')}%")
        print(f"  {mode:<9} {rid:<16} {variant:<8} {art:<11} {shown}")
    if row["status"] != "DNF":  # split/total error + leakage (needs both GT + both recon maps)
        jt = _chisep_joint(odir, gt, mask)
        if jt:
            row["metrics"].update({k: (None if isinstance(v, float) and not math.isfinite(v) else v)
                                   for k, v in jt.items()})
            print(f"  {mode:<9} {rid:<16} {variant:<8} {'joint':<11} "
                  f"split_rms_rw={_fmt(jt.get('split_rms_rw'), '.1f')} "
                  f"total_rms_rw={_fmt(jt.get('total_rms_rw'), '.1f')} "
                  f"para_leak={_fmt(jt['para_leak'])} dia_leak={_fmt(jt['dia_leak'])}")
    # Viewer volumes: emit both sources under the run id (results/<id>/) — χ+ as the plain set and χ−
    # with a "-dia" suffix, so the detail viewer's χ+/χ− toggle can load either. The container runner
    # writes one resources.json (memory/CPU-over-time) beside the outputs for the whole run; carry it
    # on the χ+ set so the detail page graphs CPU/RAM for χ-sep methods too, like the QSM ones.
    if args.emit_volumes:
        res = odir / "resources.json"
        emit_volumes(rid, odir / ARTIFACT_FILE["chi-para"], gt / ARTIFACT_FILE["chi-para"], mask,
                     resources=res if res.exists() else None)
        emit_volumes(rid, odir / ARTIFACT_FILE["chi-dia"], gt / ARTIFACT_FILE["chi-dia"], mask, suffix="-dia")
    write_run_regions(rid, regobj)  # one per-run file carrying both χ+ and χ− region blocks
    return row


def _smoke_crop(idir, consumes, box):
    """Crop each spatial input to a central box for a --smoke run (compute reduction): the method only
    has to RUN and emit a valid output, not score, so fewer voxels = a much faster iterative run while
    fully-convolutional networks just pad back up. Voxel resolution and the echo dim are preserved."""
    import nibabel as nib
    import numpy as np
    for art in consumes:
        if art == "params":
            continue
        f = idir / ARTIFACT_FILE[art]
        if not f.exists():
            continue
        im = nib.load(str(f))
        d = np.asarray(im.dataobj)
        sl = tuple(slice((n - box) // 2, (n - box) // 2 + box) if n > box else slice(None)
                   for n in d.shape[:3]) + tuple(slice(None) for _ in d.shape[3:])
        # The crop moves the volume's origin, so the affine translation has to move with it —
        # otherwise every cropped input's header describes a box that is (box-n)/2 voxels off in
        # each axis, and the cropped inputs silently disagree with each other's world coordinates.
        aff = im.affine.copy()
        aff[:3, 3] += im.affine[:3, :3] @ np.array([sl[i].start or 0 for i in range(3)], float)
        nib.save(nib.Nifti1Image(d[sl], aff, im.header), str(f))


def _reference_shape(idir, consumes):
    """The 3D grid every produced artifact must be on: the mask's, or — for brain-extraction, which
    produces the mask rather than consuming one — the first three axes of a spatial input."""
    import nibabel as nib
    # mask first: it is the grid the contract defines every 3D artifact against.
    for art in ["mask"] + [c for c in consumes if c not in ("params", "mask")]:
        f = idir / ARTIFACT_FILE[art]
        if f.exists():
            return nib.load(str(f)).shape[:3]
    return None


def _smoke_check(a, sfx, variant, odir, rt, args, idir=None):
    """--smoke gate: the method ran — did it emit each produced artifact as a valid (present, correctly
    shaped, finite, non-empty) volume? No scoring; a crash / missing / empty / non-finite output is a
    DNF that fails the check. This is what --smoke swaps in for score(): prove it runs, cheaply.

    "Correctly shaped" means exactly the cropped input grid, in 3D. Without that, a method that
    ignores the crop and reconstructs at full size — or writes a 4D volume for a 3D artifact —
    passed the PR gate and only failed later, against the real ground truth, in a full rescore."""
    import nibabel as nib
    import numpy as np
    want = _reference_shape(idir, a["consumes"]) if idir is not None else None
    rid = f"{a['slug']}-iso{sfx}"
    row = {"id": rid, "slug": a["slug"], "name": a.get("name", a["slug"]), "stage": a["stage"],
           "mode": "isolated", "track": args.track, "runtime_s": rt, "variant": variant,
           "metrics": {}, "status": "ok", "smoke": True}
    if a["stage"] == "chi-separation":
        row["domain"] = "chisep"
    for art in a["produces"]:
        f = odir / ARTIFACT_FILE[art]
        if not f.exists():
            reason = "not written"
        else:
            d = np.asarray(nib.load(str(f)).dataobj, dtype="float32")
            if want is not None and d.shape != tuple(want):
                reason = f"shape {tuple(d.shape)} != expected {tuple(want)}"
            elif not np.isfinite(d).any() or not np.any(d != 0):
                reason = "empty / non-finite"
            else:
                reason = None
        print(f"  smoke     {a['slug']:<16} {variant:<8} {art:<11} {'ok' if reason is None else 'DNF (' + reason + ')'}")
        if reason:
            row["status"] = "DNF"
            row["dnf_reason"] = f"{art}: {reason}"
    return row


def iso_run_id(slug: str, variant: str, args) -> str:
    """An isolated run's row id, as do_isolated names it (score_plan.iso_unit_ids mirrors it)."""
    return (f"{slug}-iso{'' if variant == 'default' else '-tuned'}{id_suffix(args.track)}"
            f"{getattr(args, 'phantom_sfx', '')}{getattr(args, 'inputs_sfx', '')}")


def do_isolated(task, args, gt_sources, gt, mask):
    """Run + score one isolated (algorithm, variant) task. Returns a list of result rows (one per
    produced artifact — χ-separation folds its two into one), or a single DNF row on any failure —
    never raises, so _pmap can't be sunk."""
    a, variant, overrides = task
    sfx = "" if variant == "default" else "-tuned"          # variant suffix (work paths)
    # + track namespace + phantom namespace (run ids): the track's default phantom adds nothing
    # (legacy ids preserved); a non-default phantom appends -<phantom-id>.
    # + input-level namespace: --inputs l3 appends -l3, so degraded-input rows sit beside the
    # ground-truth-input rows instead of overwriting them.
    idsfx = sfx + id_suffix(args.track) + getattr(args, "phantom_sfx", "") + getattr(args, "inputs_sfx", "")
    idir = args.work / f"iso_{a['slug']}{idsfx}_in"
    odir = args.work / f"iso_{a['slug']}{idsfx}_out"
    try:
        prepare_input(a["consumes"], gt_sources, idir, a.get("optional", ()))
        run_overrides = overrides
        if args.smoke:
            _smoke_crop(idir, a["consumes"], a.get("smoke_box") or args.smoke_box)
            # Fold in any --smoke-only param overrides (e.g. MoDIP's few-epoch cap) on top of the
            # variant's params. score.yml runs without --smoke, so it keeps the full defaults.
            if a.get("smoke_params"):
                run_overrides = {**(overrides or {}), **a["smoke_params"]}
        rt = run_algo(a, idir, odir, args.runner, run_overrides)
        prods = a["produces"]
        if args.smoke:  # smoke: prove it runs + emits a valid output, don't score
            return [_smoke_check(a, idsfx, variant, odir, rt, args, idir)]
        if len(prods) > 1 and all(ARTIFACT_KIND.get(p) == "chisep" for p in prods):
            return [_score_chisep(a, idsfx, variant, overrides, odir, gt, mask, rt, args)]
        out = []
        for art in prods:
            meta = {"id": f"{a['slug']}-iso{idsfx}", "slug": a["slug"], "name": a.get("name", a["slug"]),
                    "stage": a["stage"], "mode": "isolated", "track": args.track, "runtime": rt,
                    "variant": variant}
            if overrides:
                meta["params"] = overrides
            # A generated r2prime scores against the phantom's TRUE R2′ — an input of the χ-separation
            # datasets (gt_sources maps it to inputs/r2prime.nii.gz), not a groundtruth/ file.
            r = score(odir / ARTIFACT_FILE[art], art, gt, mask,
                      args.work / f"iso_{a['slug']}{idsfx}.json", meta, args.emit_volumes,
                      truth=gt_sources.get(art) if art == "r2prime" else None)
            if a["stage"] == "r2prime-generation":
                # Group R2′ generators with the χ-separation family in results/index.json — they only
                # run on chisep-track phantoms and surface on that leaderboard (stage distinguishes them).
                r["domain"] = "chisep"
            # In-vivo track: score the SAME chimap against the secondary STI χ33 reference too, and
            # merge its metrics under a `_sti` suffix (nrmse_sti, xsim_sti, …). COSMOS keeps the
            # unsuffixed keys. Skipped silently if chimap-sti.nii.gz isn't shipped (sim untouched).
            if args.track == "invivo" and art == "chimap" and r.get("status") != "DNF":
                sti = score_secondary(odir / ARTIFACT_FILE[art], gt, mask,
                                      args.work / f"iso_{a['slug']}{idsfx}_sti.json", meta,
                                      STI_REFERENCE, "_sti")
                r.setdefault("metrics", {}).update(sti)
            out.append(r)
            m = r["metrics"]
            if r.get("status") == "DNF":
                print(f"  isolated  {a['slug']:<16} {variant:<8} {art:<11} DNF ({r.get('dnf_reason','')})")
            else:
                print(f"  isolated  {a['slug']:<16} {variant:<8} {art:<11} "
                      f"xsim={_fmt(m.get('xsim'))} nrmse={_fmt(m.get('nrmse'), '.2f')}%")
        return out
    except Exception as e:  # DNF — record and continue
        print(f"  isolated  {a['slug']:<16} {variant:<8} DNF ({e})")
        return [dnf(f"{a['slug']}-iso{idsfx}", a["slug"], a.get("name", a["slug"]), a["stage"],
                    "isolated", args.track, variant=variant, reason=e)]


def run_isolated(args, algos, gt_sources, gt, mask, iso_target, runs: list) -> None:
    """Isolated (independent runs -> parallel). Restricts to `iso_target` when set, expands each
    algorithm into its default/tuned variants, applies the --shard round-robin, runs them over the
    pool, appends the rows to `runs`, and flushes the index unless writing a shard file."""
    iso_algos = [a for a in algos if not (iso_target and a["slug"] != iso_target)]
    if getattr(args, "inputs", "gt") != "gt":
        # At a degraded level only χ-separation is scored isolated. An R2′ generator reads the raw GRE
        # magnitude, the same at every level, so its ground-truth-level run already scores it; it is
        # still in `algos` because it feeds this level's GRE-only grid (run_chisep_composed).
        iso_algos = [a for a in iso_algos if a["stage"] == "chi-separation"]
    if not getattr(args, "smoke", False):
        # A stage the scorer cannot score (brain-extraction: its output IS the mask, and there is no
        # metric set for one) only ever produced a DNF row (`'mask'`), so it is not run. The smoke
        # gate (evaluate.yml) still runs it to check the submission works.
        iso_algos = [a for a in iso_algos if scorable(a["stage"])]
    iso_tasks = [t for a in iso_algos for t in iso_variants(a)]
    if getattr(args, "inputs", "gt") != "gt":
        # Degraded inputs score each method at its published defaults only: the tuned values were
        # optimised on the ground-truth inputs, and the realistic-input board has no Tuned toggle.
        iso_tasks = [t for t in iso_tasks if t[1] == "default"]
    variants = getattr(args, "variants", None)
    if variants:
        # --variants: score_plan.py's split of an isolated pair too long for one lent-runner job
        # (INR-QSM: ~5-7 h per inversion) into one job per variant.
        keep = set(variants.split(","))
        iso_tasks = [t for t in iso_tasks if t[1] in keep]
    if getattr(args, "resume", False):
        # --resume: an isolated run already scored at an up-to-date commit is not run again.
        fresh = fresh_cell_ids(load_index_runs(), modes=("isolated",))
        kept = [t for t in iso_tasks if iso_run_id(t[0]["slug"], t[1], args) not in fresh]
        if len(kept) < len(iso_tasks):
            print(f"  isolated  --resume: {len(iso_tasks) - len(kept)} run(s) already scored at an "
                  "up-to-date commit, skipped")
        iso_tasks = kept
    iso_tasks = shard_partition(iso_tasks, args.shard)  # --shard: round-robin over a stable order
    for out in _pmap(iso_tasks, lambda task: do_isolated(task, args, gt_sources, gt, mask)):
        runs.extend(_stamp_inputs(_stamp_phantom(out, getattr(args, "phantom", None)),
                                  getattr(args, "inputs", "gt")))
    if not args.runs_out:
        flush_index(runs)


# ---------------------------------------------------------------------------------------------------
# Composed evaluation: (field-mapping) x bfr x dipole, chaining real outputs, plus spans. Dependency
# order is fieldmap -> bfr -> dipole, so each stage is a barrier; every combo within a stage is
# independent, so each stage fans out over the pool. bfr outputs are cached and reused across dipole
# methods (the N×M matrix). Hoisted from main()'s nested closures — everything they captured (args,
# the GT source map, the GT dir, the raw mask, the caches) is now passed explicitly.
# ---------------------------------------------------------------------------------------------------

def tf_emit_owner(col_owner, span_owner, owns_col, owns_span) -> set:
    """--emit-intermediates: which total-field sources THIS shard is responsible for publishing.

    The viewer's intermediate maps are per COLUMN, not per pipeline, so each must be written once per
    acquisition however the matrix is split up. A bfr's localfield already is: its column belongs to
    exactly one shard. A field map is not — it is RE-RUN in every shard that owns a column consuming
    it. So pin publication to the shard owning the FIRST column that consumes it (bfr columns in
    their stable order, then span columns): across the n shards each field map is written exactly
    once, for any n. Sharding off owns every column, so every source comes back.

    A --focus run isn't sharded, so it publishes every field map it built. When the focus is a bfr
    those are unchanged, and re-publishing them is near-free (identical content is deduplicated
    Hub-side) — and it keeps the set self-healing if one ever went missing. What the caller should
    avoid is emitting from a run that rebuilds the upstream purely to feed something else: repro.yml
    only passes --emit-intermediates when the changed slug is itself a field-mapping or bfr method."""
    first = {}
    for tfk, bs in col_owner:
        first.setdefault(tfk, ("col", tfk, bs))
    for tfk, ss in span_owner:
        first.setdefault(tfk, ("span", tfk, ss))
    return {tfk for tfk, (kind, t, x) in first.items()
            if (owns_col(t, x) if kind == "col" else owns_span(t, x))}


def do_fieldmap(f, args, gt_sources, mask):
    """Run one field-mapping submission on raw inputs, returning
    (slug, totalfield, valid-mask, runtime, trace) or None on DNF."""
    idir, odir = args.work / f"cmp_fm_{f['slug']}_in", args.work / f"cmp_fm_{f['slug']}_out"
    try:
        prepare_input(f["consumes"], gt_sources, idir, f.get("optional", ()))
        fm_rt = run_algo(f, idir, odir, args.runner)
        tf = odir / "totalfield.nii.gz"
        # A field-mapping method may erode (e.g. Laplacian unwrapping) or leave voxels without a
        # field (MCPC-3D-S) — carry its valid region, narrowed by its own field mask if it wrote one.
        fm_mask = _valid_mask(tf, mask, odir / "validmask.nii.gz", odir / "fieldmask.nii.gz")
        trace = [(f"field-mapping:{f['slug']}", odir / "resources.json", fm_rt)]
        return (f["slug"], tf, fm_mask, fm_rt, trace)
    except Exception as e:
        print(f"  composed  fieldmap {f['slug']} DNF ({e}) — its pipelines are recorded as DNF")
        return Failed(f["slug"], e)


def do_bfr(task, args, gt_sources):
    """Run one (totalfield source, bfr) BFR within the incoming valid region, returning
    ((tfk, bfr slug), (localfield, valid-mask, cumulative runtime, trace)) or None on DNF."""
    tfk, tfp, tf_mask, fm_rt, fm_trace, b = task
    idir, odir = args.work / f"cmp_{tfk}_{b['slug']}_in", args.work / f"cmp_{tfk}_{b['slug']}_out"
    try:
        # Run within the incoming valid region (not the full mask) so a field-mapping erosion
        # already narrows the boundary before the BFR erodes further.
        src = dict(gt_sources); src["totalfield"] = tfp; src["mask"] = tf_mask
        prepare_input(b["consumes"], src, idir, b.get("optional", ()))
        bfr_rt = run_algo(b, idir, odir, args.runner)
        lf = odir / "localfield.nii.gz"
        bfr_mask = _valid_mask(lf, tf_mask, odir / "validmask.nii.gz")
        trace = fm_trace + [(f"bfr:{b['slug']}", odir / "resources.json", bfr_rt)]
        return ((tfk, b["slug"]), (lf, bfr_mask, fm_rt + bfr_rt, trace))
    except Exception as e:
        print(f"  composed  {tfk}+{b['slug']} bfr DNF ({e}) — its pipelines are recorded as DNF")
        return Failed((tfk, b["slug"]), e)


def do_dipole(task, args, gt_sources, gt, mask, lf_cache):
    """Invert one cached localfield with one dipole method, score the final chimap, and overwrite the
    single-stage resources.json with the whole-pipeline concatenated trace. Returns the result row
    (or a DNF row on failure)."""
    tfk, b, d = task
    combo = f"{b['slug']}+{d['slug']}" if tfk == "gt" else f"{tfk}+{b['slug']}+{d['slug']}"
    cid = f"{tfk}~{b['slug']}~{d['slug']}-cmp" + getattr(args, "phantom_sfx", "")
    cinfo = {"field_mapping": tfk, "bfr": b["slug"], "dipole": d["slug"]}
    stage = "bfr+dipole" if tfk == "gt" else "field-mapping+bfr+dipole"
    try:
        lf, bfr_mask, upstream_rt, upstream_trace = lf_cache[(tfk, b["slug"])]
        # Invert within the BFR's eroded region — not the original full mask — so the dipole
        # never deconvolves a zero-field rim into a blurry boundary.
        src = dict(gt_sources); src["localfield"] = lf; src["mask"] = bfr_mask
        idir, odir = args.work / f"cmp_{cid}_in", args.work / f"cmp_{cid}_out"
        prepare_input(d["consumes"], src, idir, d.get("optional", ()))
        rt = run_algo(d, idir, odir, args.runner)
        # runtime_s is the whole pipeline's wall-clock: field-mapping + BFR (upstream_rt) + dipole.
        meta = {"id": cid, "slug": combo, "name": combo, "stage": stage,
                "mode": "composed", "track": args.track, "runtime": upstream_rt + rt, "combo": cinfo}
        if args.track in NO_GT_TRACKS:
            r = collect(odir / "chimap.nii.gz", mask, meta)
        else:
            r = score(odir / "chimap.nii.gz", "chimap", gt, mask,
                      args.work / f"cmp_{cid}.json", meta, args.emit_volumes)
        # The submission page for this composed run must graph the WHOLE pipeline, so overwrite
        # the single-stage resources.json emit_volumes() copied (the dipole's alone) with the
        # concatenation of every stage's trace, in execution order, with cumulative offsets —
        # its span then matches runtime_s and the metrics/NiiVue image on that page.
        _emit_composed_resources(
            cid, upstream_trace + [(f"dipole:{d['slug']}", odir / "resources.json", rt)],
            args.emit_volumes)
        m = r.get("metrics") or {}
        if r.get("status") == "DNF":
            print(f"  composed  {combo:<34} DNF ({r.get('dnf_reason','')})")
        elif args.track in NO_GT_TRACKS:
            print(f"  composed  {combo:<34} chimap collected "
                  f"(mean={_fmt(m.get('chi_mean'))} sd={_fmt(m.get('chi_sd'))})")
        else:
            print(f"  composed  {combo:<34} chimap xsim={_fmt(m.get('xsim'))} "
                  f"nrmse_dt={_fmt(m.get('nrmse_detrend'), '.2f')}%")
        return r
    except Exception as e:
        print(f"  composed  {combo:<34} DNF ({e})")
        return dnf(cid, combo, combo, stage, "composed", args.track, cinfo, reason=e)


def do_span(task, args, gt_sources, gt, mask, tf_sources):
    """Run + score one span submission (bfr+dipole / end-to-end), returning its result row (or DNF).

    A bfr+dipole span consumes the total field, so it is composed with a total-field SOURCE — the
    ground truth ("gt") or a field-mapping submission's output — exactly like a BFR method. `task` is
    (span, totalfield-source key); the run is tagged combo={field_mapping: key} and staged
    "bfr+dipole" (gt) or "field-mapping+bfr+dipole" (a field map), so it lands under the matching
    field-mapping on the leaderboard instead of being pinned to the ground-truth field. An end-to-end
    span consumes phase and does its own field-mapping, so it runs once from GT (no upstream field
    map, no combo)."""
    s, tfk = task
    consumes_tf = "totalfield" in s["consumes"]
    upstream_rt, upstream_trace, src = 0.0, [], dict(gt_sources)
    if consumes_tf:
        tfp, tf_mask, upstream_rt, upstream_trace = tf_sources[tfk]
        src["totalfield"], src["mask"] = tfp, tf_mask
        # A field map written with QSMART's echo fit comes with its reliability map R_0 (the
        # laplacian-qsmrs wrapper writes it beside the field), which QSMART takes as an optional input.
        rel = Path(tfp).parent / ARTIFACT_FILE["reliability"]
        if rel.exists():
            src["reliability"] = rel
        stage = "bfr+dipole" if tfk == "gt" else "field-mapping+bfr+dipole"
        combo = {"field_mapping": tfk}
        # gt reuses the historical "{slug}-cmp" id (so a re-score overwrites the old ground-truth-field
        # span run in place, leaving no orphan); a field-map gets its own "{fm}~{slug}-cmp" id.
        cid = f"{s['slug']}-cmp" if tfk == "gt" else f"{tfk}~{s['slug']}-cmp"
    else:                                       # end-to-end: from GT phase, its own field-mapping
        stage, combo, cid = s["stage"], None, f"{s['slug']}-cmp"
    cid += getattr(args, "phantom_sfx", "")     # non-default phantom -> disjoint id space
    idir, odir = args.work / f"cmp_{cid}_in", args.work / f"cmp_{cid}_out"
    try:
        prepare_input(s["consumes"], src, idir, s.get("optional", ()))
        rt = run_algo(s, idir, odir, args.runner)
        meta = {"id": cid, "slug": s["slug"], "name": s.get("name", s["slug"]), "stage": stage,
                "mode": "composed", "track": args.track, "runtime": upstream_rt + rt}
        if combo is not None:
            meta["combo"] = combo
        if args.track in NO_GT_TRACKS:
            r = collect(odir / "chimap.nii.gz", mask, meta)
        else:
            r = score(odir / "chimap.nii.gz", "chimap", gt, mask,
                      args.work / f"cmp_{cid}.json", meta, args.emit_volumes)
        # A field-mapping-composed span is a two-stage pipeline, so its viewer trace concatenates the
        # field-mapping stage with the span (matching runtime_s); a gt/end-to-end span is a single run.
        if upstream_trace:
            _emit_composed_resources(
                cid, upstream_trace + [(f"{s['stage']}:{s['slug']}", odir / "resources.json", rt)],
                args.emit_volumes)
        m = r.get("metrics") or {}
        if r.get("status") == "DNF":
            print(f"  composed  {cid:<34} DNF ({r.get('dnf_reason','')})")
        elif args.track in NO_GT_TRACKS:
            print(f"  composed  {cid:<34} chimap collected "
                  f"(mean={_fmt(m.get('chi_mean'))} sd={_fmt(m.get('chi_sd'))})")
        else:
            print(f"  composed  {cid:<34} chimap xsim={_fmt(m.get('xsim'))} "
                  f"nrmse_dt={_fmt(m.get('nrmse_detrend'), '.2f')}%")
        return r
    except Exception as e:
        print(f"  composed  {cid:<28} DNF ({e})")
        return dnf(cid, s["slug"], s.get("name", s["slug"]), stage, "composed", args.track, combo,
                   reason=e)


class ComposedPlan:
    """What run_composed will run, and which of it THIS shard owns — see plan_composed."""

    def __init__(self, *, fmap, bfr, dipole, tf_spans, e2e_spans, no_gt, gt_source, fm_keys, col_owner,
                 span_owner, owns_col, owns_span, composes=composes, cells=None, skipped=0):
        self.fmap, self.bfr, self.dipole = fmap, bfr, dipole
        self.tf_spans, self.e2e_spans = tf_spans, e2e_spans
        self.no_gt, self.fm_keys = no_gt, fm_keys
        self.gt_source = gt_source   # the ground-truth total field is one of this run's sources
        self.col_owner, self.span_owner = col_owner, span_owner
        self.owns_col, self.owns_span = owns_col, owns_span
        self.composes = composes   # composes(), narrowed by any campaign chain and --cells / --resume
        self.cells = cells         # every composed cell this job runs, in --cells order (before its range is taken)
        self.skipped = skipped     # cells of this part --resume found already scored and fresh


def parse_cells(spec: "str | None") -> "tuple[int, int] | None":
    """--cells k/n → (k, n), 0 ≤ k < n."""
    if not spec:
        return None
    k, _, n = str(spec).partition("/")
    k, n = int(k), int(n)
    if not (n >= 1 and 0 <= k < n):
        raise SystemExit(f"--cells {spec}: expected k/n with 0 <= k < n")
    return k, n


def cell_range(n_cells: int, k: int, n: int) -> range:
    """Part k of n contiguous, near-equal ranges over n_cells cells (score_plan.cell_range mirrors it)."""
    return range(k * n_cells // n, (k + 1) * n_cells // n)


def cell_id(cell: tuple, sfx: str = "") -> str:
    """A composed cell's run id: ("cell", tfk, bfr, dipole) as do_dipole names it, ("span", tfk, span)
    as do_span does."""
    return (f"{cell[1]}~{cell[2]}~{cell[3]}-cmp{sfx}" if cell[0] == "cell" else f"{cell[1]}~{cell[2]}-cmp{sfx}")


def plan_composed(algos, focus, track, shard_i, shard_n, fieldmaps=None, cells=None,
                  skip=frozenset(), sfx: str = "") -> ComposedPlan:
    """The pure half of run_composed: which submissions enter the matrix (after --focus pinning), the
    total-field sources, the stable COLUMN ordering the --shard partition runs over, and which
    columns this shard owns. No I/O, so tests can check the ownership arithmetic directly.

    `fieldmaps` (--fieldmaps; a set of "gt" and/or field-mapping slugs, None = all) keeps only those
    total-field sources, so one method's composed matrix can be split into one job per field map (the
    highmem-long tier). End-to-end spans have no total-field source; they stay with the "gt" part.

    `fmap` (field-mapping methods) and `e2e_spans` come back already pruned to this shard: a field
    map runs only in shards that own a column consuming it, and end-to-end spans are round-robined
    like isolated runs. `col_owner` / `span_owner` keep the FULL ordering (every shard must agree on
    it) and `owns_col(tfk, bfr_slug)` / `owns_span(tfk, span_slug)` answer for this shard.

    A field-mapping focus composes only its OWN field map: the ground-truth columns (gt~bfr~dipole)
    do not involve it and belong to the bfr / dipole methods' jobs. It used to run them too, doubling
    every field-mapping focus job (laplacian-qsmrs: 36 columns instead of 18).

    `cells` = (k, n) (--cells k/n, score_plan.py's split of a focus job too long for one runner):
    after the --fieldmaps / --shard selection, list this job's composed cells in a stable order
    (every (source, bfr, dipole) column-major, then every (source, bfr+dipole span)) and
    keep the k-th of n contiguous ranges. Contiguous keeps a part's cells in few columns, so each
    part computes few field maps and local fields; the union of the n parts is the whole job. End-to-
    end spans stay with part 0 (score_plan gives the isolated runs to part 0 too).

    `skip` (--resume): ids of cells already scored at an up-to-date commit (fresh_cell_ids). They are
    dropped AFTER the range split, so the parts of one run partition the same list whatever any of
    them skips, and a column / field map whose cells are all skipped is not computed. `sfx` is the
    phantom's run-id suffix, to match those ids."""
    def _owns(index):
        return shard_owns(index, shard_i, shard_n)

    fmap = [a for a in algos if "totalfield" in a["produces"]]
    bfr = [a for a in algos if "localfield" in a["produces"]]
    dipole = [a for a in algos if a["stage"] == "dipole"]
    spans = [a for a in algos if "chimap" in a["produces"] and a["stage"] != "dipole"]

    if focus:  # pin the focus's own stage to it; every combo that includes it still runs
        f = next((a for a in algos if a["slug"] == focus), None)
        if f is None:
            fmap, bfr, dipole, spans = [], [], [], []
        elif f["stage"] == "dipole":
            dipole, spans = [f], []
            # A `compose:`-restricted dipole only needs the columns it will invert: skip computing
            # the other bfr local fields / field maps in its focus job.
            c = f.get("compose") or {}
            if "bfrs" in c:
                bfr = [b for b in bfr if b["slug"] in c["bfrs"]]
            if "fieldmaps" in c:
                fmap = [m for m in fmap if m["slug"] in c["fieldmaps"]]
        elif "localfield" in f["produces"]:      # a bfr (or unwrap+bfr) — this bfr × all dipoles
            bfr, spans = [f], []
        elif "totalfield" in f["produces"]:      # a field-mapping — this map through the matrix
            fmap, spans = [f], []
            fieldmaps = {f["slug"]} if fieldmaps is None else set(fieldmaps) - {"gt"}
        elif f["stage"] in ("chi-separation", "r2prime-generation"):
            # χ-separation / R2′-generation never enter the QSM matrix; their GRE-only combos are
            # run_chisep_composed's job (called instead of this on chisep-track phantoms).
            fmap, bfr, dipole, spans = [], [], [], []
        else:                                     # a bfr+dipole / end-to-end span
            # A bfr+dipole span consumes the total field, so still compose it with every field-mapping
            # (plus gt); an end-to-end span runs from phase, so it has no field-mapping upstream.
            bfr, dipole, spans = [], [], [f]
            fmap = [a for a in algos if "totalfield" in a["produces"]] if "totalfield" in f["consumes"] else []

    # A no-ground-truth track has no gt total field to chain from: every pipeline starts from a
    # real field-mapping submission (or is an end-to-end span running from raw phase).
    no_gt = track in NO_GT_TRACKS
    if fieldmaps is not None:
        fmap = [f for f in fmap if f["slug"] in fieldmaps]
        if "gt" not in fieldmaps:
            spans = [s for s in spans if "totalfield" in s["consumes"]]
    gt_source = not no_gt and (fieldmaps is None or "gt" in fieldmaps)

    # A campaign's field-mapping variant (repro_campaign.py) carries a `chain`: the bfrs, dipoles and
    # spans it composes with, one authors' pipeline instead of the whole matrix. Taken from the full
    # field-mapping list, before --shard prunes it, so every shard agrees on the columns.
    chains = {f["slug"]: f["chain"] for f in fmap if f.get("chain")}
    in_chain = lambda tfk, kind, slug: tfk not in chains or slug in chains[tfk][kind]

    # --shard: own each composed COLUMN = (totalfield-source, bfr) via round-robin over a stable
    # ordering. A column's bfr localfield is computed in exactly one shard (no cross-shard bfr
    # recomputation); a field-map runs only in shards that own a column consuming it.
    fm_keys = (["gt"] if gt_source else []) + sorted(f["slug"] for f in fmap)
    col_owner = {(tfk, bs): idx for idx, (tfk, bs)
                 in enumerate((tfk, b["slug"]) for tfk in fm_keys for b in sorted(bfr, key=lambda x: x["slug"])
                              if in_chain(tfk, "bfrs", b["slug"]))}
    # A column outside col_owner (a chain leaves it out) is owned by no shard.
    owns_col = lambda tfk, bs: (tfk, bs) in col_owner and _owns(col_owner[(tfk, bs)])
    # bfr+dipole spans (TGV, NeXtQSM, MEDI, QSMART, …) consume the total field, so each composes with
    # every total-field source (gt + each field-map); treat each (source, span) as its own shard column
    # so it runs in exactly one shard and that shard runs the field-map it needs. end-to-end spans run
    # once from GT phase.
    tf_spans = sorted([s for s in spans if "totalfield" in s["consumes"]], key=lambda x: x["slug"])
    e2e_spans = sorted([s for s in spans if "totalfield" not in s["consumes"]], key=lambda x: x["slug"])
    span_owner = {(tfk, s["slug"]): idx for idx, (tfk, s)
                  in enumerate((tfk, s) for tfk in fm_keys for s in tf_spans
                               if in_chain(tfk, "spans", s["slug"]))}
    owns_span = lambda tfk, ss: (tfk, ss) in span_owner and _owns(span_owner[(tfk, ss)])

    if shard_n is not None:
        needed_fm = {tfk for (tfk, bs) in col_owner if tfk != "gt" and owns_col(tfk, bs)}
        needed_fm |= {tfk for (tfk, ss) in span_owner if tfk != "gt" and owns_span(tfk, ss)}
        fmap = [f for f in fmap if f["slug"] in needed_fm]
        e2e_spans = [s for idx, s in enumerate(e2e_spans) if _owns(idx)]  # == shard_partition

    composes_ = lambda d, tfk, bs: composes(d, tfk, bs) and in_chain(tfk, "dipoles", d["slug"])  # noqa: E731
    # Every composed cell this job runs, in the stable order --cells splits (score_plan mirrors it).
    order = [("cell", tfk, bs, d["slug"]) for (tfk, bs) in col_owner if owns_col(tfk, bs)
             for d in sorted(dipole, key=lambda x: x["slug"]) if composes_(d, tfk, bs)]
    order += [("span", tfk, ss) for (tfk, ss) in span_owner if owns_span(tfk, ss)]
    skipped = 0
    if cells is not None or skip:
        keep = order
        if cells is not None:
            keep = [order[i] for i in cell_range(len(order), *cells)]
            if cells[0] != 0:
                e2e_spans = []
        kept = [c for c in keep if cell_id(c, sfx) not in skip]
        skipped = len(keep) - len(kept)
        own_cells = {c[1:] for c in kept if c[0] == "cell"}
        own_spans = {c[1:] for c in kept if c[0] == "span"}
        own_cols = {(tfk, bs) for (tfk, bs, _) in own_cells}
        owns_col = lambda tfk, bs: (tfk, bs) in own_cols  # noqa: E731
        owns_span = lambda tfk, ss: (tfk, ss) in own_spans  # noqa: E731
        base = composes_
        composes_ = lambda d, tfk, bs: base(d, tfk, bs) and (tfk, bs, d["slug"]) in own_cells  # noqa: E731
        needed_fm = {tfk for (tfk, _) in own_cols | own_spans if tfk != "gt"}
        fmap = [f for f in fmap if f["slug"] in needed_fm]

    return ComposedPlan(fmap=fmap, bfr=bfr, dipole=dipole, tf_spans=tf_spans, e2e_spans=e2e_spans,
                        no_gt=no_gt, gt_source=gt_source, fm_keys=fm_keys, col_owner=col_owner, span_owner=span_owner,
                        owns_col=owns_col, owns_span=owns_span, composes=composes_, cells=order,
                        skipped=skipped)


def _skip_ids(args) -> frozenset:
    """Run ids listed in --skip-ids (blank lines and #-comments ignored); empty without the flag."""
    path = getattr(args, "skip_ids", None)
    if not path:
        return frozenset()
    ids = frozenset(ln.strip() for ln in Path(path).read_text().splitlines()
                    if ln.strip() and not ln.lstrip().startswith("#"))
    print(f"  composed  --skip-ids: {len(ids)} run id(s) already computed are left out")
    return ids


def run_composed(args, algos, gt_sources, gt, mask, shard_i, shard_n, runs: list) -> None:
    """Composed: (field-mapping) x bfr x dipole, chaining real outputs, plus spans.

    Preserves the exact stage ordering, the --focus pinning, the --shard COLUMN partition (a column =
    (totalfield-source, bfr); its bfr localfield is computed in exactly one shard), the bfr-output
    caching reused across dipole methods (the N×M matrix), and the _pmap fan-out per stage. Appends
    result rows to `runs` and flushes the index (unless writing a shard file) after the dipole stage,
    exactly as before. The selection/ownership arithmetic is plan_composed's."""
    fieldmaps = set(args.fieldmaps.split(",")) if getattr(args, "fieldmaps", None) else None
    sfx = getattr(args, "phantom_sfx", "")
    skip = fresh_cell_ids(load_index_runs()) if getattr(args, "resume", False) else frozenset()
    skip = skip | _skip_ids(args)   # --skip-ids: cells an earlier campaign tranche already computed
    plan = plan_composed(algos, args.focus, args.track, shard_i, shard_n, fieldmaps,
                         parse_cells(getattr(args, "cells", None)), skip, sfx)
    if getattr(args, "cells", None):
        k, n = parse_cells(args.cells)
        part = cell_range(len(plan.cells), k, n)
        print(f"  composed  --cells {args.cells}: cells {part.start}-{part.stop - 1} of {len(plan.cells)}")
    if plan.skipped:
        print(f"  composed  --resume: {plan.skipped} cell(s) already scored at an up-to-date commit, skipped")
    fmap, bfr, dipole, tf_spans, e2e_spans = plan.fmap, plan.bfr, plan.dipole, plan.tf_spans, plan.e2e_spans
    owns_col, owns_span = plan.owns_col, plan.owns_span
    # --emit-intermediates: which field maps THIS shard publishes (see tf_emit_owner).
    emit_inter = getattr(args, "emit_intermediates", False)
    emit_tf = (tf_emit_owner(plan.col_owner, plan.span_owner, owns_col, owns_span)
               if emit_inter else set())

    # Stage 1 — totalfield sources: the ground-truth field ("gt") plus each field-mapping
    # submission's output (run on raw inputs), so the matrix can start from raw phase.
    # Each source is (totalfield, valid-region mask, cumulative runtime s) so downstream stages
    # inherit any erosion and can accumulate the full pipeline's wall-clock time. The ground-truth
    # field costs nothing to "produce", so its runtime is 0.
    # Each source carries (totalfield, valid-region mask, cumulative runtime s, stage-traces),
    # where stage-traces is the ordered list of (name, resources.json path, duration s) for every
    # stage run so far — so the composed run can concatenate the whole pipeline's memory/CPU trace
    # (not just the final stage's). The ground-truth field ran no stage, so its list is empty.
    tf_sources: dict[str, tuple] = {} if not plan.gt_source else {
        "gt": (gt / ARTIFACT_FILE["totalfield"], mask, 0.0, [])}

    failed_fm: dict[str, str] = {}          # field-map slug -> reason
    for res in _pmap(fmap, lambda f: do_fieldmap(f, args, gt_sources, mask)):
        if isinstance(res, Failed):
            failed_fm[res.key] = res.reason
        elif res:
            tf_sources[res[0]] = (res[1], res[2], res[3], res[4])
            if res[0] in emit_tf:
                emit_intermediate(args.phantom, f"{res[0]}__totalfield", res[1])

    # Stage 2 — bfr: localfield for each (totalfield source, bfr), keyed (tfk, bfr slug).
    # Each entry caches (localfield, valid-region mask, cumulative runtime s) so the dipole
    # inherits any erosion and the upstream field-mapping + BFR wall-clock time.
    lf_cache: dict[tuple, tuple] = {}
    bfr_tasks = [(tfk, tfp, tf_mask, fm_rt, fm_trace, b)
                 for tfk, (tfp, tf_mask, fm_rt, fm_trace) in tf_sources.items()
                 for b in bfr if owns_col(tfk, b["slug"])]  # --shard: only this shard's columns
    failed_bfr: dict[tuple, str] = {}       # (tfk, bfr slug) -> reason
    for res in _pmap(bfr_tasks, lambda task: do_bfr(task, args, gt_sources)):
        if isinstance(res, Failed):
            failed_bfr[res.key] = res.reason
        elif res:
            lf_cache[res[0]] = res[1]
            if emit_inter:   # this shard owns the column, so this is the only place it is written
                emit_intermediate(args.phantom, f"{res[0][0]}_{res[0][1]}__localfield", res[1][0])

    # Every pipeline an upstream DNF took down gets its own DNF row (reason = the upstream failure),
    # so a re-score REPLACES the previous score for that pipeline id instead of leaving it in
    # index.json as a stale "ok". Columns are enumerated exactly as the run stages below would have.
    upstream_dnf: list = []
    for tfk, why in failed_fm.items():
        reason = f"upstream field-mapping {tfk} DNF: {why}"
        for b in bfr:
            if owns_col(tfk, b["slug"]):
                for d in dipole:
                    if not plan.composes(d, tfk, b["slug"]):
                        continue
                    upstream_dnf.append(dnf(
                        f"{tfk}~{b['slug']}~{d['slug']}-cmp{sfx}", f"{tfk}+{b['slug']}+{d['slug']}",
                        f"{tfk}+{b['slug']}+{d['slug']}", "field-mapping+bfr+dipole", "composed",
                        args.track, {"field_mapping": tfk, "bfr": b["slug"], "dipole": d["slug"]},
                        reason=reason))
        for s in tf_spans:
            if owns_span(tfk, s["slug"]):
                upstream_dnf.append(dnf(
                    f"{tfk}~{s['slug']}-cmp{sfx}", s["slug"], s.get("name", s["slug"]),
                    "field-mapping+bfr+dipole", "composed", args.track, {"field_mapping": tfk},
                    reason=reason))
    for (tfk, bs), why in failed_bfr.items():
        reason = f"upstream bfr {bs} DNF: {why}"
        for d in dipole:
            if not plan.composes(d, tfk, bs):
                continue
            combo = f"{bs}+{d['slug']}" if tfk == "gt" else f"{tfk}+{bs}+{d['slug']}"
            upstream_dnf.append(dnf(
                f"{tfk}~{bs}~{d['slug']}-cmp{sfx}", combo, combo,
                "bfr+dipole" if tfk == "gt" else "field-mapping+bfr+dipole", "composed", args.track,
                {"field_mapping": tfk, "bfr": bs, "dipole": d["slug"]}, reason=reason))
    if upstream_dnf:
        print(f"  composed  {len(upstream_dnf)} pipeline(s) recorded as DNF after an upstream failure")
        runs.extend(_stamp_phantom(upstream_dnf, getattr(args, "phantom", None)))

    # --columns-only stops here: the two upstream stages ARE the whole job when all we want is the
    # per-column total field / local field for the viewer. That is 2 + 2x12 = 26 runs per harmonization
    # acquisition instead of the 660-pipeline matrix, because the dipole stage is what multiplies out.
    if getattr(args, "columns_only", False):
        print(f"  columns-only: {len(tf_sources)} field map(s), {len(lf_cache)} local field(s) — "
              "skipping the dipole stage and spans")
        return

    # Stage 3 — dipole: invert each cached localfield with every dipole method.
    dip_tasks = [(tfk, b, d) for tfk in tf_sources for b in bfr
                 if (tfk, b["slug"]) in lf_cache for d in dipole if plan.composes(d, tfk, b["slug"])]
    for r in _pmap(dip_tasks, lambda task: do_dipole(task, args, gt_sources, gt, mask, lf_cache)):
        runs.extend(_stamp_phantom([r], getattr(args, "phantom", None)))
    if not args.runs_out:
        flush_index(runs)

    # Stage 4 — spans. bfr+dipole spans compose with each total-field source produced above (this
    # shard's owned (source, span) columns only); end-to-end spans run once from GT phase.
    span_tasks = [(s, tfk) for tfk in tf_sources for s in tf_spans if owns_span(tfk, s["slug"])]
    span_tasks += [(s, "gt") for s in e2e_spans]
    for r in _pmap(span_tasks, lambda t: do_span(t, args, gt_sources, gt, mask, tf_sources)):
        runs.extend(_stamp_phantom([r], getattr(args, "phantom", None)))


# ---------------------------------------------------------------------------------------------------
# GRE-only composed evaluation (chisep-track phantoms): r2prime-generation × chi-separation.
#
# The GRE-only condition asks: what does χ-separation sacrifice when no spin-echo acquisition provides
# a measured R2 (so no true R2′ = R2* − R2)? Each R2′ GENERATOR estimates R2′ from the multi-echo GRE
# magnitude alone; its output then replaces the phantom's true r2prime for every R2′-consuming
# χ-separation method, with all other inputs unchanged (still the isolated ground-truth boundary).
# That isolates exactly ONE variable — R2′ fidelity — so a composed run pairs 1:1 with the method's
# isolated run (same GT everywhere else) and the leaderboard can chart "full acquisition vs GRE-only"
# per method. χ-sep methods that never read r2prime (e.g. R2*-QSM, DECOMPOSE) are natively GRE-only;
# their isolated runs already ARE the GRE-only condition, so they get no combos here.
#
# The grid exists at every input level. With --inputs l3 "all other inputs" are the level's
# (inputs-l3/: local field, χ, per-echo χ and the eroded mask), the generators read the same raw
# (noisy) GRE magnitude with the level's mask, and the generated R2′ replaces the level's fitted
# r2prime. So an L3 combo pairs 1:1 with the method's L3 isolated run, as a ground-truth combo does
# with its ground-truth run. Ids gain the level suffix (`<gen>~<sep>-cmp[-<phantom>]-l3`) and rows
# carry inputs: "l3", so the two grids sit side by side in results/index.json.
# ---------------------------------------------------------------------------------------------------

def do_r2gen(g, args, gt_sources):
    """Run one R2′ generator on the raw GRE inputs, returning (slug, r2prime path, runtime, trace)
    or None on DNF (its combos are skipped, mirroring a DNF'd field-mapping)."""
    lv = getattr(args, "phantom_sfx", "") + getattr(args, "inputs_sfx", "")   # keep levels apart in --work
    idir, odir = args.work / f"cmp_r2g_{g['slug']}{lv}_in", args.work / f"cmp_r2g_{g['slug']}{lv}_out"
    try:
        # `optional` as in do_isolated: R2PRIMEnet (QSM.rs) declares `optional_inputs: [r2star]` for
        # port parity only. No dataset ships an R2*, so it is skipped and the method fits its own.
        prepare_input(g["consumes"], gt_sources, idir, g.get("optional", ()))
        rt = run_algo(g, idir, odir, args.runner)
        r2p = odir / ARTIFACT_FILE["r2prime"]
        if not r2p.exists():
            raise FileNotFoundError("r2prime.nii.gz not written")
        return (g["slug"], r2p, rt, [(f"r2prime-generation:{g['slug']}", odir / "resources.json", rt)])
    except Exception as e:
        print(f"  composed  r2gen {g['slug']} DNF ({e}) — its pipelines are recorded as DNF")
        return Failed(g["slug"], e)


def combo_id(gen_slug: str, sep_slug: str, args) -> str:
    """Run id of a GRE-only combo: `<gen>~<sep>-cmp`, then the phantom namespace (non-default phantoms)
    and the input-level namespace (-l3), in the same order as an isolated id's suffixes."""
    return (f"{gen_slug}~{sep_slug}-cmp" + getattr(args, "phantom_sfx", "")
            + getattr(args, "inputs_sfx", ""))


def do_chisep_composed(task, args, gt_sources, gt, mask, r2p_cache):
    """Run one (R2′ generator, χ-separation method) combo: the generator's cached R2′ replaces the
    true r2prime, everything else stays at the input level's boundary (ground truth, or inputs-l3/
    under --inputs l3). Scored exactly like an isolated χ-sep run (two components folded into one
    row) under `<gen>~<sep>-cmp[-<phantom>][-l3]` with mode=composed and
    combo={r2prime_generation, chi_separation}. The full brain mask is kept — an R2′ of 0 is a valid
    value, so (unlike an eroding BFR) a generator's zero voxels must not shrink the analysis region."""
    gk, c = task
    cid = combo_id(gk, c["slug"], args)
    combo = {"r2prime_generation": gk, "chi_separation": c["slug"]}
    stage = "r2prime-generation+chi-separation"
    try:
        r2p, gen_rt, gen_trace = r2p_cache[gk]
        src = dict(gt_sources); src["r2prime"] = r2p
        idir, odir = args.work / f"cmp_{cid}_in", args.work / f"cmp_{cid}_out"
        prepare_input(c["consumes"], src, idir, c.get("optional", ()))
        rt = run_algo(c, idir, odir, args.runner)
        row = _score_chisep(c, "", "default", None, odir, gt, mask, gen_rt + rt, args,
                            rid=cid, mode="composed", stage=stage, combo=combo)
        _emit_composed_resources(
            cid, gen_trace + [(f"chi-separation:{c['slug']}", odir / "resources.json", rt)],
            args.emit_volumes)
        return row
    except Exception as e:
        print(f"  composed  {cid:<34} DNF ({e})")
        row = dnf(cid, c["slug"], c.get("name", c["slug"]), stage, "composed", args.track, combo,
                  reason=e)
        row["domain"] = "chisep"
        return row


def run_chisep_composed(args, algos, gt_sources, gt, mask, runs: list) -> None:
    """The GRE-only matrix: every R2′ generator × every R2′-consuming χ-separation method.

    Focus semantics (mirrors score.yml's job ownership so a full re-run never runs a combo twice):
    a χ-separation method's --focus job owns ALL its combos (every generator × it); a generator's
    --focus job runs NO combos here (score.yml fans a changed generator out into the χ-sep methods'
    focus jobs instead). Unfocused runs (local full scoring) enumerate the whole grid, --shard
    round-robin over (generator, method) pairs; a generator is (re)run in each shard that owns one
    of its pairs — generators are cheap relative to the χ-sep methods they feed."""
    gens = sorted((a for a in algos if a["stage"] == "r2prime-generation"), key=lambda a: a["slug"])
    seps = sorted((a for a in algos if a["stage"] == "chi-separation" and "r2prime" in a["consumes"]),
                  key=lambda a: a["slug"])
    if args.focus:
        f = next((a for a in algos if a["slug"] == args.focus), None)
        if f is None or f["stage"] != "chi-separation" or "r2prime" not in f["consumes"]:
            return  # a generator focus (isolated-only here) or a non-χ-sep / GRE-native focus
        seps = [f]
    # A method trained for one field strength (`field_strength:`, e.g. R2PRIMEnet-7T) is composed only
    # on phantoms at that field, as QSMxT refuses a field-specific network off its field (R2PRIMEnet
    # off 3 T); here, off-distribution R2′ made
    # chisep-ilsqr hit its 2 h cap on a 3 T phantom (DNF, run 41577320951). Not planned at all — no
    # rows — and said so here; scripts/prune_inapplicable.py drops rows scored before this rule.
    b0 = phantom_field_strength(getattr(args, "phantom", None), gt_sources.get("params"))
    for kind, group in (("generator", gens), ("χ-separation method", seps)):
        for a in group:
            if not field_matches(a.get("field_strength"), b0):
                print(f"  composed  not applicable: {kind} {a['slug']} is trained for "
                      f"{a['field_strength']:g} T only and this phantom is {b0:g} T — its GRE-only "
                      "combos are not planned")
    gens = [g for g in gens if field_matches(g.get("field_strength"), b0)]
    seps = [c for c in seps if field_matches(c.get("field_strength"), b0)]
    if not gens or not seps:
        return
    pairs = shard_partition([(g, c) for g in gens for c in seps], args.shard)
    if not pairs:
        return

    # Stage 1 — each generator needed by this shard's pairs runs once on the raw GRE inputs,
    # SERIALLY (like stage 2): with three generators, the pool (QSM_CI_JOBS=2) ran the two ONNX
    # U-Nets (r2primenet + r2primenet-7t) concurrently, and on the 6-echo Ridani phantoms that
    # OOM-killed every hosted focus job's VM ("runner received a shutdown signal", 24 jobs,
    # 2026-08-26). Generators are seconds-to-minutes each; cross-method parallelism comes from the
    # CI job matrix.
    need = {g["slug"]: g for g, _ in pairs}
    r2p_cache: dict[str, tuple] = {}
    failed_gen: dict[str, str] = {}
    for g in need.values():
        res = do_r2gen(g, args, gt_sources)
        if isinstance(res, Failed):
            failed_gen[res.key] = res.reason
        elif res:
            r2p_cache[res[0]] = (res[1], res[2], res[3])
    # A failed generator's combos become DNF rows (not silent skips), so a re-score replaces their
    # previous scores instead of leaving stale "ok" rows — same rule as run_composed.
    stamp = lambda rows: _stamp_inputs(_stamp_phantom(rows, getattr(args, "phantom", None)),  # noqa: E731
                                       getattr(args, "inputs", "gt"))
    for g, c in pairs:
        if g["slug"] in failed_gen:
            row = dnf(combo_id(g["slug"], c["slug"], args), c["slug"], c.get("name", c["slug"]),
                      "r2prime-generation+chi-separation", "composed", args.track,
                      {"r2prime_generation": g["slug"], "chi_separation": c["slug"]},
                      reason=f"upstream r2prime-generation {g['slug']} DNF: {failed_gen[g['slug']]}")
            row["domain"] = "chisep"
            runs.extend(stamp([row]))

    # Stage 2 — every (generator, χ-sep method) pair with a live generator, run SERIALLY. A focus
    # job's pairs are N generators × the SAME method, so fanning them over the pool runs N copies
    # of that method concurrently — which doubles a memory-heavy DL method's peak and OOM-killed
    # susep-net's combos on the 16 GB hosted runner (two whole-volume torch containers at once,
    # exit 137). Parallelism across methods comes from the CI job matrix, not from within one job.
    tasks = [(g["slug"], c) for g, c in pairs if g["slug"] in r2p_cache]
    for t in tasks:
        r = do_chisep_composed(t, args, gt_sources, gt, mask, r2p_cache)
        runs.extend(stamp([r]))
    if not args.runs_out:
        flush_index(runs)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", type=Path, default=None,
                    help="dataset dir with inputs/ + groundtruth/. Default: the --phantom's registry "
                         "path when --phantom is given, else data/sim/dev")
    ap.add_argument("--phantom", default=None,
                    help="which phantom (scripts/datasets.json key) this run scores on. The track's "
                         "default phantom keeps legacy run ids; a non-default phantom namespaces its "
                         "run ids with -<phantom-id> and its rows carry a `phantom` field. Omitted = "
                         "the track's default phantom (legacy behaviour, no field stamped).")
    ap.add_argument("--mode", choices=["isolated", "composed", "both"], default="both")
    ap.add_argument("--runner", choices=["local", "docker", "apptainer"], default="local",
                    help="local runs run.sh directly; docker/apptainer run each submission's image")
    ap.add_argument("--only", default=None, help="restrict isolated evaluation to this slug")
    ap.add_argument("--focus", default=None,
                    help="incremental: isolated for this slug, and every composed combo that includes "
                         "it (its own stage is pinned to it; complementary stages stay full)")
    ap.add_argument("--include", default=None, help="comma-separated slugs to restrict the run to")
    ap.add_argument("--exclude", default=None,
                    help="comma-separated slugs to DROP from the run (isolated + composed). Used by "
                         "score.yml's full re-run so the hosted shards skip methods pinned to the "
                         "self-hosted runner; those run as separate --focus jobs on that runner.")
    ap.add_argument("--campaign", type=Path, default=None,
                    help="restrict the composed matrix to a harmonization campaign "
                         "(scripts/repro_campaign.yml): its methods, its parity versions and their "
                         "chains. --include/--exclude then narrow that set.")
    ap.add_argument("--campaign-part", choices=["all", "cpu", "gpu"], default="all",
                    help="with --campaign: cpu leaves out its gpu methods, gpu runs only those "
                         "(with the upstream stages they invert)")
    ap.add_argument("--shard", default=None, metavar="i/n",
                    help="run only shard i of n disjoint shards (0-indexed), for parallel scoring "
                         "across jobs. Composed work is split by (field-map, bfr) COLUMN so each "
                         "column's bfr localfield is computed in exactly one shard; isolated runs "
                         "and spans are split round-robin. Union of all n shards == a full run.")
    ap.add_argument("--fieldmaps", default=None, metavar="SRC[,SRC...]",
                    help="restrict the composed matrix to these total-field sources: 'gt' (the "
                         "ground-truth total field) and/or field-mapping slugs. Lets score.yml split "
                         "a slow method's composed matrix into one job per field map (highmem-long "
                         "tier). End-to-end spans run only when gt is listed. Default: every source.")
    ap.add_argument("--cells", default=None, metavar="k/n",
                    help="run only the k-th (0-indexed) of n contiguous ranges of this job's composed "
                         "cells (after --fieldmaps/--shard), so score.yml can split a focus job that "
                         "would outrun its runner's cap (score_plan.py picks n from recorded runtimes). "
                         "Each part computes only the field maps and local fields its cells need; "
                         "end-to-end spans run in part 0. Union of the n parts == the whole job.")
    ap.add_argument("--skip-ids", type=Path, default=None,
                    help="file of run ids (one per line) already computed: the composed matrix leaves "
                         "those cells out, as --resume does for ids in results/index.json (a column "
                         "whose cells are all listed is not computed). For a campaign run in tranches "
                         "(scripts/repro_slurm/README.md).")
    ap.add_argument("--resume", action="store_true",
                    help="skip composed cells and isolated runs results/index.json already holds as OK "
                         "rows scored at an up-to-date commit (nothing they depend on changed since; see "
                         "fresh_cell_ids), so a re-planned job does not redo what an aborted run already "
                         "published")
    ap.add_argument("--variants", default=None, metavar="V[,V...]",
                    help="run only these isolated variants (default / tuned), so score.yml can give "
                         "each of a slow method's isolated runs its own job (score_plan.py)")
    ap.add_argument("--track", default="sim")
    ap.add_argument("--runs-out", type=Path, default=None,
                    help="write ONLY the runs produced by this invocation to this JSON file, instead "
                         "of merging into results/index.json. For sharded scoring: each shard writes "
                         "its own runs; a merge step combines them into index.json.")
    ap.add_argument("--work", type=Path, default=ROOT / ".work")
    ap.add_argument("--emit-volumes", action="store_true",
                    help="write recon/truth/error NIfTIs per run under results/<id>/ for the web viewer")
    ap.add_argument("--smoke", action="store_true",
                    help="smoke mode (isolated only): crop inputs to a central box, RUN the method, and "
                         "verify it emits a valid (present/finite/non-empty) output — but do NOT score. "
                         "A fast PR gate that catches broken run.sh / crashes / bad output without the "
                         "full-resolution reconstruction or the (score.yml-duplicated) scoring.")
    ap.add_argument("--smoke-box", type=int, default=96,
                    help="central crop size per spatial axis for --smoke (default 96)")
    ap.add_argument("--emit-intermediates", action="store_true",
                    help="stage each composed COLUMN's intermediate map (the field-mapping stage's "
                         "totalfield, the background-removal stage's localfield) under "
                         "results/_intermediates/<phantom>/ for publishing to the viewer. Requires "
                         "--phantom (the files are namespaced by acquisition).")
    ap.add_argument("--columns-only", action="store_true",
                    help="run only the field-mapping and background-removal stages, then stop — no "
                         "dipole inversion, no spans, no result rows. Paired with "
                         "--emit-intermediates this regenerates just the viewer's intermediate maps.")
    ap.add_argument("--inputs", choices=INPUT_LEVELS, default="gt",
                    help="χ-separation input level (chisep-track phantoms: the isolated chi-separation "
                         "runs and the GRE-only grid). gt (default): the dataset's own inputs, the "
                         "phantom's true local field, χ and mask. l3: qsm-forward's controlled-degradation "
                         "level L3 from the dataset's inputs-l3/ (local field, χ, per-echo χ, R2′ and the "
                         "eroded mask with the error traits of real QSM pipelines); in the GRE-only grid "
                         "each R2′ generator's output (from the raw magnitude and the L3 mask) replaces "
                         "the L3 R2′. Run ids gain -l3 and rows carry inputs: \"l3\"; scoring uses the "
                         "same ground truth and brain mask as gt.")
    ap.add_argument("--fail-on-dnf", action="store_true",
                    help="exit non-zero if any run in scope DNF'd (a submission that couldn't run or "
                         "produce a scorable artifact). Used by evaluate.yml so a broken run.sh / crash "
                         "surfaces as a red check instead of a silently-swallowed DNF.")
    args = ap.parse_args()

    # --shard i/n : this job runs shard i of n. shard_owns(index, ...) is a deterministic round-robin
    # over a stable ordering, so the n shards partition the work with no overlap and no gaps.
    shard_i, shard_n = parse_shard(args.shard)

    # --phantom: validate against the registry and derive its run-id namespace ("" for the track's
    # default phantom, "-<phantom-id>" otherwise) + the dataset path when --dataset wasn't given.
    if args.phantom:
        reg = load_datasets()
        if args.phantom not in reg:
            raise SystemExit(f"unknown phantom '{args.phantom}' — add it to scripts/datasets.json")
        args.phantom_sfx = phantom_suffix(args.phantom)
        args.phantom_track = reg[args.phantom].get("track")
        if args.dataset is None:
            args.dataset = ROOT / reg[args.phantom]["path"]
    else:
        args.phantom_sfx = ""
        args.phantom_track = None
    if args.dataset is None:
        args.dataset = ROOT / "data/sim/dev"
    if args.emit_intermediates and not args.phantom:
        raise SystemExit("--emit-intermediates needs --phantom: the intermediates are shared across "
                         "pipelines and namespaced by acquisition")
    if args.columns_only and args.mode != "composed":
        # The columns exist only in the composed matrix; an isolated run would be computed and then
        # thrown away, since --columns-only writes no result rows.
        print("[columns-only] the field-mapping/background-removal columns are composed — forcing "
              "--mode composed")
        args.mode = "composed"

    inputs, gt = args.dataset / "inputs", args.dataset / "groundtruth"
    # The SCORING mask: the dataset's brain mask at every input level. A degraded level (--inputs l3)
    # hands methods its own eroded mask through gt_sources below, but its runs are still scored over
    # the full brain, as every other run, so an L3 score and a ground-truth-input score cover the same
    # voxels and differ only by the inputs (the rim the eroded mask drops counts as error for every
    # method alike, as a real pipeline's erosion would).
    mask = inputs / "mask.nii.gz"
    args.inputs_sfx = inputs_suffix(args.inputs)
    if args.inputs != "gt":
        if args.phantom_track != "chisep":
            raise SystemExit(f"--inputs {args.inputs} is defined for χ-separation phantoms only "
                             "(--phantom <chisep-track key>)")
    # No `params` local here: every consumer reaches acquisition parameters through gt_sources,
    # which already maps the `params` artifact to inputs/params.json.
    # GT-backed source map: inputs for raw artifacts, groundtruth for stage boundaries (shared helper),
    # with the input level's derived maps swapped in (level_sources; identical to gt_sources at gt).
    gt_sources = level_sources(args.dataset, args.inputs)
    # The PR smoke gate (--smoke --only SLUG) still proves a parity_only original runs: discovery
    # leaves those out of scoring, so the gate names its one method explicitly.
    algos = discover_algorithms(args.track, args.phantom,
                                include={args.only} if args.smoke and args.only else None)
    if args.campaign:
        import repro_campaign
        algos = repro_campaign.derive(algos, repro_campaign.load(args.campaign), args.campaign_part,
                                      args.phantom)
    if args.include:
        keep = set(args.include.split(","))
        algos = [a for a in algos if a["slug"] in keep]
    if args.exclude:
        drop = set(args.exclude.split(","))
        algos = [a for a in algos if a["slug"] not in drop]
    if args.inputs != "gt":
        # Only χ-separation reads the derived inputs. R2′ generators stay: they read the signal (the
        # same at every level, so they are not re-scored isolated here, see run_isolated) and feed
        # this level's GRE-only grid.
        algos = [a for a in algos if a["stage"] in ("chi-separation", "r2prime-generation")]
    # The in-vivo (2016 challenge) dataset ships only localfield + chimap ground truth, so ONLY the
    # dipole stage is scorable (ppm localfield -> ppm chimap). Restrict to dipole methods and force
    # isolated mode — there is no field-mapping/BFR GT to feed a composed matrix, so composed would
    # only emit empty/unscorable rows.
    if args.track == "invivo":
        algos = [a for a in algos if a["stage"] == "dipole"]
        if args.mode != "isolated":
            print("[invivo] only the dipole stage is scored — forcing --mode isolated")
            args.mode = "isolated"
    # A no-ground-truth track (see NO_GT_TRACKS) has no stage boundaries to feed isolated runs, so
    # only the composed matrix — real field-mapping -> bfr -> dipole chains plus spans, all from raw
    # inputs — is meaningful. Runs are collected (validated + archived), not scored.
    if args.track in NO_GT_TRACKS and args.mode != "composed":
        print(f"[{args.track}] no ground truth — forcing --mode composed (runs collected, not scored)")
        args.mode = "composed"
    print(f"discovered {len(algos)} submissions:",
          ", ".join(f"{a['slug']}[{a['stage']}]" for a in algos))
    # A shard/focus job (--runs-out) persists every row as it lands, so a job killed at its cap or
    # cancelled by a newer commit still hands merge what it finished (RunsFile).
    runs: list[dict] = RunsFile(args.runs_out) if args.runs_out else []
    if args.runs_out:
        signal.signal(signal.SIGINT, _on_sigint)
    args.work.mkdir(parents=True, exist_ok=True)

    # Image resolution (pull, network allowed) is owned by the `qsm-ci` CLI now — each run_algo call
    # in docker mode shells out to `qsm-ci run …`, which pulls the submission's prebuilt image. A
    # submission whose image can't be pulled DNFs at run time (per-run, doesn't sink the batch).
    iso_target = args.focus or args.only  # isolated runs only this slug when set

    # -------- isolated (independent runs -> parallel) --------
    if args.mode in ("isolated", "both"):
        run_isolated(args, algos, gt_sources, gt, mask, iso_target, runs)

    # -------- composed --------
    # A chisep-track phantom's composed matrix is the GRE-only grid (r2prime-generation ×
    # chi-separation); everything else runs the QSM matrix ((field-mapping) x bfr x dipole, chaining
    # real outputs — dependency order fieldmap -> bfr -> dipole, each stage a barrier, every combo
    # within a stage independent so each stage fans out over the pool).
    if args.mode in ("composed", "both"):
        if args.phantom_track == "chisep":
            run_chisep_composed(args, algos, gt_sources, gt, mask, runs)
        else:
            run_composed(args, algos, gt_sources, gt, mask, shard_i, shard_n, runs)

    # --columns-only produces intermediate MAPS, not scored runs; there is nothing to merge, and
    # writing an empty runs list would churn index.json (or hand the caller an empty shard file).
    if args.columns_only:
        print("\ncolumns-only: no result rows to write "
              f"(intermediates under results/{INTERMEDIATE_DIR}/{args.phantom or '<phantom>'}/)")
        return

    if args.runs_out:
        marker = runs.mark_done()   # rows were flushed as they landed; the marker says "complete"
        print(f"\nwrote {len(runs)} runs to {args.runs_out} (shard output; not merged into index.json); "
              + (f"completion marker {marker.name}" if marker else
                 "torn down (cancelled / capped): no completion marker, the task is re-planned"))
    else:
        total = flush_index(runs)
        print(f"\nmerged {len(runs)} runs into results/index.json ({total} total)")

    if args.fail_on_dnf:
        dnfs = [r for r in runs if r.get("status") == "DNF"]
        if dnfs:
            print(f"\n::error::{len(dnfs)} run(s) DNF'd: "
                  f"{', '.join(sorted({r['slug'] for r in dnfs}))}")
            sys.exit(1)


if __name__ == "__main__":
    main()
