#!/usr/bin/env bash
# QSM-CI submission: HC-ChiSep (chi-separation stage) via QSMxT / QSM.rs, the port of `hc-chisep-qsmci`.
#   consumes chimap.nii.gz (χ_total, ppm), r2prime.nii.gz (Hz), magnitude.nii.gz (4D multi-echo GRE),
#            mask.nii.gz, params.json (TE in s, B0 in T) [optional: se_magnitude.nii.gz with se_TE]
#   produces chi-para.nii.gz (χ+ ≥ 0, ppm), chi-dia.nii.gz (|χ−| ≥ 0, ppm)
# qsmxt's defaults are the reference's: Dr+ = 137 Hz/ppm at 3 T scaled by B0/3, Dr− = Dr+, and the
# white-matter branch only when the echo train spans at least 30 ms and reaches 35 ms
# (astewartau/QSM.rs#536, recon.py at QSMxT/QSM-CI db79def).
set -euo pipefail
IN="${1:-/input}"; OUT="${2:-/output}"
B0="$(jq -r .B0 "$IN/params.json")"
TES="$(jq -r '.TE | map(tostring) | join(" ")' "$IN/params.json")"

SE=""
if [ -f "$IN/se_magnitude.nii.gz" ]; then
  SE_TES="$(jq -r '.se_TE // [] | map(tostring) | join(" ")' "$IN/params.json")"
  [ -n "$SE_TES" ] && SE="--se-magnitude $IN/se_magnitude.nii.gz --se-echo-times $SE_TES"
fi

# -o is a PREFIX: qsmxt writes {prefix}_desc-paramagnetic_Chimap.nii and _desc-diamagnetic_ (the
# positive magnitude |χ−|, as the contract wants) uncompressed; publish the two gzipped.
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
qsmxt separate hc-chisep \
  --qsm "$IN/chimap.nii.gz" -m "$IN/mask.nii.gz" --r2prime "$IN/r2prime.nii.gz" \
  --magnitude "$IN/magnitude.nii.gz" --echo-times $TES --field-strength "$B0" $SE -o "$WORK/hc"
gzip -c "$WORK/hc_desc-paramagnetic_Chimap.nii" > "$OUT/chi-para.nii.gz"
gzip -c "$WORK/hc_desc-diamagnetic_Chimap.nii" > "$OUT/chi-dia.nii.gz"
