#!/usr/bin/env python3
"""RSS-combine each harmonization acquisition's multi-echo magnitude into a 3D volume and upload it to
HuggingFace at repro/<acq>/<acq>__magnitude.nii.gz — the per-acquisition reference the viewer's Magnitude
layer loads (deterministic URL, one per acq, shared by every pipeline of that acq). One commit, ~23 files.

The magnitude is input data, so only acquisitions whose inputs are public (scripts/datasets.json
`osf_public`) are uploaded: the travelling-head (EMTP) magnitudes stay off the public Hub until
their data are published, and the viewer shows no Magnitude layer for them."""
import os, glob, json
import numpy as np, nibabel
from huggingface_hub import HfApi, CommitOperationAdd

api = HfApi(token=os.environ["HF_QSMXT_KEY"])
REPO = os.environ.get("HF_VOLUMES_REPO", "qsmxt/qsm-ci-volumes")
OUT = os.environ.get("MAG_RSS_DIR", "mag_rss")
ACQS = os.environ.get("REPRO_ACQS", "*")   # shell glob, as in matrix_sandbox.slurm
REG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "datasets.json")))
os.makedirs(OUT, exist_ok=True)
ops = []
for d in sorted(glob.glob(f"data/harmonization/{ACQS}/inputs")):
    acq = d.split("/")[-2]
    if acq == "_align":
        continue
    if REG.get(acq, {}).get("osf_public") is False:
        print(f"skipped {acq}: its inputs are private")
        continue
    mp = os.path.join(d, "magnitude.nii.gz")
    if not os.path.exists(mp):
        continue
    img = nibabel.load(mp)
    m = np.asanyarray(img.dataobj, dtype="float32")
    rss = np.sqrt(np.sum(m ** 2, axis=3)) if m.ndim == 4 else m   # SNR-weighted structural reference
    out = f"{OUT}/{acq}__magnitude.nii.gz"
    nibabel.save(nibabel.Nifti1Image(rss.astype("float32"), img.affine), out)
    ops.append(CommitOperationAdd(path_in_repo=f"repro/{acq}/{acq}__magnitude.nii.gz", path_or_fileobj=out))
    print(f"prepared {acq}: {rss.shape}")

api.create_commit(repo_id=REPO, repo_type="dataset", operations=ops,
                  commit_message="Add RSS-combined magnitude per harmonization acquisition (viewer Magnitude layer)")
print(f"uploaded {len(ops)} magnitude volumes to {REPO}")
