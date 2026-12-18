# PDF

Projection onto Dipole Fields: models the background field as external dipoles.

- **Stage:** `bfr` (totalfield → localfield, ppm)
- **Engine:** [QSMxT](https://github.com/QSMxT/QSMxT) — the [QSM.rs](https://github.com/astewartau/QSM.rs) Rust implementation
- **Reference:** Liu et al., NMR Biomed 2011 · doi:[10.1002/nbm.1670](https://doi.org/10.1002/nbm.1670)

## How QSM-CI runs it

```bash
qsmxt bgremove pdf /input/totalfield.nii.gz -m /input/mask.nii.gz -o /output/localfield.nii.gz --b0-direction <B0>
```

## Parameters

| parameter | default | description |
|---|---|---|
| `tol` | 1e-5 | convergence tolerance |
| `erode_voxels` | 0 | erode the mask by this many voxels before background removal (`qsmxt run --bf-erode-voxels`); the field is left whole |
| `offset_order` | auto | after background removal, subtract the least-squares polynomial of this degree (0–3) over the mask from the local field (`qsmxt run --bf-offset-order`): a single echo's phase offset; `auto`: 3 with one echo, otherwise 0 |

_Citations/DOIs are auto-generated best-effort references and should be verified._
