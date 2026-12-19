#!/bin/bash
#SBATCH --job-name=qsmci-repro-matrix-sb
#SBATCH --account=a_ai_collab
#SBATCH --partition=general
#SBATCH --qos=normal
#SBATCH --time=24:00:00
#SBATCH --cpus-per-task=16
# 64G, not the 300G this used to reserve: across 184 completed tasks of this exact array (same
# --exclude, same QSM_CI_JOBS) sacct put median MaxRSS at 21.7G and the PEAK at 31.4G, so 300G
# over-reserved by ~10x. 64G keeps 2x headroom over that peak. If you ever drop the inr-qsm/modip
# exclusion below, raise this again — inr-qsm's full-volume SIREN is what made the old number look
# necessary (see matrix_gpu.slurm, which keeps 256G for exactly that reason).
#SBATCH --mem=64G
# %40, not %12: the throttle was the only thing limiting concurrency here. Pending tasks sat on
# reason=JobArrayTaskLimit while the partition had thousands of idle CPUs, and 40 concurrent tasks
# schedule without trouble. At a ~1.5h median task this is ~3-4h for the 92-task array instead of
# ~12-14h.
#SBATCH --array=0-91%40
#SBATCH --output=slurm-%x-%A_%a.out
umask 077   # campaign run dirs hold unpublished inputs and results: owner-only files

# The composed harmonization matrix with the prebuilt-image override (QSMCI_SANDBOX_DIR, built by
# build_sifs.slurm): the campaign's methods, parity versions and chains (scripts/repro_campaign.yml,
# CAMPAIGN overrides), its gpu methods left to matrix_gpu.slurm. 16 shards per acquisition keep each
# task to ~60 pipelines, so with STREAM_PUBLISH=1 (stats, upload, delete per shard) a running task
# holds a few GB, not the whole acquisition's volumes and work directory.
source /scratch/user/uqaste15/projects/qsm-ci/env/bin/activate
set -uo pipefail
cd "${SLURM_SUBMIT_DIR:?}"
export APPTAINER_CACHEDIR=${APPTAINER_CACHEDIR:-/scratch/user/uqaste15/cache/apptainer}
export APPTAINER_TMPDIR=${APPTAINER_TMPDIR:-/scratch/user/uqaste15/cache/apptainer-tmp}
export PROOT_NO_SECCOMP=1
export QSMCI_SANDBOX_DIR=/scratch/project_mnt/S0169/uqaste15/projects/qsm-ci/data/2026-11-07-qsmci-ghcr-sifs   # runner execs the prebuilt .sif here
export QSM_CI_JOBS=4

N_SHARDS=${N_SHARDS:-16}
# RUNS_PREFIX names the shard files (pipeline.py empties its --runs-out file on start, so a campaign
# that must not overwrite earlier shard files uses its own prefix, e.g. runs-repro-v10). EXTRA_EXCLUDE
# adds slugs to --exclude (comma-separated). INCLUDE (comma-separated slugs) restricts the run to those
# stages, e.g. the upstreams plus one newly added dipole; N_SHARDS sets shards per acquisition.
# Export these in the environment and submit with --export=ALL: sbatch --export=ALL,INCLUDE=a,b
# splits on the commas and passes only INCLUDE=a.
# SKIP_IDS (a file of run ids, one per line) leaves pipelines an earlier tranche already computed out
# of the matrix, e.g. the ok rows of a first tranche run with INCLUDE (pipeline.py --skip-ids).
# REPRO_ACQS (shell glob, default *) limits the campaign to matching active acquisitions (entries
# with active: false, such as the harmonization pilot, are skipped), e.g.
# REPRO_ACQS='s0*' for the EMTP traveling heads; size --array to match (acquisitions x shards).
mapfile -t ACQS < <(python -c "
import fnmatch, json, os
reg = json.load(open('scripts/datasets.json'))
pat = os.environ.get('REPRO_ACQS', '*')
print('\n'.join(sorted(k for k, v in reg.items() if v.get('track') == 'repro' and v.get('active', True) and fnmatch.fnmatch(k, pat))))")
# ARRAY_OFFSET: Bunya caps array indices at 1000 (MaxArraySize 1001), so a campaign of more tasks
# is submitted as several arrays, each with the offset of its first task.
TASK=$((SLURM_ARRAY_TASK_ID + ${ARRAY_OFFSET:-0}))
ACQ=${ACQS[$((TASK / N_SHARDS))]}
SHARD=$((TASK % N_SHARDS))

echo "== [sandbox] acquisition $ACQ shard $SHARD/$N_SHARDS (QSMCI_SANDBOX_DIR=$QSMCI_SANDBOX_DIR)"
python scripts/pipeline.py \
    --phantom "$ACQ" --track repro --mode composed --runner apptainer \
    --shard "$SHARD/$N_SHARDS" \
    --campaign "${CAMPAIGN:-scripts/repro_campaign.yml}" --campaign-part cpu \
    ${EXTRA_EXCLUDE:+--exclude "$EXTRA_EXCLUDE"} \
    ${INCLUDE:+--include "$INCLUDE"} \
    ${SKIP_IDS:+--skip-ids "$SKIP_IDS"} \
    --work ".work-repro-sb-$ACQ-$SHARD" \
    --runs-out "results/${RUNS_PREFIX:-runs-repro}-$ACQ-s$SHARD.json"
[ "${STREAM_PUBLISH:-0}" = 1 ] && bash scripts/repro_slurm/stream_publish.sh "results/${RUNS_PREFIX:-runs-repro}-$ACQ-s$SHARD.json"
rm -rf ".work-repro-sb-$ACQ-$SHARD"
