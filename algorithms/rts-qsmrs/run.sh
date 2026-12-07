#!/usr/bin/env bash
# QSM-CI submission — RTS (dipole stage) via QSMxT / QSM.rs.
set -euo pipefail
IN="${1:-/input}"; OUT="${2:-/output}"
# Acquisition parameters are injected as env vars — no need to parse params.json/config.json:
#   $QSMCI_B0 (T)   $QSMCI_TE / $QSMCI_TE0 (s)   $QSMCI_B0_DIR   $QSMCI_VOXEL_SIZE (mm)
#   $QSMCI_SET_<NAME>  for each  qsm-ci run --set NAME=VALUE  override
B0=$(jq -r '.B0_dir | join(" ")' "$IN/params.json")

# Parameter overrides (qsm-ci run --set NAME=VALUE) arrive as /input/config.json.
SET=""
CFG="$IN/config.json"
if [ -f "$CFG" ]; then
  V=$(jq -r '.delta // empty' "$CFG"); [ -n "$V" ] && SET="$SET --delta $V"
  V=$(jq -r '.mu // empty' "$CFG"); [ -n "$V" ] && SET="$SET --mu $V"
  V=$(jq -r '.max_iter // empty' "$CFG"); [ -n "$V" ] && SET="$SET --max-iter $V"
  # Parity switch: QSM.jl's convergence check from ADMM iteration 1 (QSMxT/QSMxT#712). A release
  # without the flag refuses it, and the parity job reruns without the setting (dropped_settings).
  V=$(jq -r '.check_first_iteration // empty | tostring' "$CFG"); [ "$V" = "true" ] && SET="$SET --rts-check-first-iteration"
fi
qsmxt invert rts "$IN/localfield.nii.gz" -m "$IN/mask.nii.gz" -o "$OUT/chimap.nii.gz" --b0-direction $B0 $SET
