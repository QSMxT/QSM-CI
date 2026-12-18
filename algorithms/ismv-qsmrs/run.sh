#!/usr/bin/env bash
# QSM-CI submission — iSMV (bfr stage) via QSMxT / QSM.rs.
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
  V=$(jq -r '.variant // empty' "$CFG"); [ -n "$V" ] && SET="$SET --variant $V"   # wen2014 | qsmjl
  V=$(jq -r '.tol // empty' "$CFG"); [ -n "$V" ] && SET="$SET --tol $V"
  V=$(jq -r '.max_iter // empty' "$CFG"); [ -n "$V" ] && SET="$SET --max-iter $V"
  V=$(jq -r '.radius // empty' "$CFG"); [ -n "$V" ] && SET="$SET --radius $V"
  # offset_order: after background removal, subtract the least-squares polynomial of degree N
  # over the mask from the local field, as `qsmxt run --bf-offset-order` (QSM.rs
  # BgRemovalConfig::offset_order): a single echo's phase offset, which PDF, iSMV and LBV leave in.
  # 0 (default): off. A qsmxt without the flag is an error, so the setting is never dropped.
  V=$(jq -r '.offset_order // 0' "$CFG")
  if [ "$V" != 0 ]; then
    qsmxt bgremove ismv --help 2>/dev/null | grep -q -- '--bf-offset-order' \
      || { echo "offset_order needs a qsmxt with bgremove ismv --bf-offset-order" >&2; exit 1; }
    SET="$SET --bf-offset-order $V"
  fi
fi
qsmxt bgremove ismv "$IN/totalfield.nii.gz" -m "$IN/mask.nii.gz" -o "$OUT/localfield.nii.gz" --b0-direction $B0 $SET
