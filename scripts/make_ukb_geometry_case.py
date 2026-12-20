"""A synthetic UK Biobank-geometry QSM case (QSMxT/QSM-CI#467, astewartau/QSM.rs#491): the `ukb-geometry` dataset.

Real anatomy from Shi et al. 2022 (subject 1, orientation 1, COSMOS χ truth; NeuroImage 261:119522,
doi:10.1016/j.neuroimage.2022.119522; data OSF y6rc3 / yfms7, published with the authors' permission),
made into a whole-head phantom by qsm-forward (`load_shi_subject` → `build_invivo_phantom`: cleaned χ in
the brain, a head model with air, bone and soft tissue from the magnitude, a neck extension), and
acquired as UK Biobank's swMRI is:

- 3 T, two echoes at TE 9.42 / 19.7 ms;
- 0.7986 × 0.7986 × 3 mm voxels (UK Biobank's, 230 mm / 288 in-plane), matrix 256 × 288 × 48;
- a slab tilted by `--tilt` degrees (default 22) about the left-right axis: the head stays aligned with
  the voxel grid (UK Biobank's slab follows the anatomy) and B0 is tilted in image coordinates, with
  the NIfTI affine rotated to match;
- the whole-head background field kept (the field is simulated from the whole head, then the slab
  is cropped), a second-order shim removed and a receive-phase offset added, as `simulate_acquisition`
  does;
- the brain mask is the anatomical one (partial volume ≥ 0.5 on the acquisition grid): a T1-style
  mask, as UK Biobank's pipeline is given.

The phantom is put on a grid exactly 1.5 × 1.5 × 5 times finer than the acquisition (0.532 × 0.532 ×
0.6 mm), simulated there and reduced by k-space cropping (no inverse crime). qsm-forward's
`upsample_phantom` takes one factor, so `resample_phantom` here is the same procedure with a factor
and an origin per axis.

Writes the prepacked layout fetch_dataset.sh unzips (CONTRACT.md): inputs/ (phase.nii.gz and
magnitude.nii.gz as x, y, z, echo; mask.nii.gz; params.json, `voxel_size` exactly the header's, so
an original given params.json and a port reading the header see the same value) and groundtruth/
(χ, total and local field, shimmed total field, segmentation, case.json with the provenance).

    uv run --with "qsm-forward @ git+https://github.com/astewartau/qsm-forward@0378427" --with h5py \
        python scripts/make_ukb_geometry_case.py --shi-raw <OSF y6rc3>/subject1/1.mat \
        --shi-processed <OSF yfms7>/train_data/Subject1 --out ukb-geometry
    (cd ukb-geometry && zip -r ../ukb-geometry.zip inputs groundtruth)

About 15 minutes and 16 GB of memory.
"""
import argparse, json, os, shutil, tempfile
import nibabel as nib
import numpy as np
from scipy import ndimage as ndi
from qsm_forward import phantoms
from qsm_forward.challenge import load_shi_subject
from qsm_forward.phantoms import (CHI_AIR_PPM, CHI_BONE_PPM, CHI_SOFT_TISSUE_PPM, LABEL_AIR, LABEL_BONE,
                                  LABEL_BRAIN, LABEL_SOFT_TISSUE, R1_BONE, R1_BRAIN, R1_BY_LABEL,
                                  R1_SOFT_TISSUE, Phantom)

# UK Biobank's swMRI voxel: 230 mm / 288 in-plane, as its DICOM PixelSpacing states it ('0.79861110448837',
# the float32 written out in full) and its NIfTI header stores it; 3 mm slices.
ACQ_VOX = np.array([float(np.float32(230 / 288)), float(np.float32(230 / 288)), 3.0])
ACQ_SHAPE = np.array([256, 288, 48])
FINER = np.array([1.5, 1.5, 5.0])          # phantom grid = acquisition / FINER
TES = [0.00942, 0.0197]
B0 = 3.0


def _zoom(a, step, start, shape, order):
    """Output index o samples ``a`` at source index start + o * step (per axis), nearest beyond."""
    return ndi.affine_transform(np.asarray(a, np.float32), np.asarray(step, float), offset=np.asarray(start, float),
                                output_shape=tuple(int(n) for n in shape), order=order, mode="nearest",
                                prefilter=order > 1).astype(np.float32)


