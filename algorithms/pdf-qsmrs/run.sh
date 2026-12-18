#!/usr/bin/env bash
# QSM-CI submission — PDF (bfr stage) via QSMxT / QSM.rs.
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
  V=$(jq -r '.tol // empty' "$CFG"); [ -n "$V" ] && SET="$SET --tol $V"
  # PDF.m's other settings (qsmxt after v10.0.0; v10.0.0 refuses them)
  V=$(jq -r '.n_cg // empty' "$CFG"); [ -n "$V" ] && SET="$SET --n-cg $V"
  V=$(jq -r '.space // empty' "$CFG"); [ -n "$V" ] && SET="$SET --space $V"
  V=$(jq -r '.n_pad // empty' "$CFG"); [ -n "$V" ] && SET="$SET --n-pad $V"
  # offset_order: after background removal, subtract the least-squares polynomial of degree N
  # over the mask from the local field, as `qsmxt run --bf-offset-order` (QSM.rs
  # BgRemovalConfig::offset_order): a single echo's phase offset, which PDF, iSMV and LBV leave in.
  # 0 (default): off. A qsmxt without the flag is an error, so the setting is never dropped.
  V=$(jq -r '.offset_order // 0' "$CFG")
  if [ "$V" != 0 ]; then
    qsmxt bgremove pdf --help 2>/dev/null | grep -q -- '--bf-offset-order' \
      || { echo "offset_order needs a qsmxt with bgremove pdf --bf-offset-order" >&2; exit 1; }
    SET="$SET --bf-offset-order $V"
  fi
fi
# erode_voxels: erode the mask by N voxels before background removal, as `qsmxt run
# --bf-erode-voxels` does (the same 6-connected erosion); the field is left whole, and the local
# field is 0 outside the eroded mask. 0 (default): the mask as given.
MASK="$IN/mask.nii.gz"
ERODE=0
[ -f "$CFG" ] && ERODE=$(jq -r '.erode_voxels // 0' "$CFG")
if [ "$ERODE" -gt 0 ]; then
  MASK="$(mktemp -d)/mask_eroded.nii.gz"
  qsmxt mask erode "$IN/mask.nii.gz" -o "$MASK" --iterations "$ERODE"
fi
# QSMxT after v10.0.0 ports MEDI's PDF.m (astewartau/QSM.rs#257): it weights the fit by
# Fit_ppm_complex's noise map from every echo's magnitude, and needs the field strength and echo
# times to put that map in the field's units. qsmxt v10.0.0 takes none of them.
if qsmxt bgremove pdf --help 2>/dev/null | grep -q -- '--field-strength'; then
  FS=$(jq -r .B0 "$IN/params.json"); TES=$(jq -r '.TE | map(tostring) | join(" ")' "$IN/params.json")
  exec qsmxt bgremove pdf "$IN/totalfield.nii.gz" -m "$MASK" -o "$OUT/localfield.nii.gz" \
    --b0-direction $B0 --field-strength "$FS" --echo-times $TES --magnitude "$IN/magnitude.nii.gz" $SET
fi
qsmxt bgremove pdf "$IN/totalfield.nii.gz" -m "$MASK" -o "$OUT/localfield.nii.gz" --b0-direction $B0 $SET
