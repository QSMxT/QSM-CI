#!/usr/bin/env bash
# QSM-CI submission — WH-QSM (dipole stage) via QSMxT / QSM.rs.
set -euo pipefail
IN="${1:-/input}"; OUT="${2:-/output}"
B0=$(jq -r '.B0_dir | join(" ")' "$IN/params.json")

# Parameter overrides (qsm-ci run --set NAME=VALUE) arrive as /input/config.json.
SET=""
CFG="$IN/config.json"
if [ -f "$CFG" ]; then
  V=$(jq -r '.beta // empty' "$CFG"); [ -n "$V" ] && SET="$SET --beta $V"
  V=$(jq -r '.max_iter // empty' "$CFG"); [ -n "$V" ] && SET="$SET --max-iter $V"
  V=$(jq -r '.tol_update // empty' "$CFG"); [ -n "$V" ] && SET="$SET --tol-update $V"
  # Data weight: flat (WH_nlTV.m's default, 1 over the whole volume), flat-in-mask (qsmxt from
  # v12.0.0), max-normalised or in-vivo (these two read the magnitude).
  V=$(jq -r '.weight // empty' "$CFG"); [ -n "$V" ] && SET="$SET --weight $V"
  case "$V" in max-normalised|in-vivo) SET="$SET --magnitude $IN/magnitude.nii.gz";; esac
fi
# alpha1, mu1: default `auto`. With one echo (params.json TE), QSM.rs's one-echo values (rules
# whqsm.single-echo-alpha1 and whqsm.single-echo-mu1: 2e-3, 2e-1): a one-echo field is noisier than a
# multi-echo fit and WH-QSM streaks at its default. With several echoes, multi_echo_alpha1 and
# multi_echo_mu1 when set, otherwise QSMxT's defaults (2e-4, 2e-2), as QSMxT adjusts per scan for a
# bipolar readout. An explicit number wins on every input. What was applied goes to the run log.
ECHOES=$(jq '.TE | length' "$IN/params.json")
A1=auto; M1=auto; A1_ME=""; M1_ME=""
if [ -f "$CFG" ]; then
  A1=$(jq -r '.alpha1 // "auto"' "$CFG"); M1=$(jq -r '.mu1 // "auto"' "$CFG")
  A1_ME=$(jq -r '.multi_echo_alpha1 // empty' "$CFG"); M1_ME=$(jq -r '.multi_echo_mu1 // empty' "$CFG")
fi
[ "$A1_ME" = none ] && A1_ME=""; [ "$M1_ME" = none ] && M1_ME=""
if [ "$ECHOES" -eq 1 ]; then ONE_A1=2e-3; ONE_M1=2e-1; else ONE_A1=$A1_ME; ONE_M1=$M1_ME; fi
if [ "$A1" = auto ] || [ "$M1" = auto ]; then
  [ "$A1" = auto ] && A1=$ONE_A1
  [ "$M1" = auto ] && M1=$ONE_M1
  echo "alpha1/mu1 auto: ${A1:-qsmxt default} / ${M1:-qsmxt default} ($ECHOES echo(es); QSM.rs rules whqsm.single-echo-alpha1, -mu1)"
fi
[ -n "$A1" ] && SET="$SET --alpha1 $A1"
[ -n "$M1" ] && SET="$SET --mu1 $M1"
# QSMxT after v10.0.0: WH-QSM (WH_nlTV.m, astewartau/QSM.rs#233) converts the field to phase at the
# first echo time and needs the field strength and echo times for it; its default weight is
# WH_nlTV.m's flat one, so no magnitude. qsmxt v10.0.0 takes neither.
SCAN=""
if qsmxt invert whqsm --help 2>/dev/null | grep -q -- '--field-strength'; then
  SCAN="--field-strength $(jq -r .B0 "$IN/params.json") --echo-times $(jq -r '.TE | map(tostring) | join(" ")' "$IN/params.json")"
fi
qsmxt invert whqsm "$IN/localfield.nii.gz" -m "$IN/mask.nii.gz" -o "$OUT/chimap.nii.gz" --b0-direction $B0 $SCAN $SET
