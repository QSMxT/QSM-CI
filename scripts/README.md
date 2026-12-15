# scripts/

Maintainer tooling. Nothing here ships in the `qsm-ci` package (that is `qsm_ci/`); run everything
from the repo root (`python scripts/<name>.py`, `scripts/<name>.sh`). Each script's docstring is the
full reference — this file only says what each one is for and who calls it.

## CI — called by the workflows in `.github/workflows/`

| Script | What it does | Called from |
|---|---|---|
| `pipeline.py` | The evaluation runner: discovers submissions under `algorithms/`, runs the isolated + composed matrix on a dataset, scores every artifact with `qsm-eval`, writes `results/` | `score.yml`, `evaluate.yml`, `pipeline.yml`, `repro.yml` |
| `ci_eval_targets.py` | Decides which *changed* submissions need a per-PR smoke run (a code change, not a metadata-only `algorithm.yml` edit) | `evaluate.yml` |
| `gen_manifest.py` | **Reads** every `algorithms/*/algorithm.yml` (plus `datasets.json`) and writes `web/algorithms.json`, the manifest the site is built from. Not to be confused with `oneoff/gen_algorithms.py`, which *writes* submission folders | `ci.yml` (manifest sync check) |
| `merge_index.py` | Upserts the runs a rescore changed into the latest `results/index.json` by run id, so concurrent rescores never clobber each other | `score.yml`, `repro.yml` |
| `provenance.py` | When each row was scored and which version of each method it ran (`scored_at` / `method_versions`, shown on the submission page). `pipeline.py` stamps new rows with it; as a script it backfills rows scored before that | `score.yml` merge job; imported by `pipeline.py` |
| `publish_volumes.py` | Uploads per-run viewer volumes (and each phantom's truth, once) to the Hugging Face volumes repo and stamps their URLs into the index | `score.yml`, `repro.yml`, `hf-check.yml` |
| `publish_repro_intermediates.py` | Publishes the harmonization track's shared total-/local-field intermediates to the same HF repo | `repro.yml` |
| `repro_eval.py` | The no-ground-truth harmonization analysis (`register` / `stats` / `fits`) → one payload per cohort: `results/repro.json` + `repro_fits*.bin` (EMTP traveling heads); acquisitions of a retired group (`RETIRED_GROUPS` in `repro_format.py`) are skipped | `repro.yml`; Bunya via `repro_slurm/` |
| `repro_format.py` | The harmonization cohorts (`REPRO_GROUPS`: each cohort's site dataset key, label and payload file stem) and the binary columnar layout of their payloads (JSON index + float32 `.bin` columns): writer, reader, and `load_repro` / `load_regions` back to the nested form | imported by `repro_eval.py`, `gen_repro_regions.py` |
| `squash_hf_history.py` | Collapses the HF volumes repo's history to one commit to reclaim LFS storage (old versions and pruned paths stay in history until then). Best-effort: never fails its caller | `score.yml` merge job after every FULL rescore; `hf-housekeeping.yml` (`workflow_dispatch`) for a one-off; `repro_slurm/squash.slurm` on Bunya |
| `runner_cleanup.py` | Frees disk on the self-hosted runner box: QSM-CI container images no container uses and nothing pulled/tagged for 7 days (main's pins kept unless `--drop-pinned`; parity's `qsmxt-under-test` builds once their run finished), idle `.work/` / `.parity/` scratch (2 days) and old `_diag` logs (7 days), for every runner directory on the box. Safe alongside running jobs (tested by `tests/test_runner_cleanup.py`) | `runner-cleanup.yml` (weekly + `workflow_dispatch`) |
| `prune_inapplicable.py` | Drops composed rows from `results/index.json` that run a method off its trained field strength (`field_strength:` in `algorithm.yml` vs the phantom's in `datasets.json`), e.g. R2PRIMEnet-7T on a 3 T phantom: no longer planned, so nothing would replace them (tested by `tests/test_field_strength.py`) | `score.yml` merge job |
| `fetch_dataset.sh` | Downloads a registry phantom's zip from OSF and unpacks it into `inputs/` + `groundtruth/` (flattening a BIDS tree with `pack_dataset.py` when needed) | `score.yml`, `evaluate.yml`, `pipeline.yml`, `repro.yml` |
| `datasets.json` | The dataset/phantom registry — see [`data/README.md`](../data/README.md) | `fetch_dataset.sh`, `pipeline.py`, `gen_manifest.py`, the workflows |

### Running `score.yml`

- Each task has its own concurrency group, so a newer run cancels an older run's same tasks and
  leaves its other tasks alone.
- The merge job waits for every task, the self-hosted ones included, which can run for many hours.
- A cancelled or timed-out task still publishes the rows it finished; the rest is owed to the next
  run (`results/scoring-state.json`).
- GitHub's cap on concurrent hosted jobs can hold the merge and pages jobs back for hours when
  other runs are queued.
- A run that started before a tuning prune can add stale `tuned` rows back; run
  `scripts/prune_stale_tuned.py` again after it.
- A run keeps the code it started with: merge `main` into an open PR before running it again.

## Dataset building and packing

How each shipped dataset was made; re-run only to rebuild one.

| Script | What it does |
|---|---|
| `pack_dataset.py` | Flattens a `qsm-forward` BIDS output into the canonical `inputs/` + `groundtruth/` layout, plus `inputs-<level>/` for qsm-forward's degraded inputs (used by `fetch_dataset.sh` and `gen_chisep.py`) |
| `gen_chisep_preset.py` | Regenerates a ranked χ-separation dataset (`meso-3t`, `wm-micro-7t`, `ridani-3t-aniso-fitted`) from its pinned qsm-forward preset (`datasets.json` `generator`), packs it (with the realistic L3 inputs, `inputs-l3/`) and, with `--zip`, writes the upload zip with its md5 |
| `gen_chisep.py` | Reproducible generator for the retired χ-separation phantoms (`chisep-mc`, `ridani-*`) from the Challenge 2.0 head model; `--validate` runs `validate_phantom.py` on the result |
| `validate_phantom.py` | Measures whether a χ-separation phantom can discriminate methods (null-model triviality, noise ceiling) before spending hours on real separators |
| `make_invivo_zip.py` | Packs the 2016 QSM Challenge release into the prepacked in-vivo zip (`invivo`) |
| `pack_harmonization.py` | Packs the raw MGH two-scanner drop into the 23 prepacked MGH pilot acquisitions (`repro`, `group: harmonization-pilot`), recovering the echo times the sidecars lack |
| `publish_harmonization_osf.sh` | Uploads those acquisitions (and the raw exports) to the public OSF project; records file ids in `osf_harmonization_files.json` |
| `osf_harmonization_files.json` | The OSF file ids of every harmonization upload |
| `publish_harmonization_hf.py` | Uploads harmonization acquisitions to a Hugging Face dataset (the EMTP inputs: private `qsmxt/qsmci-emtp-inputs`) and wires `hf_repo`/`hf_path`/`sha256` into `datasets.json`; replaces the OSF upload (OSF goes read-only 19 Feb 2027) |
| `mirror_ridani_osf.py` | Mirrors the Ridani et al. OSF project (9xwhz) locally, with a manifest, as the bit-for-bit reference for the Ridani phantoms |
| `verify_ridani_gt.py` | Checks the `qsm-forward`-generated Ridani ground truth against that mirror and the paper's tables |

## Parameter sweeps and tuning

| Script | What it does |
|---|---|
| `sweep.py` | Isolated-mode grid sweep of each tunable method's parameters (xSIM objective) → `results/sweep_*.json`; run on Bunya |
| `sweep_report.py` | Baseline-vs-best table over the sweep outputs |
| `combo_sweep.py` | Joint (BFR → dipole) sweep: does a dipole method's isolated-tuned value survive being chained behind a real BFR? → `results/combo_sweep.json` |
| `combo_sweep_report.py` | Per-cell isolated-vs-in-combination report for the joint sweep |
| `prune_stale_tuned.py` | Drops `tuned` runs from `results/index.json` whose declared tuned value no longer exists in the method's `algorithm.yml` (tested by `tests/test_prune_stale_tuned.py`) |
| `rescore_chisep.py` | Recomputes the χ-separation metrics of rows already in `results/index.json` from their published source maps (`volumes.recon` / `recon-dia`) and a local copy of the phantom, without re-running any method (`index --phantom … --dataset … [--write]`); `pair` scores one χ+/χ− pair on disk (tested by `tests/test_chisep_joint_wiring.py`) |

## Diagnostics

| Script | What it does |
|---|---|
| `crosscheck_qsmrs.sh` | Drift guard: scores one recon with `qsm-eval` and with QSM.rs's own `ChallengeMetrics` and checks they agree (needs a QSM.rs checkout and the `qsm-ci` CLI) |
| `check_r2prime_consistency.py` | Is a phantom's shipped R2′ ground truth consistent with its shipped GRE/SE signal? (fits R2\* − R2 and correlates) |
| `gen_repro_regions.py` | Compacts `results/repro_rois.json` into one regional payload per cohort (`results/repro_regions.json` + `.bin`) that the harmonization Findings figures read; re-run after a harmonization publish |

## HPC (Bunya)

`repro_slurm/` holds the SLURM job files and helpers for running the full harmonization matrix
(CPU and GPU), building the apptainer images, and the HF publish/prune/squash sequence on Bunya. It
has its own [README](repro_slurm/README.md).

## `oneoff/` — done, kept for the record

Migrations and backfills that have already been applied to the published data, plus the scaffold
that first generated the QSM.rs submissions. They still run (each computes the repo root from its
own location), but there is no reason to run them again unless the situation they fixed recurs.

| Script | What it did |
|---|---|
| `oneoff/apply_metadata.py` | Added the taxonomy fields (`language`, `family`, `learning`, `engine`) to every `algorithm.yml` |
| `oneoff/backfill_regions.py` | Wrote per-run `regions.json` for runs scored before per-region stats existed, from their archived volumes |
| `oneoff/backfill_resources.py` | Stamped peak-memory / CPU summaries onto runs scored before `pipeline.py` recorded them |
| `oneoff/dedupe_hf_truth.py` | Collapsed the per-run ground-truth copies on the HF volumes repo into one shared file per phantom and repointed the index (the `repro_slurm/dedupe_*.slurm` jobs; tested by `tests/test_dedupe_hf_truth.py`) |
| `oneoff/gen_algorithms.py` | Generated the original `algorithms/*-qsmrs/` folders (`algorithm.yml`, `run.sh`, `README.md`). **Do not re-run**: the folders have since been hand-edited (authors, taxonomy, tuned parameters, tuning provenance) and it would overwrite them |
