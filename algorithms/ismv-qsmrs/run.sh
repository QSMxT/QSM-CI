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
fi
# offset_order: after background removal, subtract the least-squares polynomial of degree N over the mask
# from the local field, as `qsmxt run --bf-offset-order` (QSM.rs BgRemovalConfig::offset_order): a
# single echo's phase offset, which PDF, iSMV and LBV leave in.
# Default `auto`: with one echo (params.json TE) QSM.rs's single-echo rule value (bgremove.single-echo-offset: 3),
# otherwise 0, as QSMxT adjusts per scan for a bipolar readout. An explicit number wins (0 keeps a
# parity version as its toolbox runs it). A qsmxt without the flag is an error, so a setting is never
# dropped. What was applied goes to the run log.
OFFSET=auto
[ -f "$CFG" ] && OFFSET=$(jq -r '.offset_order // "auto"' "$CFG")
if [ "$OFFSET" = auto ]; then
  if [ "$(jq '.TE | length' "$IN/params.json")" -eq 1 ]; then OFFSET=3; else OFFSET=0; fi
  echo "offset_order auto: $OFFSET ($(jq '.TE | length' "$IN/params.json") echo(es); QSM.rs rule bgremove.single-echo-offset)"
fi
if [ "$OFFSET" != 0 ]; then
  qsmxt bgremove ismv --help 2>/dev/null | grep -q -- '--bf-offset-order' \
    || { echo "offset_order $OFFSET needs a qsmxt with --bf-offset-order" >&2; exit 1; }
  SET="$SET --bf-offset-order $OFFSET"
fi
qsmxt bgremove ismv "$IN/totalfield.nii.gz" -m "$IN/mask.nii.gz" -o "$OUT/localfield.nii.gz" --b0-direction $B0 $SET
