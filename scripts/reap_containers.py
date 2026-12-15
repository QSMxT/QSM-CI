#!/usr/bin/env python3
"""Kill qsm-ci containers left behind by runs/jobs that are no longer alive.

The self-hosted runner is a shared box, so a method container outliving the job that started it
keeps its memory until something reclaims it — and a long scoring run's later jobs were cascading
into OOM on exactly those leftovers. This runs before each self-hosted job and reaps what it can
*prove* is orphaned.

It is deliberately conservative: anything it cannot confirm dead is left running. A container is
reaped only when

* it belongs to **another job of this same run** that the API reports is no longer in progress
  (a failed sibling's leftover), or
* it belongs to **another run** that the API reports completed, or has been deleted (404), or
* it carries **no run label at all** and has been up for more than 12 hours.

A container with no `qsmci.job` tag, or one tagged with *this* job, is never touched.

Read from the environment (all supplied by the composite action):
  GH_TOKEN        token for the GitHub API (the run/job status lookups)
  REPO            owner/name
  RUN_ID          this workflow run's id
  QSMCI_JOB_TAG   this job's container tag, `<run id>-<job suffix>`
"""
from __future__ import annotations

import datetime
import json
import os
import subprocess
import urllib.error
import urllib.request


ORPHAN_MAX_AGE_S = 12 * 3600      # an unlabelled container this old cannot be a live job's
API_TIMEOUT_S = 10


def sh(*a) -> str:
    return subprocess.run(a, capture_output=True, text=True).stdout.strip()


def api(path: str) -> dict:
    req = urllib.request.Request("https://api.github.com" + path,
                                 headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"]})
    with urllib.request.urlopen(req, timeout=API_TIMEOUT_S) as r:
        return json.load(r)


def container_ids() -> list:
    """Every running qsm-ci container: the `qsmci` label, plus the `qsm-ci-` name prefix for any
    started before the labels existed."""
    ids = sh("docker", "ps", "-q", "--filter", "label=qsmci").split()
    ids += [i for i in sh("docker", "ps", "-q", "--filter", "name=qsm-ci-").split() if i not in ids]
    return ids


def job_is_finished(active_names: "list | None", job_tag: str, run_id: str) -> "bool | None":
    """Is the job that owns `job_tag` finished? None = could not tell (so: keep the container).

    A job's container tag is `<run id>-<suffix>`, and the matrix job's API name embeds that suffix
    as `(suffix, …)` or `(suffix)`.
    """
    if active_names is None:
        return None
    sfx = job_tag[len(run_id) + 1:]
    return not any(f"({sfx}," in n or f"({sfx})" in n for n in active_names)


def should_reap(info: dict, *, me: str, mytag: str, now, active_names) -> "tuple[bool, list | None]":
    """(reap?, refreshed active_names) for one `docker inspect` record."""
    labels = info["Config"].get("Labels") or {}
    rid, jtag = labels.get("qsmci.run"), labels.get("qsmci.job")
    if rid == me:
        # Same run: my own and untagged containers are sacrosanct. Another job's container is kept
        # only while that job is still in progress.
        if not jtag or jtag == mytag:
            return False, active_names
        if active_names is None:
            try:
                jobs = api(f"/repos/{os.environ['REPO']}/actions/runs/{me}"
                           "/jobs?per_page=100&filter=latest").get("jobs", [])
                active_names = [j["name"] for j in jobs if j.get("status") == "in_progress"]
            except Exception:  # noqa: BLE001 — an unreachable API must not start killing things
                return False, None
        return bool(job_is_finished(active_names, jtag, me)), active_names
    if rid:
        try:
            return api(f"/repos/{os.environ['REPO']}/actions/runs/{rid}").get("status") == "completed", active_names
        except urllib.error.HTTPError as e:
            return e.code == 404, active_names      # the run is gone entirely
        except Exception:  # noqa: BLE001
            return False, active_names              # can't confirm -> keep
    started = info["State"]["StartedAt"][:19] + "+00:00"
    return (now - datetime.datetime.fromisoformat(started)).total_seconds() > ORPHAN_MAX_AGE_S, active_names


def main() -> None:
    now = datetime.datetime.now(datetime.timezone.utc)
    me, mytag = os.environ["RUN_ID"], os.environ.get("QSMCI_JOB_TAG", "")
    active_names = None   # in-progress job names of MY run, fetched once on first need
    for c in container_ids():
        info = json.loads(sh("docker", "inspect", c) or "[]")
        if not info:
            continue
        labels = info[0]["Config"].get("Labels") or {}
        kill, active_names = should_reap(info[0], me=me, mytag=mytag, now=now,
                                         active_names=active_names)
        if kill:
            print(f"reaping orphaned container {c} "
                  f"(run {labels.get('qsmci.run') or '-'}, job {labels.get('qsmci.job') or '-'})")
            sh("docker", "kill", c)


if __name__ == "__main__":
    main()
