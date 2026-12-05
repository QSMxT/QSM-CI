"""`_valid_mask`: the mask a composed pipeline threads from one stage into the next.

A zero voxel counts as dropped when its cluster of zeros touches the outside of the base mask (an
eroded rim, or the rim around a hole in a threshold mask) or is bigger than a few voxels (a region a
stage left without a value). A single voxel that is exactly 0 inside the brain is a value: a
single-echo field map is exactly 0 ppm wherever the stored phase is exactly 0, and holing the mask
there made the background removal erode around each such voxel.
"""
from __future__ import annotations

import nibabel as nib
import numpy as np


def _save(path, arr, dtype=np.float32):
    nib.save(nib.Nifti1Image(arr.astype(dtype), np.eye(4)), str(path))
    return path


def _ball(n=32, r=13):
    x, y, z = np.ogrid[:n, :n, :n]
    c = (n - 1) / 2
    return (x - c) ** 2 + (y - c) ** 2 + (z - c) ** 2 <= r ** 2


def _run(pipeline, tmp_path, field, base, stage_mask=None):
    f = _save(tmp_path / "field.nii.gz", field)
    b = _save(tmp_path / "mask.nii.gz", base, np.uint8)
    s = None if stage_mask is None else _save(tmp_path / "stage.nii.gz", stage_mask, np.uint8)
    out = pipeline._valid_mask(f, b, tmp_path / "valid.nii.gz", s)
    return nib.load(str(out)).get_fdata() > 0.5


def test_isolated_interior_zero_is_kept(pipeline, tmp_path):
    base = _ball()
    field = np.where(base, 0.05, 0.0)
    field[16, 16, 16] = 0.0          # one voxel exactly 0 in the middle of the brain
    field[10, 16, 14:16] = 0.0       # and a pair of them
    assert np.array_equal(_run(pipeline, tmp_path, field, base), base)


def test_eroded_rim_is_dropped(pipeline, tmp_path):
    base = _ball()
    inner = _ball(r=10)
    field = np.where(inner, 0.05, 0.0)   # an eroding stage zeroed a 3-voxel rim
    assert np.array_equal(_run(pipeline, tmp_path, field, base), inner)


def test_hole_in_mask_stays_a_hole_and_its_erosion_is_dropped(pipeline, tmp_path):
    base = _ball()
    hole = np.zeros_like(base)
    hole[15:18, 15:18, 15:18] = True     # a threshold mask's interior hole
    base &= ~hole
    around = np.zeros_like(base)
    around[13:20, 13:20, 13:20] = True   # the stage eroded 2 voxels around it
    field = np.where(base & ~around, 0.05, 0.0)
    valid = _run(pipeline, tmp_path, field, base)
    assert not valid[hole].any()
    assert not valid[around].any()
    assert np.array_equal(valid, base & ~around)


def test_large_interior_zero_region_is_dropped(pipeline, tmp_path):
    base = _ball()
    patch = np.zeros_like(base)
    patch[14:18, 14:18, 14:18] = True    # 64 voxels a stage left without a field, touching no edge
    field = np.where(base & ~patch, 0.05, 0.0)
    assert np.array_equal(_run(pipeline, tmp_path, field, base), base & ~patch)


def test_stage_mask_narrows_even_small_clusters(pipeline, tmp_path):
    base = _ball()
    field = np.where(base, 0.05, 0.0)
    field[16, 16, 16] = 0.0
    stage = base.copy()
    stage[16, 16, 16] = False            # the field map says it has no value there (MCPC-3D-S)
    valid = _run(pipeline, tmp_path, field, base, stage)
    assert np.array_equal(valid, stage)


def test_nan_counts_as_no_value(pipeline, tmp_path):
    base = _ball()
    inner = _ball(r=10)
    field = np.where(inner, 0.05, np.nan)
    field[~base] = 0.0
    assert np.array_equal(_run(pipeline, tmp_path, field, base), inner)
