"""The dataset/phantom registry (scripts/datasets.json) and its pipeline.py consumers.

The registry is the single source of truth for every scoring dataset: score.yml's plan job expands
chi-separation methods across its active chisep-track phantoms, fetch_dataset.sh resolves OSF
files/pack flags from it, pipeline.py namespaces run ids by phantom with it, and gen_manifest.py
embeds it in web/algorithms.json for the site. These tests pin its shape (so a malformed entry fails
here, not mid-rescore) and the id-suffix / tuned-parameter fallback semantics that keep existing
published run ids stable.
"""
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
# scripts/pipeline.py comes in through the session-scoped `pipeline` fixture (tests/conftest.py).


def _registry() -> dict:
    return json.loads((ROOT / "scripts" / "datasets.json").read_text())


# ---- registry shape --------------------------------------------------------------------------

def test_registry_entries_are_well_formed():
    reg = _registry()
    assert reg, "registry is empty"
    for ph, d in reg.items():
        assert d.get("track"), f"{ph}: missing track"
        assert d.get("label"), f"{ph}: missing label"
        assert d.get("path"), f"{ph}: missing path"
        assert d.get("osf_file") or d.get("osf_env"), \
            f"{ph}: needs osf_file (literal id) and/or osf_env (secret name)"


def test_exactly_one_default_phantom_per_track(pipeline):
    # A no-ground-truth track (pipeline.NO_GT_TRACKS, e.g. repro) has NO default on purpose: its
    # composed run ids would otherwise drop the -<phantom> suffix and collide with the sim track's
    # composed ids (both build fm~bfr~dipole-cmp ids). Every one of its phantoms is namespaced.
    reg = _registry()
    tracks = {d["track"] for d in reg.values()}
    for t in tracks:
        defaults = [k for k, d in reg.items() if d["track"] == t and d.get("default")]
        if t in pipeline.NO_GT_TRACKS:
            assert defaults == [], f"track {t}: no-GT tracks must have no default phantom, got {defaults}"
            continue
        assert len(defaults) == 1, f"track {t}: expected exactly one default phantom, got {defaults}"
        assert reg[defaults[0]].get("active"), f"track {t}: default phantom {defaults[0]} is inactive"


def test_legacy_track_args_are_registry_keys():
    # sim/invivo are both a track name AND their track's default phantom id, so callers that pass
    # the bare track name keep working. (The chisep track's default is a named phantom, chisep-mc,
    # since the original single 'chisep' phantom was retired.)
    reg = _registry()
    for legacy in ("sim", "invivo"):
        assert legacy in reg, f"legacy phantom id '{legacy}' missing from the registry"
        assert reg[legacy]["track"] == legacy


# ---- pipeline.py: id namespacing ------------------------------------------------------------

def test_default_phantoms_keep_legacy_ids(pipeline):
    # The default phantom of every track adds NO id suffix — existing published run ids survive.
    reg = _registry()
    assert pipeline.phantom_suffix(None) == ""
    for ph, d in reg.items():
        if d.get("default"):
            assert pipeline.phantom_suffix(ph) == "", f"default phantom {ph} must not suffix ids"


def test_non_default_phantom_suffixes_ids(pipeline, tmp_path, monkeypatch):
    reg = _registry()
    reg["ridani-3t-iso"] = {"track": "chisep", "label": "Ridani 3T iso",
                            "osf_env": "OSF_FILE_RIDANI_3T_ISO",
                            "path": "data/ridani-3t-iso/scoring", "active": True}
    f = tmp_path / "datasets.json"
    f.write_text(json.dumps(reg))
    monkeypatch.setenv("QSMCI_DATASETS_FILE", str(f))
    assert pipeline.phantom_suffix("ridani-3t-iso") == "-ridani-3t-iso"
    assert pipeline.phantom_suffix("chisep-mc") == ""       # the chisep-track default keeps bare ids
    assert pipeline.default_phantom("chisep") == "chisep-mc"  # default phantom of the chisep track


def test_unknown_phantom_raises(pipeline):
    """A SystemExit naming the registry, not a bare KeyError: this is reachable from the CLI."""
    with pytest.raises(SystemExit, match="unknown phantom"):
        pipeline.phantom_suffix("nope-not-a-phantom")


