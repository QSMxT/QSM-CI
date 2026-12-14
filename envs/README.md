# Python environment for the Bunya repro jobs

`qsmci`: the env the `scripts/repro_slurm/` jobs activate on Bunya, at `/scratch/user/uqaste15/projects/qsm-ci/env`.
It is built with [uv](https://docs.astral.sh/uv/) from the hashed lock file `qsmci.lock.txt` (Python 3.9.25, Linux
x86_64). `qsmci.in` lists the same pins: the packages of the earlier `~/venvs/qsmci` (a venv on Bunya's system
Python 3.9) as frozen on 15 Dec 2026, so the v12 campaign's runs reproduce. The env's Python lives inside it, in
`env/python`, and it does not use the system site-packages.

`qsm-ci` itself is not in the lock. It is installed editable on top, from the code copy that a campaign ran
(for the v12.2 EMTP campaign, `/scratch/project_mnt/S0169/uqaste15/projects/emtp/work/2026-11-22-v12-campaign`).

## Rebuild

In a job, never on a login node. The 90-day scratch purge may delete the env; rebuild it from the lock.

```bash
SCR=/scratch/user/uqaste15; E=$SCR/projects/qsm-ci/env
UVV=0.13.9; UV=$SCR/cache/tools/uv-$UVV/uv
[ -x $UV ] || { mkdir -p $(dirname $UV) && curl -fsSL https://github.com/astral-sh/uv/releases/download/$UVV/uv-x86_64-unknown-linux-gnu.tar.gz | tar -xz --strip-components=1 -C $(dirname $UV); }
export UV_CACHE_DIR=$SCR/cache/uv UV_PYTHON_INSTALL_DIR=$E/python   # cache safe to delete; the Python stays with the env
rm -rf $E
$UV python install --no-bin 3.9.25
$UV venv --allow-existing --managed-python --python 3.9.25 $E
$UV pip sync --python $E/bin/python --require-hashes --only-binary :all: envs/qsmci.lock.txt
SETUPTOOLS_SCM_PRETEND_VERSION=0.0.0 $UV pip install --python $E/bin/python --no-deps -e <QSM-CI code copy>
```

The v12 campaign folder is kept as it ran, so its 15 Dec 2026 build installed `qsm-ci` from a copy of its
`pyproject.toml` and `qsm_ci/` and then pointed the editable finder (`__editable___qsm_ci_0_0_0_finder.py`) and
`direct_url.json` at the campaign's `qsm_ci/` (record on Bunya:
`$SCR/projects/admin/work/2026-12-14-layout-v2/batch-d-envs.md`).

To change a pin: edit `qsmci.in`, then
`$UV pip compile --python-version 3.9 --python-platform x86_64-unknown-linux-gnu --generate-hashes --no-header --only-binary :all: envs/qsmci.in -o envs/qsmci.lock.txt`.
