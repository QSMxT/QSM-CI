# QSMxT engine image

Shared environment for every QSMxT-backed submission (the QSM.rs algorithms, `*-qsmrs`). Pinned to an
official QSMxT release (`v14.0.0`, built on QSM.rs v0.49.0) plus `jq` (used by each `run.sh` to read
`params.json` / `config.json`). Submissions mount their `run.sh` at `/algo` and call
`qsmxt fieldmap <algo>` / `qsmxt bgremove <algo>` / `qsmxt invert <algo>` / `qsmxt separate <algo>` /
`qsmxt qsmart`. The release archive is verified against its `SHA256SUMS` at build time.

    docker build --build-arg QSMXT_VERSION=v14.0.0 -t ghcr.io/astewartau/qsm-ci/qsmxt:v14.0.0 .
    docker push ghcr.io/astewartau/qsm-ci/qsmxt:v14.0.0

Each submission pins its own image in `image:` by digest (with the tag as a comment), so older
methods keep running against the release they were scored on. Build a new tag when a submission needs
a QSMxT version that is not published yet, and push it before the submission merges, since the run
phase has no network.

## With the deep-learning weights (`models.Dockerfile`)

The QSM.rs ports of the deep-learning models (`xqsm-qsmrs`, `hd-bet-qsmrs`, ...) need qsmxt's ONNX
weights, which qsmxt would download on first use; the run has no network. `models.Dockerfile` adds
them to a qsmxt image at `/opt/qsm-models` (`$QSM_MODEL_DIR`), fetched from `qsmxt/qsm-onnx-weights`
at a pinned commit and checked against `models.sha256` (QSM.rs's registry hashes):

    docker build -f models.Dockerfile -t ghcr.io/astewartau/qsm-ci/qsmxt:v14.0.0-models-1 .
    docker build -f models.Dockerfile --build-arg BASE=<any qsmxt image> -t <tag> .   # e.g. a source build

`v14.0.0` is `sha256:2bd6fdc13705662151311267a03c71cb68305417529aa51b02b40d50507a558e`, and `v14.0.0-models-1`
(on it) is `sha256:615d445d66a091dac67feb17e1c8748dd009754e9483deabaefae33f19f5a051` (weights at `e7116c8`;
QSM.rs v0.49.0 left the registry's hashes unchanged). Before them, `v13.4.0` was
`sha256:7c4a9e7f53ca61140cec2b9be37dc0284fe022347c6006af7635a7faa4afe0d7` and `v13.4.0-models-1`
`sha256:7116a0e295d47098f261d67577da1bc57c331d1dae6860c569f7f17a27c01d36` (the same weights; QSM.rs
v0.48.0), `v13.3.0` was
`sha256:2d3e6d3caca5ed43844f09630e14812fc4aae2b28e5272755fc799003ae3b273` and `v13.3.0-models-1`
`sha256:ab2bd93621c70581069b8e24371793c07f1c9b912dfa9c05235f7b66d007e0fe` (the same weights; QSM.rs
v0.47.0), `v12.3.1` was
`sha256:b3b272693740a5eb5b046e3e90d4c8ca191f930da64d5229e69780218d70fcdf` and `v12.3.1-models-1`
`sha256:2953940902c272374f7ff4efd4e2d6e7534e6cc94633efc2b78c1671163024c7` (the same weights; QSM.rs
v0.45.0, as in v12.3.0), `v12.3.0` was
`sha256:38d939b8e6a098ab56a302130d74c3833d44735256b41eafa8f0c7e5b5b609dc` and `v12.3.0-models-1`
`sha256:efee0a0d7f4a48da3edfd0a437a700f2267ed2c8bd87ba68a62575e1c5299c8d` (the same weights; QSM.rs
v0.45.0 left the registry unchanged), `v12.2.0`
`sha256:8e34872865be8f8786b4452f06004857bf7f8a055029de7a030c7df6d7da35cd` and `v12.2.0-models-1`
`sha256:29042176474473222df5982e1701be0ea54093b8291953c2512d054dac2f989d` (the same weights; QSM.rs
v0.44.0's registry changed no file's hash), `v12.1.0`
`sha256:fb2ce810e33b377ed4fdd959ea32e6565c3e74bef92217651608dddb937efafd` and `v12.1.0-models-1`
`sha256:984411644a17600b2dea0582ad290da76b68b74a4ed2ab0077ecc80f67dd4b21` (the same weights; QSM.rs
v0.43.0's registry added only `synthseg-2.0.onnx`, which no submission uses), `v12.0.0` `sha256:c78a9ffb14b54c319cb5fb3409ccf06ac83bb79bf250a0baa2663710255b709e`
and `v12.0.0-models-1` `sha256:3e13833ef127a9f549525ecfbcbd6f2adbb7673c586e5ed554f7cedec64f2ea0` (the same
weights), `v11.0.0` was
`sha256:5a353a43b0a6ceeb2b8ec57422a56770d5e86e1d551e727b72ca5089b2e5277e` and `v11.0.0-models-1`
`sha256:bb72a8130bd087271d21d5efd2a8b0ed6989b6bcbbe0ca24c268eca38a878341` (the same weights), and `v10.0.0-models-2` was
`sha256:3fd27500c18778edc21fd771828573e01c353e4c6147124977293e51256a9053` (weights at `f9a6681`). Published tags are never overwritten: a weight change gets the next `-models-N` tag.
The earlier `v10.0.0-models` (`sha256:4327e61d…`, weights at `acc6f02`) holds the old leaky-ReLU
`qsmnet.onnx` (astewartau/QSM.rs#374); every other file is identical in the two.
