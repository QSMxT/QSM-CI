#!/usr/bin/env bash
# QSM-CI submission: IR2QSM (dipole stage) via QSMxT / QSM.rs, the port of `ir2qsm`.
set -euo pipefail
IN="${1:-/input}"; OUT="${2:-/output}"

# B0 direction and field strength from params.json (QSMCI_* env, CONTRACT.md).
B0DIR="${QSMCI_B0_DIR:-0 0 1}"
# --dl-b0-aligned (qsmxt v13.4.0 and later): `off` runs the network on the scan's grid, as the original.
SET=""
CFG="$IN/config.json"
if [ -f "$CFG" ]; then
  V=$(jq -r '.dl_b0_aligned // empty' "$CFG"); [ -n "$V" ] && SET="$SET --dl-b0-aligned $V"
fi
qsmxt invert ir2qsm "$IN/localfield.nii.gz" -m "$IN/mask.nii.gz" -o "$OUT/chimap.nii.gz" \
  --b0-direction $B0DIR --field-strength "${QSMCI_B0:-3}" $SET
