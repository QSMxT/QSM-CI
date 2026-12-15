"""eval/qsm_eval.py — the degenerate-input behaviour of the four challenge metrics (#235, #236).

These cases never arise from a healthy run, which is exactly why they were never pinned: a method
that returns an all-zero volume, or a mask that intersects nothing, currently produces numbers
chosen by four separate early-return branches. This file records those answers as decisions, so
that changing one is a deliberate act with a failing test rather than a silent re-ranking.

The decisions, in one line each:

* **Empty mask.** A metric with a defined worst value returns it (`correlation`, `xsim` -> 0.0);
  one that is a normalised error with no scale to normalise by returns NaN (`nrmse`, `hfen`).
  NaN is the honest answer, and the scorer records it as a DNF rather than as a good score.
* **Degenerate reconstruction** (constant or all-zero). `nrmse` = 100, which is the challenge
  metric's do-nothing baseline; `xsim` and `correlation` collapse to ~0. All four agree that this
  is worthless, which is the property that matters.
* **Non-finite voxels.** The raw metric functions propagate them; `score_arrays` does not — it
  applies the full-mask policy from PR #190 (non-finite inside the mask scores as 0) and reports
  the affected fraction as `coverage`. Callers must go through `score_arrays`.
"""
from __future__ import annotations

import hashlib
import math
from pathlib import Path

import numpy as np
import pytest

from qsm_ci import qsm_eval


ROOT = Path(__file__).resolve().parents[1]
SHAPE = (12, 12, 12)


@pytest.fixture
def truth():
    return np.random.default_rng(0).normal(size=SHAPE).astype(np.float32)


@pytest.fixture
def full_mask():
    return np.ones(SHAPE, np.uint8)


# --- a mask that selects nothing ---------------------------------------------------------------

@pytest.mark.parametrize("metric,expected", [("correlation", 0.0), ("xsim", 0.0)])
def test_an_empty_mask_scores_worst_for_the_similarity_metrics(truth, metric, expected):
    """0.0 is `correlation`/`xsim`'s genuine worst value, so returning it cannot flatter a run."""
    empty = np.zeros(SHAPE, np.uint8)
    assert getattr(qsm_eval, metric)(truth.copy(), truth, empty) == expected


def test_an_empty_mask_is_nan_for_the_error_metrics(truth):
    """NRMSE and HFEN are errors normalised by the truth's own norm; with no voxels there is no
    norm, and 0.0 would read as a perfect reconstruction. NaN says "not measured"."""
    empty = np.zeros(SHAPE, np.uint8)
    assert all(math.isnan(v) for v in qsm_eval.nrmse_challenge(truth.copy(), truth, empty))
    assert math.isnan(qsm_eval.hfen(truth.copy(), truth, empty))


# --- a reconstruction that carries no information ----------------------------------------------

@pytest.mark.parametrize("fill", [0.0, 0.5, -3.0])
def test_a_constant_reconstruction_scores_as_worthless(truth, full_mask, fill):
    """The four metrics disagree on the exact number but agree on the verdict, which is the
    property that matters: nothing here can outrank a method that reconstructed something."""
    flat = np.full(SHAPE, fill, np.float32)
    assert qsm_eval.correlation(flat, truth, full_mask) == 0.0        # zero variance -> den == 0
    assert qsm_eval.xsim(flat, truth, full_mask) == pytest.approx(0.0, abs=1e-6)
    nrmse, nrmse_dt = qsm_eval.nrmse_challenge(flat, truth, full_mask)
    assert nrmse == pytest.approx(100.0)   # the challenge metric's do-nothing baseline
    assert nrmse_dt == pytest.approx(100.0)


def test_identical_volumes_score_perfectly(truth, full_mask):
    """The other end of the same scale, so the bounds above are anchored at both ends."""
    assert qsm_eval.correlation(truth.copy(), truth, full_mask) == pytest.approx(1.0)
    assert qsm_eval.xsim(truth.copy(), truth, full_mask) == pytest.approx(1.0)
    assert qsm_eval.nrmse_challenge(truth.copy(), truth, full_mask) == pytest.approx((0.0, 0.0))
    assert qsm_eval.hfen(truth.copy(), truth, full_mask) == pytest.approx(0.0)