def resample_phantom(ph, vox, start, shape, chi_order=3, label_sigma_vox=0.6):
    """qsm-forward's ``upsample_phantom`` with a voxel size and an origin per axis: the phantom on the
    grid of voxel size ``vox`` whose voxel 0 sits at source index ``start``."""
    step = np.asarray(vox, float) / ph.voxel_size
    brain = ph.mask.astype(bool)
    classes = (LABEL_AIR, LABEL_BONE, LABEL_SOFT_TISSUE, LABEL_BRAIN)
    head_lab = np.where(brain, LABEL_BRAIN, ph.seg)
    head_lab = np.where(np.isin(head_lab, classes), head_lab, LABEL_SOFT_TISSUE)
    best, cls = None, np.zeros(shape, np.int16)
    for c in classes:
        p = _zoom(ndi.gaussian_filter((head_lab == c).astype(np.float32), label_sigma_vox), step, start, shape, 1)
        if best is None:
            best, cls[:] = p, c
        else:
            better = p > best
            cls[better] = c
            best = np.maximum(best, p)
    del best
    fbrain = cls == LABEL_BRAIN
    _, idx = ndi.distance_transform_edt(~brain, return_indices=True)
    near = tuple(idx)
    del idx
    chi = _zoom(ph.chi[near], step, start, shape, chi_order)
    seg_b = np.where(brain, ph.seg, 0)[near]
    del near
    chi[cls == LABEL_AIR] = CHI_AIR_PPM
    chi[cls == LABEL_BONE] = CHI_BONE_PPM
    chi[cls == LABEL_SOFT_TISSUE] = CHI_SOFT_TISSUE_PPM
    seg = np.where(fbrain, _zoom(seg_b, step, start, shape, 0).astype(np.int16), cls).astype(np.int16)
    M0 = np.maximum(_zoom(ph.M0, step, start, shape, 1), 0.0)
    R2 = np.maximum(_zoom(ph.R2star, step, start, shape, 1), 0.0)
    m0_brain = float(np.median(ph.M0[brain]))
    bone, air = cls == LABEL_BONE, cls == LABEL_AIR
    M0[bone] = np.minimum(M0[bone], 0.15 * m0_brain)
    R2[bone] = np.clip(R2[bone], 100.0, 500.0)
    M0[air] = 0.0
    R2[air] = 0.0
    R1 = np.zeros(shape, np.float32)
    R1[fbrain] = R1_BRAIN
    for lab, r1 in R1_BY_LABEL.items():
        R1[fbrain & (seg == lab)] = r1
    R1[cls == LABEL_SOFT_TISSUE] = R1_SOFT_TISSUE
    R1[bone] = R1_BONE
    meta = dict(ph.meta)
    meta.pop("saved_to", None)
    meta["resampled"] = {"voxel_size": list(map(float, vox)), "start_source_index": list(map(float, start)),
                         "from_shape": list(ph.chi.shape), "from_voxel_size": ph.voxel_size.tolist()}
    return Phantom(chi=chi, M0=M0, R1=R1, R2star=R2, mask=fbrain, seg=seg, voxel_size=np.asarray(vox, float),
                   affine=np.diag(list(vox) + [1.0]), fov=[[0, int(n)] for n in shape], meta=meta)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--shi-raw", required=True)
    ap.add_argument("--shi-processed", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tilt", type=float, default=22.0, help="slab tilt to B0 (degrees)")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)

    s = load_shi_subject(a.shi_raw, a.shi_processed)
    print("Shi subject:", s["chi"].shape, s["voxel_size"], "mm; noise sigma", round(float(s["noise_sigma"]), 3))
    ph = phantoms.build_invivo_phantom(
        s["chi"], s["magnitude"], s["TEs"], s["voxel_size"], s["mask"], affine=s["affine"], chi_support=s["mask"],
        TR=s["TR"], flip_angle=s["flip_angle"], B0_dir=s["B0_dir"], seg=s["tissue_labels"], neck_mm=40.0,
        cut_extend_mm=20.0, name="ukb-geometry", source=s["source"])
    print("phantom:", ph.chi.shape, ph.voxel_size.tolist(), "mm, source field of view", ph.fov)

    # The phantom grid: FINER times the acquisition's, covering the whole head and the slab. The slab
    # (the acquisition's field of view) is centred on the brain, its corner on a whole acquisition voxel.
    fvox = ACQ_VOX / FINER
    box = (ACQ_SHAPE * FINER).astype(int)                       # slab in phantom-grid voxels
    sv = ph.voxel_size
    centre_mm = np.array(ndi.center_of_mass(ph.mask)) * sv
    slab_lo_mm = centre_mm - ACQ_SHAPE * ACQ_VOX / 2
    head_lo_mm, head_hi_mm = np.zeros(3), (np.array(ph.chi.shape) - 1) * sv
    lo_mm = np.minimum(head_lo_mm, slab_lo_mm)
    lo_acq = np.floor((lo_mm - slab_lo_mm) / ACQ_VOX)           # whole acquisition voxels before the slab
    grid_lo_mm = slab_lo_mm + lo_acq * ACQ_VOX
    hi_mm = np.maximum(head_hi_mm, slab_lo_mm + ACQ_SHAPE * ACQ_VOX)
    n_acq = np.ceil((hi_mm - grid_lo_mm) / ACQ_VOX).astype(int)
    n_acq += (n_acq * FINER) % 1 > 0                            # FINER x n_acq whole (1.5: even counts)
    fshape = (n_acq * FINER).astype(int)
    slab_lo = (-lo_acq * FINER).astype(int)
    print("phantom grid:", fshape.tolist(), "at", fvox.round(4).tolist(), "mm; slab from", slab_lo.tolist())
    fine = resample_phantom(ph, fvox, grid_lo_mm / sv, fshape)
    fine.fov = [[int(l), int(l + b)] for l, b in zip(slab_lo, box)]
    del ph

    t = np.deg2rad(a.tilt)
    R = np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]])
    b0_dir = R.T @ [0.0, 0.0, 1.0]                              # B0 in image coordinates
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        bids = os.path.join(tmp, "bids")
        sim = phantoms.simulate_acquisition(fine, bids, TES, B0=B0, TR=s["TR"], flip_angle=s["flip_angle"],
                                            voxel_size=tuple(ACQ_VOX), B0_dir=tuple(b0_dir),
                                            noise_sigma=float(s["noise_sigma"]), seed=a.seed, subject="1",
                                            workers=a.workers)
        assert sim["simulation"]["acq_shape"] == ACQ_SHAPE.tolist(), sim["simulation"]["acq_shape"]
        assert np.allclose(sim["simulation"]["acq_voxel_size"], ACQ_VOX, atol=1e-9), sim["simulation"]["acq_voxel_size"]
        # Oblique affine: image axes R · diag(voxel size), the slab's centre at the world origin.
        aff = np.eye(4)
        aff[:3, :3] = R @ np.diag(ACQ_VOX * [np.sign(s["affine"][0, 0]), 1, 1])   # the source's left-right sense
        aff[:3, 3] = -aff[:3, :3] @ ((ACQ_SHAPE - 1) / 2)

        def img(a, dtype):
            im = nib.Nifti1Image(np.asarray(a, dtype), aff)
            im.header.set_qform(aff, 1)
            im.header.set_sform(aff, 1)
            im.header.set_xyzt_units("mm", "sec")
            return im
        anat, der, rn = sim["anat"], sim["derivatives"], sim["recon_name"]
        ld = lambda p: np.asarray(nib.load(p).dataobj)  # noqa: E731
        inp = os.path.join(out, "inputs")
        os.makedirs(inp, exist_ok=True)
        for part, name in (("phase", "phase"), ("mag", "magnitude")):
            v = np.stack([ld(os.path.join(anat, f"{rn}_echo-{e}_part-{part}_MEGRE.nii")) for e in (1, 2)], -1)
            nib.save(img(v, np.float32), os.path.join(inp, f"{name}.nii.gz"))
        mask = ld(sim["mask"]) > 0
        nib.save(img(mask, np.uint8), os.path.join(inp, "mask.nii.gz"))
        gt = os.path.join(out, "groundtruth")
        os.makedirs(gt, exist_ok=True)
        for src, dst, dt in (("Chimap", "chimap", np.float32), ("fieldmap", "totalfield", np.float32),
                             ("desc-shimmed_fieldmap", "totalfield-shimmed", np.float32),
                             ("fieldmap-local", "localfield", np.float32), ("dseg", "dseg", np.int16)):
            nib.save(img(ld(os.path.join(der, f"{rn}_{src}.nii")), dt), os.path.join(gt, f"{dst}.nii.gz"))
        with open(os.path.join(der, f"{rn}_phantom.json")) as fh:
            phj = json.load(fh)
    params = {"TE": TES, "B0": B0, "B0_dir": [float(v) for v in b0_dir], "voxel_size": ACQ_VOX.tolist()}
    with open(os.path.join(out, "inputs", "params.json"), "w") as fh:
        json.dump(params, fh, indent=1)
    case = {"what": "synthetic UK Biobank-geometry case (QSMxT/QSM-CI#467)", "tilt_deg": a.tilt, "seed": a.seed,
            "acquisition": {"shape": ACQ_SHAPE.tolist(), "voxel_size": ACQ_VOX.tolist(), "TE": TES, "B0": B0,
                            "B0_dir": params["B0_dir"], "phantom_voxel_size": fvox.tolist(),
                            "phantom_shape": fshape.tolist(), "slab_start": slab_lo.tolist()},
            "mask_voxels": int(mask.sum()), "simulation": phj.get("simulation"),
            "source": s["source"], "phantom_meta": {k: v for k, v in phj.items() if k not in ("simulation", "sources")}}
    with open(os.path.join(out, "groundtruth", "case.json"), "w") as fh:
        json.dump(case, fh, indent=1, default=str)
    print("wrote", out, "mask voxels", int(mask.sum()), "B0_dir", np.round(b0_dir, 4).tolist())


if __name__ == "__main__":
    main()
