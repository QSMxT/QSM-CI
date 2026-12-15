"""Guard: the shared workflow steps stay shared (#227).

The container reaper, the CLI install and the apptainer setup were verbatim copies across
`evaluate.yml` / `score.yml` / `repro.yml` / `ci.yml`, and `score.yml` and `repro.yml` had already
drifted apart. They now live in `.github/actions/*`; these tests make a re-inlined copy fail here
rather than six months later when only one of them has the fix.
"""
from __future__ import annotations

from pathlib import Path

import pytest
import yaml


ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS = sorted((ROOT / ".github" / "workflows").glob("*.yml"))
ACTIONS = sorted((ROOT / ".github" / "actions").glob("*/action.yml"))


def _steps(workflow: Path):
    """Yield (job name, index, step) for every step in a workflow."""
    doc = yaml.safe_load(workflow.read_text())
    for job_name, job in (doc.get("jobs") or {}).items():
        for i, step in enumerate(job.get("steps") or []):
            yield job_name, i, step


def _local_uses(step) -> "str | None":
    u = str(step.get("uses") or "")
    return u if u.startswith("./.github/actions/") else None


def test_the_composites_exist():
    assert ACTIONS, "no composite actions found under .github/actions/"
    names = {a.parent.name for a in ACTIONS}
    assert {"reap-containers", "kill-job-containers", "install-cli", "setup-apptainer"} <= names


@pytest.mark.parametrize("action", ACTIONS, ids=lambda a: a.parent.name)
def test_each_composite_is_a_valid_composite_action(action):
    doc = yaml.safe_load(action.read_text())
    assert doc.get("name") and doc.get("description"), f"{action} needs a name and a description"
    assert doc["runs"]["using"] == "composite"
    for step in doc["runs"]["steps"]:
        # Composite steps silently reject these; the reaper's swallow-my-own-failure has to be in
        # the script instead (see the comment in reap-containers/action.yml).
        assert "continue-on-error" not in step, (
            f"{action}: composite steps cannot carry continue-on-error — "
            "handle it inside the step, and set it on the caller's `uses:` step")
        if "run" in step:
            assert step.get("shell"), f"{action}: a composite `run` step must declare its shell"


@pytest.mark.parametrize("workflow", WORKFLOWS, ids=lambda p: p.name)
def test_every_referenced_composite_exists(workflow):
    for job, i, step in _steps(workflow):
        used = _local_uses(step)
        if used:
            path = ROOT / used[2:] / "action.yml"
            assert path.exists(), f"{workflow.name}:{job} step {i} uses a missing {used}"


@pytest.mark.parametrize("workflow", WORKFLOWS, ids=lambda p: p.name)
def test_a_local_composite_is_only_used_after_checkout(workflow):
    """`./.github/actions/…` is resolved from the workspace, so it does not exist until checkout."""
    doc = yaml.safe_load(workflow.read_text())
    for job_name, job in (doc.get("jobs") or {}).items():
        steps = job.get("steps") or []
        checkout = next((i for i, s in enumerate(steps) if "checkout" in str(s.get("uses", ""))), None)
        for i, step in enumerate(steps):
            if _local_uses(step):
                assert checkout is not None and checkout < i, (
                    f"{workflow.name}:{job_name} step {i} uses a local composite before checkout")


def test_the_reaper_is_not_inlined_in_any_workflow():
    """60 lines of embedded Python, twice, is what this replaced."""
    for wf in WORKFLOWS:
        text = wf.read_text()
        assert "docker\", \"ps\", \"-q\"" not in text and "label=qsmci\"" not in text, (
            f"{wf.name} has an inlined container reaper again — use ./.github/actions/reap-containers")


def test_the_scoring_workflows_all_install_the_cli_the_same_way():
    """A drifted install is how one workflow ends up on a different scipy than the others, and the
    metric values depend on it."""
    installers = {}
    for wf in WORKFLOWS:
        for job, i, step in _steps(wf):
            if "pip install" in str(step.get("run") or "") and "eval/requirements.txt" in str(step["run"]):
                installers.setdefault(wf.name, []).append(step["run"])
    assert not installers, (
        f"these workflows install the scorer by hand instead of via ./.github/actions/install-cli: "
        f"{sorted(installers)}")
