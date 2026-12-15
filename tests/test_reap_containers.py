"""scripts/reap_containers.py — which containers the self-hosted reaper is allowed to kill (#227).

This policy used to live as 60 lines of Python embedded twice in the workflow YAML, where it could
not be run at all outside a self-hosted job. It decides whether to `docker kill` something that may
be another job's live work, so the rule that matters is the conservative one: anything it cannot
*confirm* is orphaned must survive.
"""
from __future__ import annotations

import datetime
import urllib.error

import pytest

import reap_containers as reap


ME = "12345"
NOW = datetime.datetime(2026, 9, 24, 12, 0, tzinfo=datetime.timezone.utc)


def container(run=None, job=None, started=NOW):
    """A `docker inspect` record, as should_reap() reads it."""
    labels = {}
    if run is not None:
        labels["qsmci.run"] = run
    if job is not None:
        labels["qsmci.job"] = job
    return {"Config": {"Labels": labels},
            "State": {"StartedAt": started.strftime("%Y-%m-%dT%H:%M:%S") + ".000000000Z"}}


def decide(info, *, mytag=f"{ME}-shard-0", active_names=None, api=None, monkeypatch=None):
    if monkeypatch is not None:
        monkeypatch.setenv("REPO", "QSMxT/QSM-CI")   # the API paths interpolate it
        monkeypatch.setenv("GH_TOKEN", "x")
    if api is not None:
        monkeypatch.setattr(reap, "api", api)
    return reap.should_reap(info, me=ME, mytag=mytag, now=NOW, active_names=active_names)[0]


# --- containers of this very run -----------------------------------------------------------------

def test_my_own_container_is_never_reaped():
    assert decide(container(run=ME, job=f"{ME}-shard-0")) is False


def test_an_untagged_container_of_my_run_is_never_reaped():
    """No job tag = something started before tagging, or by the job itself. Not ours to kill."""
    assert decide(container(run=ME)) is False


def test_a_finished_siblings_container_is_reaped(monkeypatch):
    """The cascading-OOM case: a failed sibling job's method container still holding its memory."""
    assert decide(container(run=ME, job=f"{ME}-shard-7"),
                  active_names=["score (shard-0, sim)"], monkeypatch=monkeypatch) is True


@pytest.mark.parametrize("name", ["score (shard-7, sim)", "score (shard-7)"])
def test_a_running_siblings_container_survives(name, monkeypatch):
    """Both matrix-name spellings — `(suffix, …)` and `(suffix)` — must be recognised as alive."""
    assert decide(container(run=ME, job=f"{ME}-shard-7"),
                  active_names=[name], monkeypatch=monkeypatch) is False


def test_an_unreachable_api_keeps_every_sibling_container(monkeypatch):
    """The conservative rule: if the job list can't be fetched, nothing of this run is killed."""
    def boom(path):
        raise OSError("network down")
    assert decide(container(run=ME, job=f"{ME}-shard-7"), api=boom, monkeypatch=monkeypatch) is False


# --- containers of other runs --------------------------------------------------------------------

@pytest.mark.parametrize("status,expected", [("completed", True), ("in_progress", False),
                                             ("queued", False)])
def test_another_run_is_reaped_only_once_it_has_completed(monkeypatch, status, expected):
    assert decide(container(run="99999"), api=lambda p: {"status": status},
                  monkeypatch=monkeypatch) is expected


def test_a_deleted_run_is_reaped(monkeypatch):
    """A 404 means the run is gone entirely, so its containers cannot belong to live work."""
    def gone(path):
        raise urllib.error.HTTPError(path, 404, "Not Found", {}, None)
    assert decide(container(run="99999"), api=gone, monkeypatch=monkeypatch) is True


@pytest.mark.parametrize("code", [403, 500, 502])
def test_another_runs_container_survives_an_api_error_that_is_not_a_404(monkeypatch, code):
    def err(path):
        raise urllib.error.HTTPError(path, code, "nope", {}, None)
    assert decide(container(run="99999"), api=err, monkeypatch=monkeypatch) is False


# --- containers with no run label at all ---------------------------------------------------------

def test_an_unlabelled_container_is_reaped_only_after_twelve_hours():
    fresh = container(started=NOW - datetime.timedelta(hours=11, minutes=59))
    stale = container(started=NOW - datetime.timedelta(hours=12, minutes=1))
    assert decide(fresh) is False
    assert decide(stale) is True


# --- the job-name match ---------------------------------------------------------------------------

def test_the_job_suffix_is_matched_whole_not_as_a_prefix():
    """`shard-1` must not be read as alive just because `shard-10` is running."""
    assert reap.job_is_finished(["score (shard-10, sim)"], f"{ME}-shard-1", ME) is True
    assert reap.job_is_finished(["score (shard-1, sim)"], f"{ME}-shard-1", ME) is False


def test_an_unknown_job_list_is_not_an_answer():
    assert reap.job_is_finished(None, f"{ME}-shard-1", ME) is None