# ---- pipeline.py: resolve_phantom, the whole --phantom policy in one pure function (#226) -----
#
# Previously main() assigned `phantom_sfx`/`phantom_track` onto the argparse namespace and eight
# call sites read them back through `getattr(args, …, "")`, so the default lived at every call site
# and none of this was reachable without driving the CLI end to end.

REG = {
    "sim":        {"track": "sim", "default": True, "path": "data/sim/scoring"},
    "chisep-mc":  {"track": "chisep", "default": True, "path": "data/chisep-mc/scoring"},
    "ridani-7t":  {"track": "chisep", "path": "data/ridani-7t/scoring"},
}


def test_no_phantom_is_the_legacy_invocation(pipeline):
    """Bare ids, no track override, and the sim dev dataset — what every pre-phantom call did."""
    p = pipeline.resolve_phantom(None, None, {})
    assert (p.sfx, p.track) == ("", None)
    assert p.dataset == pipeline.ROOT / "data/sim/dev"


def test_a_default_phantom_keeps_bare_ids_but_still_carries_its_track(pipeline):
    p = pipeline.resolve_phantom("chisep-mc", None, REG)
    assert p.sfx == ""                       # published run ids survive a re-score
    assert p.track == "chisep"               # …and still select the GRE-only composed matrix
    assert p.dataset == pipeline.ROOT / "data/chisep-mc/scoring"


def test_a_non_default_phantom_gets_a_disjoint_id_space(pipeline):
    p = pipeline.resolve_phantom("ridani-7t", None, REG)
    assert (p.sfx, p.track) == ("-ridani-7t", "chisep")


@pytest.mark.parametrize("phantom", [None, "sim", "ridani-7t"])
def test_an_explicit_dataset_always_wins(pipeline, phantom, tmp_path):
    """So a registered phantom can be scored against a local copy of its data."""
    assert pipeline.resolve_phantom(phantom, tmp_path, REG).dataset == tmp_path


def test_an_unregistered_phantom_is_refused(pipeline):
    with pytest.raises(SystemExit, match="unknown phantom 'nope'"):
        pipeline.resolve_phantom("nope", None, REG)


def test_a_pathless_registry_entry_is_refused_rather_than_guessed(pipeline):
    """Falling back to the sim dev data would score the wrong phantom under the right run id."""
    with pytest.raises(SystemExit, match="no `path`"):
        pipeline.resolve_phantom("broken", None, {"broken": {"track": "sim"}})


def test_the_policy_is_frozen(pipeline):
    """It is resolved once in main(); nothing downstream may edit it back into a mutable bag."""
    p = pipeline.resolve_phantom("ridani-7t", None, REG)
    with pytest.raises(Exception):
        p.sfx = "-something-else"


def test_the_derived_attributes_exist_before_any_phantom_is_resolved(pipeline):
    """`args.phantom_sfx` is read outright at six call sites, so the parser must default it."""
    args = pipeline._build_parser().parse_args([])
    assert args.phantom_sfx == ""
    assert args.phantom_track is None


# ---- pipeline.py: tuned-parameter fallback ---------------------------------------------------

DOC = {"parameters": [
    {"name": "lam", "default": 1, "tuned": {"chisep": 2, "ridani-3t-iso": 3}},
    {"name": "mu", "default": 4, "tuned": 5},                       # legacy scalar = sim only
    {"name": "tol", "default": 6, "tuned": {"sim": 7, "invivo": 8}},
]}


def test_tuned_exact_phantom_key_wins(pipeline):
    assert pipeline._tuned_overrides(DOC, "chisep", "ridani-3t-iso") == {"lam": "3"}


def test_tuned_falls_back_to_track_key(pipeline):
    # A phantom with no tuned entry of its own inherits the track-family tuning.
    assert pipeline._tuned_overrides(DOC, "chisep", "ridani-7t-aniso") == {"lam": "2"}
    assert pipeline._tuned_overrides(DOC, "chisep") == {"lam": "2"}


def test_tuned_legacy_scalar_is_sim_only(pipeline):
    assert pipeline._tuned_overrides(DOC, "sim") == {"mu": "5", "tol": "7"}
    assert pipeline._tuned_overrides(DOC, "sim", "sim") == {"mu": "5", "tol": "7"}
    assert pipeline._tuned_overrides(DOC, "invivo") == {"tol": "8"}
