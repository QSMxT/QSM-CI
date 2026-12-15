"""qsm_ci/params.py — the two helpers that decide the TE and B0 a method is handed (#235, #236).

`_ensure_te` supplies the nominal TE that keeps BFR/dipole containers from indexing an empty array,
and must never invent one for a phase-consuming stage. `_sidecar_to_params` maps a BIDS MEGRE
sidecar onto params.json, and decides the precedence between an explicit flag, the sidecar and the
NIfTI header. Both were untested: a wrong answer here is a method run at the wrong echo time,
which scores as a bad method rather than as a failure.
"""
from __future__ import annotations

import argparse
import json

import nibabel as nib
import numpy as np
import pytest

from qsm_ci.params import _ensure_te, _sidecar_to_params
from qsm_ci.stages import STAGES


PHASE_STAGES = [s for s, v in STAGES.items() if "phase" in v["consumes"]]
PPM_STAGES = [s for s, v in STAGES.items() if "phase" not in v["consumes"]]


# --- _ensure_te --------------------------------------------------------------------------------

@pytest.mark.parametrize("stage", PPM_STAGES)
def test_a_ppm_stage_gets_a_nominal_te_when_none_was_given(stage):
    """BFR/dipole work in ppm — the TE.B0 scaling cancels — but the recon code still indexes TE(1).
    TE=[] reaches MATLAB as "Index exceeds array bounds"; [1.0] is the harmless placeholder."""
    assert _ensure_te([], stage) == [1.0]


@pytest.mark.parametrize("stage", PHASE_STAGES)
def test_a_phase_stage_never_has_an_echo_time_invented_for_it(stage):
    """Field-mapping/end-to-end genuinely need the real TE: a fabricated 1.0 s would silently
    rescale the field map. The empty list is passed through so the caller can raise."""
    assert _ensure_te([], stage) == []


@pytest.mark.parametrize("stage", list(STAGES))
def test_a_supplied_te_is_returned_untouched_for_every_stage(stage):
    te = [0.004, 0.012, 0.02]
    assert _ensure_te(te, stage) == te


def test_the_placeholder_does_not_displace_a_real_single_echo():
    """[1.0] is only ever a stand-in for absence — a genuine 1 s echo would be indistinguishable,
    but a caller-supplied value is returned by identity, not reconstructed."""
    te = [1.0]
    assert _ensure_te(te, "dipole") is te


# --- _sidecar_to_params ------------------------------------------------------------------------

def _args(**over):
    """The acquisition-flag subset of the `qsm-ci run` namespace, all unset by default."""
    ns = argparse.Namespace(te=None, field_strength=None, b0_dir=None, voxel_size=None,
                            phase=None, magnitude=None, mask=None, localfield=None,
                            totalfield=None, chimap=None, r2prime=None, params=None)
    for k, v in over.items():
        setattr(ns, k, v)
    return ns


def _nifti(path, voxel=(1.0, 1.0, 1.0)):
    affine = np.diag([*voxel, 1.0])
    nib.save(nib.Nifti1Image(np.zeros((4, 4, 4), dtype=np.float32), affine), str(path))
    return path


def _sidecar(tmp_path, obj, name="sub-01_part-phase_MEGRE.json"):
    p = tmp_path / name
    p.write_text(json.dumps(obj))
    return p


def test_a_sidecar_supplies_te_and_field_strength(tmp_path):
    img = _nifti(tmp_path / "sub-01_part-phase_MEGRE.nii.gz", voxel=(0.8, 0.8, 0.8))
    sc = _sidecar(tmp_path, {"EchoTime": 0.0075, "MagneticFieldStrength": 7})
    out = _sidecar_to_params(sc, json.loads(sc.read_text()), _args(phase=[str(img)]),
                             "field-mapping")
    assert out["TE"] == [0.0075]
    assert out["B0"] == 7.0
    assert out["B0_dir"] == [0.0, 0.0, 1.0]
    # the header stores the zooms as float32, so the round-trip is not exact
    assert out["voxel_size"] == pytest.approx([0.8, 0.8, 0.8])
    assert set(out) == {"TE", "B0", "B0_dir", "voxel_size"}


