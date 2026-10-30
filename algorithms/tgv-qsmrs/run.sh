#!/usr/bin/env bash
# QSM-CI submission — TGV (bfr+dipole stage) via QSMxT / QSM.rs.
set -euo pipefail
IN="${1:-/input}"; OUT="${2:-/output}"
B0=$(jq -r '.B0_dir | join(" ")' "$IN/params.json")

# Units: since qsmxt v10.0.0, `qsmxt invert tgv` takes the field in ppm (QSM-CI's totalfield
# contract) and writes χ in ppm, with no --echo-time / --field-strength. Its α are in ppm too, so a
# value means the same at every TE and field strength. (Before v10 the command expected a phase in
# radians and this script passed a dummy TE·B0 with 2π·γ·TE·B0 = 1 so a ppm field passed straight
# through; α given here were therefore already ppm-valued, and an override from that era means the
# same thing now.)
#
# REGULARIZATION DEFAULT: QSMxT's own (QSM.rs TgvParams::default — α1 = 0.0005 / 7.49 = 6.675e-5 ppm,
# α0 = 0.0015 / 7.49 = 2.002e-4 ppm: the Langkammer/nipype rad-domain α at the 7 T / 4 ms reference).
# Earlier QSM-CI releases passed α1 = 0.0005, α0 = 0.0015 here, because the bare default of the time
# (α = 0.001 in these units) over-smoothed; the v10 default is weaker than both, so that reason no
# longer applies and no α is passed unless overridden.

# Parameter overrides (qsm-ci run --set NAME=VALUE) arrive as /input/config.json.
SET=""
CFG="$IN/config.json"
if [ -f "$CFG" ]; then
  V=$(jq -r '.iterations // empty' "$CFG"); [ -n "$V" ] && SET="$SET --iterations $V"
  V=$(jq -r '.alpha1 // empty' "$CFG"); [ -n "$V" ] && SET="$SET --alpha1 $V"
  V=$(jq -r '.alpha0 // empty' "$CFG"); [ -n "$V" ] && SET="$SET --alpha0 $V"
fi

# QSMxT after v10.0.0 (QSM.rs main, run by the parity workflow's qsmxt builds) ports TGV.jl's
# qsm_tgv as it is: the field is scaled to phase at an echo time (--te, default the first), α are
# in the package's rad units at that TE and B0, and the iteration count comes from the voxel size.
# That CLI needs the field strength and echo times. Until the pin moves to such a release this
# branch runs only there; the α overrides above then mean rad-unit α (algorithm.yml documents the
# pinned v10's ppm α), so `--set alpha*` values from v10 do not carry over.
HELP=$(qsmxt invert tgv --help 2>/dev/null || true)
if grep -q -- '--field-strength' <<<"$HELP"; then
  FS=$(jq -r '.B0' "$IN/params.json"); TES=$(jq -r '.TE | map(tostring) | join(" ")' "$IN/params.json")
  SET="$SET --field-strength $FS --echo-times $TES"
fi

# Parity switches (QSMxT after QSMxT/QSMxT#460): `--set reference_divergence=true`,
# `reference_edge_erosion=true`, `reference_output_box=true` reproduce
# QuantitativeSusceptibilityMappingTGV.jl's w-update divergence, mask erosion and output box
# (astewartau/QSM.rs#324, #369). Off by default (QSM.rs's own behaviour); a qsmxt without the
# flag refuses the setting rather than silently ignoring it.
if [ -f "$CFG" ]; then
  for S in reference_divergence reference_edge_erosion reference_output_box; do
    V=$(jq -r --arg s "$S" '.[$s] // empty | tostring' "$CFG")
    case "$V" in
      ""|false) ;;
      true)
        F="--${S//_/-}"
        grep -q -- "$F" <<<"$HELP" || { echo "tgv-qsmrs: this qsmxt has no $F" >&2; exit 1; }
        SET="$SET $F" ;;
      *) echo "tgv-qsmrs: $S must be true or false, got $V" >&2; exit 1 ;;
    esac
  done
fi
qsmxt invert tgv "$IN/totalfield.nii.gz" -m "$IN/mask.nii.gz" -o "$OUT/chimap.nii.gz" --b0-direction $B0 $SET
