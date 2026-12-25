# ROMEO field mapping (QSM.rs)

Combined multi-echo B0 field mapping with ROMEO (Dymerska, Eckstein et al., *MRM* 2021) through the
QSMxT / QSM.rs engine's `qsmxt fieldmap romeo`: MCPC-3D-S phase-offset removal, template/temporal
multi-echo unwrapping, and a magnitude/TE-weighted B0 estimate (`--b0-estimation weighted-avg`).
The alternative to `laplacian-qsmrs`; it replaced an earlier per-echo unwrap + unweighted linear
fit.

- **Stage:** `field-mapping` — reads `phase` (multi-echo), `magnitude`, `mask`, `params`; writes
  `totalfield.nii.gz` (ppm)
- **Engine:** QSMxT / [QSM.rs](https://github.com/astewartau/QSM.rs) (Rust), CPU
- **Reference:** Dymerska et al., *Magn Reson Med* 2021 ·
  doi:[10.1002/mrm.28563](https://doi.org/10.1002/mrm.28563)
- **Image:** `ghcr.io/astewartau/qsm-ci/qsmxt:v14.0.0`, the shared QSMxT engine image
  ([`algorithms/_qsmxt`](../_qsmxt)), like the other QSM.rs methods. This folder has no Dockerfile:
  `run.sh` calls only `qsmxt`, so the separate `romeo-fieldmap` image (py-ref + qsmxt v9.15.0) it
  used to run on is no longer needed.

## How QSM-CI runs it

`run.sh` is a single `qsmxt fieldmap romeo` call over the input phase, magnitude, mask and
`params.json`, writing the total field in ppm.
It passes no ROMEO setting of its own (only `individual_unwrapping`, `correct_global` and
`temporal_uncertain_unwrapping` when they are set), so it runs QSMxT's defaults for the pinned release. From QSMxT v12.3.0 those re-unwrap, in
template mode, the voxels whose temporal unwrapping is uncertain (quality below 0.5, ROMEO.jl's
default; astewartau/QSM.rs#492); v12.2.0 and earlier used 0, which leaves them as they are (`temporal_uncertain_unwrapping: 0`
reproduces it). Single-echo
data and individual mode are unchanged.

```bash
qsm-ci run romeo-qsmrs --phase phase.nii.gz --magnitude magnitude.nii.gz --mask mask.nii.gz --params params.json -o totalfield.nii.gz
```
