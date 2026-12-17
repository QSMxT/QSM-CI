"""Failure cases: results the site keeps and shows, flagged, but leaves out of every pooled statistic.

A failure case is one (pipeline, acquisition) result that is known to be wrong for a stated reason
(a method failing on that input, not a reproducibility finding). The list lives in one hand-edited,
checked-in file, results/failure_cases.json, read by everything that pools results:

  scripts/repro_eval.py fits     no fit for a pair with a failure case on either side (counted as
                                 `n_failure`); the cohort payload records the cases it applied in
                                 `failure_cases`
  scripts/gen_repro_regions.py   no regional values for a failure case
  web/js/failureCases.js         the site marks them (a red note on the result's own page, a pink
                                 outline on links to it) and reproBin.js masks them out of a payload
                                 written before they were listed

Format:

  {"reasons": {"<code>": {"label": "<short title>", "explanation": "<what failed and why>"}},
   "cases":   [{"pipeline": "<pipeline id>", "acquisition": "<registry key>", "reason": "<code>",
                "note": "<optional, this case only>"}]}

`pipeline` is the '+'-joined pipeline id the payloads use (repro_eval.pipeline_identity);
`acquisition` is the scripts/datasets.json key (the run's `phantom`). The explanation is public: a short
description of the method failure, never study results.

Standard library only, so the dependency-free post-processing scripts can read it too.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATH = ROOT / "results" / "failure_cases.json"
CASE_FIELDS = ("pipeline", "acquisition", "reason")


def validate(doc: dict) -> dict:
    """`doc` itself, or ValueError naming every problem: a reason without a label or explanation, a
    case missing a field or naming an unknown reason, or the same (pipeline, acquisition) twice."""
    errors = []
    reasons = doc.get("reasons")
    cases = doc.get("cases")
    if not isinstance(reasons, dict) or not isinstance(cases, list):
        raise ValueError("failure cases need a `reasons` object and a `cases` list")
    for code, r in reasons.items():
        if not isinstance(r, dict) or not r.get("label") or not r.get("explanation"):
            errors.append(f"reason {code!r} needs a label and an explanation")
    seen = set()
    for i, c in enumerate(cases):
        missing = [f for f in CASE_FIELDS if not isinstance(c, dict) or not c.get(f)]
        if missing:
            errors.append(f"case {i} lacks {', '.join(missing)}")
            continue
        if c["reason"] not in reasons:
            errors.append(f"case {i} ({c['pipeline']} on {c['acquisition']}) names unknown reason {c['reason']!r}")
        key = (c["pipeline"], c["acquisition"])
        if key in seen:
            errors.append(f"case {i}: {c['pipeline']} on {c['acquisition']} is listed twice")
        seen.add(key)
    if errors:
        raise ValueError("invalid failure cases:\n  " + "\n  ".join(errors))
    return doc


def load(path=None) -> dict:
    """The validated failure-case document. The file is checked in, so a missing one is an error, not
    an empty list: silently pooling known failures is the outcome this exists to prevent."""
    return validate(json.loads(Path(path or PATH).read_text()))


def keys(doc: dict) -> set:
    """{(pipeline, acquisition)} of every failure case."""
    return {(c["pipeline"], c["acquisition"]) for c in doc["cases"]}