def test_all_echoes_of_the_acquisition_are_collected_in_echo_order(tmp_path):
    """A single sidecar names one echo; the stage needs the whole train, and BIDS spreads it over
    one JSON per echo. Sorted by the echo- entity, not by filename (echo-10 < echo-2 as text)."""
    for n, te in [(1, 0.004), (2, 0.012), (10, 0.06)]:
        _sidecar(tmp_path, {"EchoTime": te, "MagneticFieldStrength": 3},
                 f"sub-01_echo-{n}_part-phase_MEGRE.json")
    img = _nifti(tmp_path / "sub-01_echo-1_part-phase_MEGRE.nii.gz")
    sc = tmp_path / "sub-01_echo-1_part-phase_MEGRE.json"
    out = _sidecar_to_params(sc, json.loads(sc.read_text()), _args(phase=[str(img)]),
                             "field-mapping")
    assert out["TE"] == [0.004, 0.012, 0.06]


@pytest.mark.parametrize("flag,value,key,expected", [
    ("te", [0.03], "TE", [0.03]),
    ("field_strength", 3.0, "B0", 3.0),
    ("b0_dir", [0.0, 1.0, 0.0], "B0_dir", [0.0, 1.0, 0.0]),
])
def test_an_explicit_flag_beats_the_sidecar(tmp_path, flag, value, key, expected):
    """The sidecar is a convenience, not an authority: the user's own flag is the last word."""
    img = _nifti(tmp_path / "sub-01_part-phase_MEGRE.nii.gz")
    sc = _sidecar(tmp_path, {"EchoTime": 0.0075, "MagneticFieldStrength": 7, "B0_dir": [1, 0, 0]})
    out = _sidecar_to_params(sc, json.loads(sc.read_text()),
                             _args(phase=[str(img)], **{flag: value}), "field-mapping")
    assert out[key] == expected


def test_the_nifti_header_outranks_the_sidecars_voxel_size(tmp_path):
    """The header describes the grid the method will actually reconstruct on; VoxelSize in the
    sidecar is only a fallback for a header that cannot be read."""
    img = _nifti(tmp_path / "sub-01_part-phase_MEGRE.nii.gz", voxel=(0.64, 0.64, 0.64))
    sc = _sidecar(tmp_path, {"EchoTime": 0.01, "MagneticFieldStrength": 3,
                             "VoxelSize": [1.0, 1.0, 1.0]})
    out = _sidecar_to_params(sc, json.loads(sc.read_text()), _args(phase=[str(img)]),
                             "field-mapping")
    assert out["voxel_size"] == pytest.approx([0.64, 0.64, 0.64])


def test_a_missing_field_strength_defaults_to_three_tesla(tmp_path):
    img = _nifti(tmp_path / "sub-01_part-phase_MEGRE.nii.gz")
    sc = _sidecar(tmp_path, {"EchoTime": 0.01})
    out = _sidecar_to_params(sc, json.loads(sc.read_text()), _args(phase=[str(img)]),
                             "field-mapping")
    assert out["B0"] == 3.0


def test_a_sidecar_without_an_echo_time_is_refused_for_a_phase_stage(tmp_path):
    """Writing TE: [] would hand the container an empty array it indexes anyway; say what's missing."""
    img = _nifti(tmp_path / "sub-01_part-phase_MEGRE.nii.gz")
    sc = _sidecar(tmp_path, {"MagneticFieldStrength": 3})
    with pytest.raises(SystemExit, match="carries no EchoTime"):
        _sidecar_to_params(sc, json.loads(sc.read_text()), _args(phase=[str(img)]), "field-mapping")


def test_a_sidecar_without_an_echo_time_is_fine_for_a_ppm_stage(tmp_path):
    """Same sidecar, dipole stage: the nominal TE applies and nothing is refused."""
    img = _nifti(tmp_path / "localfield.nii.gz")
    sc = _sidecar(tmp_path, {"MagneticFieldStrength": 3}, name="localfield.json")
    out = _sidecar_to_params(sc, json.loads(sc.read_text()), _args(localfield=str(img)), "dipole")
    assert out["TE"] == [1.0]


def test_every_value_is_coerced_to_float(tmp_path):
    """params.json is read by shell and MATLAB alike; an int 7 where 7.0 is meant has bitten us."""
    img = _nifti(tmp_path / "sub-01_part-phase_MEGRE.nii.gz")
    sc = _sidecar(tmp_path, {"EchoTime": 0.01, "MagneticFieldStrength": 7, "B0_dir": [0, 0, 1]})
    out = _sidecar_to_params(sc, json.loads(sc.read_text()), _args(phase=[str(img)]),
                             "field-mapping")
    assert all(isinstance(v, float) for v in out["TE"] + out["B0_dir"] + out["voxel_size"])
    assert isinstance(out["B0"], float)
