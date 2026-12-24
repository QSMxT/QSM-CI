# HC-ChiSep (QSM.rs)

HC-ChiSep (hollow-cylinder χ-separation with signal-derived fibre orientation) as the Rust port in
QSM.rs that QSMxT exposes as `qsmxt separate hc-chisep`. It follows the
[`hc-chisep-qsmci`](../hc-chisep-qsmci) entry's `recon.py` at db79def: Dr+ = 137 Hz/ppm at 3 T
scaled by B0/3, Dr− = Dr+, and the white-matter fit only on an echo train spanning at least 30 ms
with a last echo of at least 35 ms; otherwise the two-source closed form.

- **Stage:** `chi-separation`: reads `chimap` (χ_total, ppm), `r2prime` (Hz), `magnitude` (4D
  multi-echo GRE), `mask`, `params` (`TE`, `B0`), and `se_magnitude` with `se_TE` when present;
  writes `chi-para.nii.gz` (χ+ ≥ 0) and `chi-dia.nii.gz` (|χ−|), both ppm.
- **Engine:** QSMxT / [QSM.rs](https://github.com/astewartau/QSM.rs), `src/separation/hc_chisep.rs`
  (astewartau/QSM.rs#536).
- **Original:** [`hc-chisep-qsmci`](../hc-chisep-qsmci); the two entries share
  `algorithm: hc-chisep`, so they form a port parity pair (docs/parity.md).
- **Image:** the pinned qsm-ci QSMxT image (`algorithms/_qsmxt`). `ci_skip` until that image is a
  qsmxt release with QSM.rs v0.49.0; parity runs it against a qsmxt build. Run it with
  `qsm-ci run hc-chisep-qsmrs`.
