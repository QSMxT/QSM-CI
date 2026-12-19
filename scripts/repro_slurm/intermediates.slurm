#!/bin/bash
#SBATCH --job-name=qsmci-repro-inter
#SBATCH --account=a_ai_collab
#SBATCH --partition=general
#SBATCH --qos=normal
#SBATCH --time=8:00:00
#SBATCH --cpus-per-task=16
#SBATCH --mem=200G
#SBATCH --array=0-22%8
#SBATCH --output=slurm-%x-%A_%a.out
umask 077   # campaign run dirs hold unpublished inputs and results: owner-only files

# Regenerate the harmonization track's INTERMEDIATE maps for the submission viewer: the field-mapping
# stage's total field and the background-removal stage's local field.
#
# These are per-COLUMN, not per-pipeline — one total field per field-mapping method, one local field
# per (field-mapping, bfr) pair — so `--columns-only` stops after the two upstream stages and never
# runs the dipole stage that multiplies 26 runs out into 660 pipelines. One array task per
# acquisition, no sharding: 26 runs each is a short job.
#
# The matrix runs deleted their work dirs, so nothing here is recoverable from the earlier passes;
# this recomputes the columns with the same submissions, inputs and masks, which is what the
# published recons were built on.
source /scratch/user/uqaste15/projects/qsm-ci/env/bin/activate
set -uo pipefail
cd "${SLURM_SUBMIT_DIR:?}"
export APPTAINER_CACHEDIR=${APPTAINER_CACHEDIR:-/scratch/user/uqaste15/cache/apptainer}
export APPTAINER_TMPDIR=${APPTAINER_TMPDIR:-/scratch/user/uqaste15/cache/apptainer-tmp}
export PROOT_NO_SECCOMP=1
export QSMCI_SANDBOX_DIR=/scratch/project_mnt/S0169/uqaste15/projects/qsm-ci/data/2026-11-07-qsmci-ghcr-sifs   # runner execs the prebuilt .sif here
export QSM_CI_JOBS=4

# REPRO_ACQS (shell glob, default *) limits the campaign to matching active acquisitions (entries
# with active: false, such as the harmonization pilot, are skipped), e.g.
# REPRO_ACQS='s0*' for the EMTP traveling heads; size --array to match (acquisitions x shards).
mapfile -t ACQS < <(python -c "
import fnmatch, json, os
reg = json.load(open('scripts/datasets.json'))
pat = os.environ.get('REPRO_ACQS', '*')
print('\n'.join(sorted(k for k, v in reg.items() if v.get('track') == 'repro' and v.get('active', True) and fnmatch.fnmatch(k, pat))))")
ACQ=${ACQS[$SLURM_ARRAY_TASK_ID]}

echo "== [intermediates] acquisition $ACQ"
python scripts/pipeline.py \
    --phantom "$ACQ" --track repro --mode composed --runner apptainer \
    --columns-only --emit-intermediates \
    --campaign "${CAMPAIGN:-scripts/repro_campaign.yml}" --campaign-part cpu \
    ${EXTRA_EXCLUDE:+--exclude "$EXTRA_EXCLUDE"} \
    --work ".work-repro-inter-$ACQ"
rm -rf ".work-repro-inter-$ACQ"
ls -la "results/_intermediates/$ACQ" 2>/dev/null | tail -30
