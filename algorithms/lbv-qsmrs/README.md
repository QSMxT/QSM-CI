# LBV

Laplacian Boundary Value: solves the Laplacian of the field with boundary conditions.

- **Stage:** `bfr` (totalfield → localfield, ppm)
- **Engine:** [QSMxT](https://github.com/QSMxT/QSMxT) — the [QSM.rs](https://github.com/astewartau/QSM.rs) Rust implementation
- **Reference:** Zhou et al., NMR Biomed 2014 · doi:[10.1002/nbm.3064](https://doi.org/10.1002/nbm.3064)

## How QSM-CI runs it

```bash
qsmxt bgremove lbv /input/totalfield.nii.gz -m /input/mask.nii.gz -o /output/localfield.nii.gz --b0-direction <B0>
```

## Parameters

| parameter | default | description |
|---|---|---|
| `tol` | 1e-6 | convergence tolerance |
| `erode_voxels` | 0 | erode the mask by this many voxels before background removal (`qsmxt run --bf-erode-voxels`); the field is left whole |
| `offset_order` | auto | after background removal, subtract the least-squares polynomial of this degree (0–3) over the mask from the local field (`qsmxt run --bf-offset-order`): a single echo's phase offset; `auto`: 3 with one echo, otherwise 0 |

_Citations/DOIs are auto-generated best-effort references and should be verified._
