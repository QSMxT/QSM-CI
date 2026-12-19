#!/usr/bin/env bash
# QSM-CI submission — TFI (bfr+dipole stage) via QSMxT / QSM.rs.
# Preconditioned total field inversion: total field -> susceptibility, doing its own background removal.
set -euo pipefail
IN="${1:-/input}"; OUT="${2:-/output}"
# Acquisition parameters are injected as env vars — no need to parse params.json/config.json:
#   $QSMCI_B0 (T)   $QSMCI_TE / $QSMCI_TE0 (s)   $QSMCI_B0_DIR   $QSMCI_VOXEL_SIZE (mm)
#   $QSMCI_SET_<NAME>  for each  qsm-ci run --set NAME=VALUE  override
B0=$(jq -r '.B0_dir | join(" ")' "$IN/params.json")

# TFI takes the total field in ppm directly (like NDI — no radians conversion; the QSM-CI contract's
# totalfield is already ppm and `qsmxt invert tfi` consumes ppm). Magnitude (provided by the
# bfr+dipole stage) is used for the SNR data weight + morphology mask.
MAG=""; [ -f "$IN/magnitude.nii.gz" ] && MAG="--magnitude $IN/magnitude.nii.gz"

# Parameter overrides (qsm-ci run --set NAME=VALUE) arrive as /input/config.json. Absent -> qsm-core
# TfiParams defaults (lambda 7.5e-5, precond 30) — honest, non-dataset-tuned.
SET=""
CFG="$IN/config.json"
if [ -f "$CFG" ]; then
  V=$(jq -r '.lambda // empty' "$CFG");  [ -n "$V" ] && SET="$SET --lambda $V"
  V=$(jq -r '.precond // empty' "$CFG"); [ -n "$V" ] && SET="$SET --precond $V"
  # MEDI_L1's other settings (merit and linear are booleans: `// empty` would swallow false)
  V=$(jq -r 'if has("merit") then .merit | tostring else empty end' "$CFG"); [ -n "$V" ] && SET="$SET --merit $V"
  V=$(jq -r 'if has("linear") then .linear | tostring else empty end' "$CFG"); [ -n "$V" ] && SET="$SET --linear $V"
  V=$(jq -r '.data_weighting // empty' "$CFG"); [ -n "$V" ] && SET="$SET --data-weighting $V"
  V=$(jq -r '.percentage // empty' "$CFG"); [ -n "$V" ] && SET="$SET --percentage $V"
  V=$(jq -r '.cg_tol // empty' "$CFG"); [ -n "$V" ] && SET="$SET --cg-tol $V"
  V=$(jq -r '.cg_max_iter // empty' "$CFG"); [ -n "$V" ] && SET="$SET --cg-max-iter $V"
  V=$(jq -r '.max_iter // empty' "$CFG"); [ -n "$V" ] && SET="$SET --max-iter $V"
  V=$(jq -r '.tol // empty' "$CFG"); [ -n "$V" ] && SET="$SET --tol $V"
  # Parity switches of `qsmxt invert tfi` (the original's odd-grid dipole kernel and its single
  # precision; astewartau/QSM.rs#407): `kernel` default|original, `precision` double|single.
  # Only qsmxt after v10.0.0 has them; v10.0.0 refuses the flags, so it runs without them.
  HELP=$(qsmxt invert tfi --help 2>/dev/null || true)
  V=$(jq -r '.kernel // empty' "$CFG"); [ -n "$V" ] && grep -q -- '--kernel' <<<"$HELP" && SET="$SET --kernel $V"
  V=$(jq -r '.precision // empty' "$CFG"); [ -n "$V" ] && grep -q -- '--precision' <<<"$HELP" && SET="$SET --precision $V"
fi
# offset_order: TFI's polynomial phase-offset term of degree N, solved with χ (QSM.rs
# TfiParams::offset_order, astewartau/QSM.rs#507): a single echo's phase offset, which TFI otherwise
# puts into χ.
# Default `auto`: with one echo (params.json TE) QSM.rs's single-echo rule value (tfi.single-echo-offset: 2),
# otherwise 0, as QSMxT adjusts per scan for a bipolar readout. An explicit number wins (0 keeps a
# parity version as its toolbox runs it). A qsmxt without the flag is an error for a non-zero setting, so it is never
# dropped. What was applied goes to the run log.
OFFSET=auto
[ -f "$CFG" ] && OFFSET=$(jq -r '.offset_order // "auto"' "$CFG")
if [ "$OFFSET" = auto ]; then
  if [ "$(jq '.TE | length' "$IN/params.json")" -eq 1 ]; then OFFSET=2; else OFFSET=0; fi
  echo "offset_order auto: $OFFSET ($(jq '.TE | length' "$IN/params.json") echo(es); QSM.rs rule tfi.single-echo-offset)"
fi
# The flag goes in even for 0: from QSMxT v13.3.0 an omitted flag means QSMxT's own single-echo
# default, which is on. A qsmxt without the flag has the correction off, so 0 needs no flag there.
if qsmxt invert tfi --help 2>/dev/null | grep -q -- '--tfi-offset-order'; then
  SET="$SET --tfi-offset-order $OFFSET"
elif [ "$OFFSET" != 0 ]; then
  echo "offset_order $OFFSET needs a qsmxt with --tfi-offset-order" >&2; exit 1
fi

# QSMxT after v10.0.0 runs TFI as the MEDI toolbox implements it (MEDI_L1 with a preconditioner,
# astewartau/QSM.rs#246): λ on MEDI's scale (default 1000), the field in radians over the echo
# spacing, every echo's magnitude required (edge mask and Fit_ppm_complex's noise weight). It needs
# the field strength and echo times; a `--set lambda` from v10.0.0 (λ 7.5e-5 scale) does
# not carry over. qsmxt v10.0.0 takes no scan parameters.
SCAN=""
if qsmxt invert tfi --help 2>/dev/null | grep -q -- '--field-strength'; then
  SCAN="--field-strength $(jq -r .B0 "$IN/params.json") --echo-times $(jq -r '.TE | map(tostring) | join(" ")' "$IN/params.json")"
fi
qsmxt invert tfi "$IN/totalfield.nii.gz" -m "$IN/mask.nii.gz" -o "$OUT/chimap.nii.gz" \
  --b0-direction $B0 $SCAN $MAG $SET