# --- a ground truth that carries no information ------------------------------------------------

def test_an_exactly_zero_truth_is_not_measurable(full_mask):
    """The `norm_truth < 1e-30` guard: dividing by it would be an infinity, not a score."""
    zero = np.zeros(SHAPE, np.float32)
    assert all(math.isnan(v) for v in qsm_eval.nrmse_challenge(zero.copy(), zero, full_mask))
    assert math.isnan(qsm_eval.hfen(zero.copy(), zero, full_mask))


def test_a_constant_nonzero_truth_slips_past_that_guard(truth, full_mask):
    """Recorded as a known limit, not as desired behaviour: demeaning a constant volume leaves
    float rounding (~1e-16, not 0), so the absolute 1e-30 threshold does not fire and NRMSE comes
    back enormous-but-finite instead of NaN. Harmless in practice — a constant ground truth is a
    broken phantom, and a huge NRMSE still ranks last — but it means the guard only ever catches
    an exactly-zero truth. Tightening it to a relative threshold would not move any real score."""
    flat = np.full(SHAPE, 0.3, np.float32)
    nrmse, _ = qsm_eval.nrmse_challenge(truth, flat, full_mask)
    assert math.isfinite(nrmse) and nrmse > 1e6


# --- non-finite voxels: raw metrics vs the scorer entry point -----------------------------------

def test_the_raw_metrics_propagate_a_single_nan_voxel(truth, full_mask):
    """Pinned so the asymmetry is visible: `correlation`/`nrmse` go NaN while `xsim` collapses to
    0.0 (its `den > 0` validity test rejects the NaN windows). This is why nothing should call the
    raw functions on unsanitised data."""
    dirty = truth.copy()
    dirty[0, 0, 0] = np.nan
    assert math.isnan(qsm_eval.correlation(dirty, truth, full_mask))
    assert all(math.isnan(v) for v in qsm_eval.nrmse_challenge(dirty, truth, full_mask))
    assert qsm_eval.xsim(dirty, truth, full_mask) == 0.0


def test_score_arrays_sanitises_what_the_raw_metrics_would_not(truth, full_mask):
    """The full-mask policy from PR #190: a non-finite voxel inside the mask scores as 0 rather
    than poisoning the whole volume, and `coverage` reports how much of the mask was affected."""
    dirty = truth.copy()
    dirty[0, 0, 0] = np.nan
    metrics, _ = qsm_eval.score_arrays(dirty, truth, full_mask, kind="chi")
    assert all(math.isfinite(metrics[k]) for k in ("nrmse", "hfen", "correlation", "xsim"))
    assert metrics["correlation"] > 0.99          # one zeroed voxel, not a ruined volume
    assert metrics["coverage"] == pytest.approx(1 - 1 / np.prod(SHAPE))


# --- the two copies of the scorer ---------------------------------------------------------------

def test_the_packaged_scorer_is_the_same_file_as_the_eval_one():
    """`qsm_ci/qsm_eval.py` is a git symlink to `eval/qsm_eval.py`, so the CLI and the CI scorer
    cannot drift. A checkout with `core.symlinks=false` (Windows without developer mode) turns it
    into a one-line text file holding the link target, at which point `qsm-ci` silently scores with
    a different implementation — or, here, fails to import. Nothing checked that until now."""
    packaged, canonical = ROOT / "qsm_ci" / "qsm_eval.py", ROOT / "eval" / "qsm_eval.py"
    assert canonical.is_file(), f"{canonical} is missing"
    digest = hashlib.sha256(canonical.read_bytes()).hexdigest()
    assert hashlib.sha256(packaged.read_bytes()).hexdigest() == digest, (
        f"{packaged} has drifted from {canonical} — it should be a symlink to it. "
        "A checkout with core.symlinks=false replaces it with a text stub; re-clone with "
        "symlinks enabled, or restore it with `ln -sf ../eval/qsm_eval.py qsm_ci/qsm_eval.py`.")
