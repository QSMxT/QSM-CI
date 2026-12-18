# WH-QSM

Weak-Harmonic QSM: jointly estimates susceptibility and a residual harmonic background field, correcting imperfect background-field removal.

- **Stage:** `dipole` (localfield → chimap, ppm)
- **Engine:** [QSMxT](https://github.com/QSMxT/QSMxT) — the [QSM.rs](https://github.com/astewartau/QSM.rs) Rust implementation
- **Reference:** Milovic et al., Magn Reson Med 2019 · doi:[10.1002/mrm.27483](https://doi.org/10.1002/mrm.27483)

## How QSM-CI runs it

```bash
qsmxt invert whqsm /input/localfield.nii.gz -m /input/mask.nii.gz -o /output/chimap.nii.gz --b0-direction <B0>
```

## Parameters

| parameter | default | description |
|---|---|---|
| `alpha1` | auto | gradient L1 (TV) penalty; `auto`: 2e-3 with one echo (QSM.rs `whqsm.single-echo-alpha1`), otherwise `multi_echo_alpha1` or QSMxT's 2e-4 |
| `mu1` | auto | gradient-consistency ADMM weight; `auto`: 2e-1 with one echo (QSM.rs `whqsm.single-echo-mu1`), otherwise `multi_echo_mu1` or QSMxT's 2e-2 |
| `multi_echo_alpha1` | none | `alpha1` that `auto` uses with several echoes |
| `multi_echo_mu1` | none | `mu1` that `auto` uses with several echoes |
| `beta` | 150 | harmonic-constraint weight |
| `max_iter` | 300 | iterations |
| `tol_update` | 0.1 | convergence threshold on the solution update (percent) |

_Citations/DOIs are auto-generated best-effort references and should be verified._
