# Port parity status

Generated 2026-12-02 by `scripts/parity.py status` from `parity/results.json` and `parity/thresholds.yml`; do not edit by hand. How checks run, the two tracks, and what makes a check stale: [docs/parity.md](../docs/parity.md).

## Released: QSMxT v12.3.1

Tested: QSMxT **v12.3.1** (the binary the release ships) with the QSM.rs it pins (not recorded yet: no run against it).

The latest QSMxT release against each verified original. A release does not change, so it is rerun only for a new release, or when a pair's reference image or settings change. A failure here is that release's result; **not in** means the release has no such command or option yet.

| Pair | Original → port | Dataset | Last check | QSM.rs | Result | NRMSE | Status |
|---|---|---|---|---|---|---|---|
| `qsmart` | `qsmart-matlab` → `qsmart-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `ilsqr` | `ilsqr-sti` → `ilsqr-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `vsharp` | `vsharp-sti` → `vsharp-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `iharperella` | `iharperella-sti` → `iharperella-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `star` | `star-sti` → `star-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `medi` | `medi-cornell` → `medi-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `toolbox-pipeline-medi-cornell` | `toolbox-pipeline-medi-cornell` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `toolbox-pipeline-chisep-ilsqr` | `toolbox-pipeline-chisep` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `toolbox-pipeline-chisep-medi` | `toolbox-pipeline-chisep` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `toolbox-pipeline-decompose` | `toolbox-pipeline-decompose-qsmci` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `toolbox-pipeline-qsmart` | `toolbox-pipeline-qsmart` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `toolbox-pipeline-sti` | `toolbox-pipeline-sti` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `toolbox-pipeline-ukb` | `toolbox-pipeline-ukb` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `fit-ppm-complex` | `fit-ppm-complex-cornell` → `fit-ppm-complex-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `amp-pe` | `amp-pe` → `amp-pe-qsmrs` | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `decompose` | `decompose-qsm` → `decompose-qsmrs` | chisep-mc | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `chisep-ilsqr` | `chisep-ilsqr` → `chisep-ilsqr-qsmrs` | chisep-mc | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `chisep-medi` | `chisep-medi` → `chisep-medi-qsmrs` | chisep-mc | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `wavesep` | `wavesep` → `wavesep-qsmrs` | chisep-mc | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `tkd` | `tkd-qsmjl` → `tkd-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `tsvd` | `tsvd-qsmjl` → `tsvd-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `tikhonov` | `tikhonov-qsmjl` → `tikhonov-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `tv` | `tv-qsmjl` → `tv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `nltv` | `nltv-qsmjl` → `nltv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `rts` | `rts-qsmjl` → `rts-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `ismv` | `ismv-qsmjl` → `ismv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `sharp` | `sharp-sepia` → `sharp-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `sharp-qsmjl` | `sharp-qsmjl` → `sharp-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `vsharp-qsmjl` | `vsharp-qsmjl` → `vsharp-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `laplacian` | `laplacian-qsmjl` → `laplacian-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `romeo` | `romeo-romeojl` → `romeo-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `tgv` | `tgv-tgvjl` → `tgv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `xqsm` | `xqsm` → `xqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `qsmnet` | `qsmnet` → `qsmnet-qsmrs` | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `qsmnet-plus` | `qsmnet-plus` → `qsmnet-plus-qsmrs` | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `lpcnn` | `lpcnn` → `lpcnn-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `qsmgan` | `qsmgan` → `qsmgan-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `modl-qsm` | `modl-qsm` → `modl-qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `ir2qsm` | `ir2qsm` → `ir2qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `autoqsm` | `autoqsm` → `autoqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `nextqsm` | `nextqsm` → `nextqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `bfrnet` | `bfrnet` → `bfrnet-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `chisepnet` | `chisepnet` → `chisepnet-qsmrs` | chisep-mc | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `qsmnetme` | `qsmnetme` → `qsmnetme-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `susep-net` | `susep-net` → `susep-net-qsmrs` | chisep-mc | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `hd-bet` | `hd-bet-qsmci` → `hd-bet-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `mindgrab` | `mindgrab` → `mindgrab-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `r2primenet` | `r2primenet` → `r2primenet-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `iqsm` | `iqsm` → `iqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `iqsm-plus` | `iqsm-plus` → `iqsm-plus-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `iqfm` | `iqfm` → `iqfm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `lsqr` | `lsqr` → `lsqr-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `heidi` | `heidi` → `heidi-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `ndi` | `ndi` → `ndi-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `fansi-nltv` | `fansi-nltv` → `fansi-nltv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `fansi-nltgv` | `fansi-nltgv` → `fansi-nltgv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `l1qsm` | `l1qsm` → `l1qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `whqsm` | `whqsm` → `whqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `hdqsm` | `hdqsm` → `hdqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `resharp` | `resharp` → `resharp-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `pdf` | `pdf-cornell` → `pdf-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `lbv` | `lbv-cornell` → `lbv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
| `tfi` | `tfi-cornell` → `tfi-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v12.3.1 |

Run the flagged pairs against v12.3.1:

```bash
gh workflow run parity.yml -R QSMxT/QSM-CI -f algorithm=qsmart,ilsqr,vsharp,iharperella,star,medi,toolbox-pipeline-medi-cornell,toolbox-pipeline-chisep-ilsqr,toolbox-pipeline-chisep-medi,toolbox-pipeline-decompose,toolbox-pipeline-qsmart,toolbox-pipeline-sti,toolbox-pipeline-ukb,fit-ppm-complex,amp-pe,decompose,chisep-ilsqr,chisep-medi,wavesep,tkd,tsvd,tikhonov,tv,nltv,rts,ismv,sharp,sharp-qsmjl,vsharp-qsmjl,laplacian,romeo,tgv,xqsm,qsmnet,qsmnet-plus,lpcnn,qsmgan,modl-qsm,ir2qsm,autoqsm,nextqsm,bfrnet,chisepnet,qsmnetme,susep-net,hd-bet,mindgrab,r2primenet,iqsm,iqsm-plus,iqfm,lsqr,heidi,ndi,fansi-nltv,fansi-nltgv,l1qsm,whqsm,hdqsm,resharp,pdf,lbv,tfi -f dataset=configured -f qsmxt_release=v12.3.1
```

## Development: QSMxT main × QSM.rs main

Tested: QSMxT main `7473f09` with qsm-core at QSM.rs main `dff62e2` (1 older build(s) for pairs not rerun since).

A check is **stale** when the reference image changed, QSM.rs `main` changed the port's source files or `Cargo.lock`, QSMxT `main` changed the step's wiring or `Cargo.lock`, the pair's limits changed, or it failed. There is no age limit. A **gap** is a pair whose port does not match its original yet: it is not enabled, and has no limits that would pass it.

| Pair | Original → port | Dataset | Last check | QSM.rs | Result | NRMSE | Status |
|---|---|---|---|---|---|---|---|
| `qsmart` | `qsmart-matlab` → `qsmart-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.7794% | ⚠️ stale: QSM.rs main changed `src/bgremove/sdf.rs`, `src/fft.rs`, `src/pipeline/config.rs`, `src/pipeline/qsmart.rs` … since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock`, `crates/qsmxt-engine/src/stages/qsmart.rs`, `src/commands/qsmart.rs` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.3834% | ⚠️ stale: QSM.rs main changed `src/bgremove/sdf.rs`, `src/fft.rs`, `src/pipeline/config.rs`, `src/pipeline/qsmart.rs` … since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock`, `crates/qsmxt-engine/src/stages/qsmart.rs`, `src/commands/qsmart.rs` since the checked 7473f09 (28 commits) |
| `ilsqr` | `ilsqr-sti` → `ilsqr-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.02599% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.002378% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `vsharp` | `vsharp-sti` → `vsharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0002207% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0009001% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `iharperella` | `iharperella-sti` → `iharperella-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 3.898e-05% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `star` | `star-sti` → `star-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.002085% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.002332% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `medi` | `medi-cornell` → `medi-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.02066% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs`, `src/utils/multi_echo.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.02896% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs`, `src/utils/multi_echo.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `toolbox-pipeline-medi-cornell` | `toolbox-pipeline-medi-cornell` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: never checked |
| `toolbox-pipeline-chisep-ilsqr` | `toolbox-pipeline-chisep` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: never checked |
| `toolbox-pipeline-chisep-medi` | `toolbox-pipeline-chisep` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: never checked |
| `toolbox-pipeline-decompose` | `toolbox-pipeline-decompose-qsmci` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: never checked |
| `toolbox-pipeline-qsmart` | `toolbox-pipeline-qsmart` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-11-20](https://github.com/QSMxT/QSM-CI/actions/runs/44816285676) | `dff62e2` | ✅ pass | 8.579% | ⚠️ stale: QSM.rs main changed `src/pipeline/config.rs`, `src/pipeline/field_mapping.rs`, `src/pipeline/inversion.rs`, `src/pipeline/masking.rs` … since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock`, `crates/qsmxt-engine/src/bids/naming.rs`, `crates/qsmxt-engine/src/bridge/mod.rs`, `crates/qsmxt-engine/src/bridge/stages.rs` … since the checked 7473f09 (28 commits) |
| `toolbox-pipeline-sti` | `toolbox-pipeline-sti` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-11-20](https://github.com/QSMxT/QSM-CI/actions/runs/44816285676) | `dff62e2` | ✅ pass | 0.298% | ⚠️ stale: QSM.rs main changed `src/pipeline/config.rs`, `src/pipeline/field_mapping.rs`, `src/pipeline/inversion.rs`, `src/pipeline/masking.rs` … since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock`, `crates/qsmxt-engine/src/bids/naming.rs`, `crates/qsmxt-engine/src/bridge/mod.rs`, `crates/qsmxt-engine/src/bridge/stages.rs` … since the checked 7473f09 (28 commits) |
| `toolbox-pipeline-ukb` | `toolbox-pipeline-ukb` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-11-20](https://github.com/QSMxT/QSM-CI/actions/runs/44816285676) | `dff62e2` | ✅ pass | 0.002657% | ⚠️ stale: QSM.rs main changed `src/pipeline/config.rs`, `src/pipeline/field_mapping.rs`, `src/pipeline/inversion.rs`, `src/pipeline/masking.rs` … since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock`, `crates/qsmxt-engine/src/bids/naming.rs`, `crates/qsmxt-engine/src/bridge/mod.rs`, `crates/qsmxt-engine/src/bridge/stages.rs` … since the checked 7473f09 (28 commits) |
| `fit-ppm-complex` | `fit-ppm-complex-cornell` → `fit-ppm-complex-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0% | ⚠️ stale: QSM.rs main changed `src/pipeline/field_mapping.rs`, `src/utils/multi_echo.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0% | ⚠️ stale: QSM.rs main changed `src/pipeline/field_mapping.rs`, `src/utils/multi_echo.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `amp-pe` | `amp-pe` → `amp-pe-qsmrs` | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.4767% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `decompose` | `decompose-qsm` → `decompose-qsmrs` | chisep-mc | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 4.89% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `chisep-ilsqr` | `chisep-ilsqr` → `chisep-ilsqr-qsmrs` | chisep-mc | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 7.442e-08% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `chisep-medi` | `chisep-medi` → `chisep-medi-qsmrs` | chisep-mc | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.5787% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/utils/multi_echo.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `wavesep` | `wavesep` → `wavesep-qsmrs` | chisep-mc | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 2.138e-07% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `tkd` | `tkd-qsmjl` → `tkd-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `tsvd` | `tsvd-qsmjl` → `tsvd-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `tikhonov` | `tikhonov-qsmjl` → `tikhonov-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `tv` | `tv-qsmjl` → `tv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 2.024e-16% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `nltv` | `nltv-qsmjl` → `nltv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 1.798e-15% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 1.944e-10% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `rts` | `rts-qsmjl` → `rts-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 7.812e-10% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 3.932e-10% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `ismv` | `ismv-qsmjl` → `ismv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 2.064e-09% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 6.026e-09% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `sharp` | `sharp-sepia` → `sharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 1.394e-08% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 1.058e-08% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `sharp-qsmjl` | `sharp-qsmjl` → `sharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 6.322e-12% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `vsharp-qsmjl` | `vsharp-qsmjl` → `vsharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 1.133e-11% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 5.205e-12% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `laplacian` | `laplacian-qsmjl` → `laplacian-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-20](https://github.com/QSMxT/QSM-CI/actions/runs/44816285676) | `dff62e2` | ✅ pass | 4.62e-06% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/field_mapping.rs`, `src/utils/multi_echo.rs` since the checked dff62e2 (11 commits); the pair's settings or limits for this dataset changed since; QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-20](https://github.com/QSMxT/QSM-CI/actions/runs/44816285676) | `dff62e2` | ✅ pass | 4.767e-14% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/field_mapping.rs`, `src/utils/multi_echo.rs` since the checked dff62e2 (11 commits); the pair's settings or limits for this dataset changed since; QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `romeo` | `romeo-romeojl` → `romeo-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 1.498% | ⚠️ stale: QSM.rs main changed `src/pipeline/field_mapping.rs`, `src/region_grow.rs`, `src/unwrap/romeo.rs`, `src/utils/multi_echo.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 1.645% | ⚠️ stale: QSM.rs main changed `src/pipeline/field_mapping.rs`, `src/region_grow.rs`, `src/unwrap/romeo.rs`, `src/utils/multi_echo.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `tgv` | `tgv-tgvjl` → `tgv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0006844% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/inversion/tgv.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); the pair's settings or limits for this dataset changed since; QSMxT main changed `Cargo.lock`, `crates/qsmxt-engine/src/stages/inversion.rs` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0003367% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/inversion/tgv.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); the pair's settings or limits for this dataset changed since; QSMxT main changed `Cargo.lock`, `crates/qsmxt-engine/src/stages/inversion.rs` since the checked 7473f09 (28 commits) |
| `xqsm` | `xqsm` → `xqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.001784% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0008659% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `qsmnet` | `qsmnet` → `qsmnet-qsmrs` | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0001346% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `qsmnet-plus` | `qsmnet-plus` → `qsmnet-plus-qsmrs` | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0002079% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `lpcnn` | `lpcnn` → `lpcnn-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.009192% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 3.537e-05% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `qsmgan` | `qsmgan` → `qsmgan-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0001132% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.004818% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `modl-qsm` | `modl-qsm` → `modl-qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ❌ error | — | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); the last check ended without a result; QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.01412% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `ir2qsm` | `ir2qsm` → `ir2qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.001523% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0005049% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `autoqsm` | `autoqsm` → `autoqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0001101% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0001443% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `nextqsm` | `nextqsm` → `nextqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.1019% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.01711% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `bfrnet` | `bfrnet` → `bfrnet-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0001557% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0002169% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `chisepnet` | `chisepnet` → `chisepnet-qsmrs` | chisep-mc | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 4.001e-05% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `qsmnetme` | `qsmnetme` → `qsmnetme-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 9.916e-05% | ⚠️ stale: QSM.rs main changed `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 6.011e-05% | ⚠️ stale: QSM.rs main changed `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `susep-net` | `susep-net` → `susep-net-qsmrs` | chisep-mc | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 2.434e-05% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `hd-bet` | `hd-bet-qsmci` → `hd-bet-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | — | ⚠️ stale: QSM.rs main changed `src/pipeline/masking.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock`, `src/commands/mask.rs` since the checked 7473f09 (28 commits) |
| `mindgrab` | `mindgrab` → `mindgrab-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | — | ⚠️ stale: QSM.rs main changed `src/pipeline/masking.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock`, `src/commands/mask.rs` since the checked 7473f09 (28 commits) |
| `r2primenet` | `r2primenet` → `r2primenet-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-06](https://github.com/QSMxT/QSM-CI/actions/runs/41757738719) | `8a655f4` | ✅ pass (reviewed) | 2.033e-05% | ⚠️ stale: QSM.rs main changed `src/models/memory_calibration.rs`, `src/models/mod.rs`, `src/models/registry.rs`, `src/utils/r2star.rs` since the checked 8a655f4 (61 commits); QSMxT main changed `Cargo.lock` since the checked dc94cf4 (126 commits) |
|  |  | sim | [2026-11-06](https://github.com/QSMxT/QSM-CI/actions/runs/41757738719) | `8a655f4` | ✅ pass (reviewed) | 2.047e-05% | ⚠️ stale: QSM.rs main changed `src/models/memory_calibration.rs`, `src/models/mod.rs`, `src/models/registry.rs`, `src/utils/r2star.rs` since the checked 8a655f4 (61 commits); QSMxT main changed `Cargo.lock` since the checked dc94cf4 (126 commits) |
| `iqsm` | `iqsm` → `iqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0002228% | ⚠️ stale: QSM.rs main changed `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0002708% | ⚠️ stale: QSM.rs main changed `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `iqsm-plus` | `iqsm-plus` → `iqsm-plus-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0001157% | ⚠️ stale: QSM.rs main changed `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0001695% | ⚠️ stale: QSM.rs main changed `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `iqfm` | `iqfm` → `iqfm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0001829% | ⚠️ stale: QSM.rs main changed `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.000216% | ⚠️ stale: QSM.rs main changed `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `lsqr` | `lsqr` → `lsqr-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0004323% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0003931% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `heidi` | `heidi` → `heidi-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0006515% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.1622% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `ndi` | `ndi` → `ndi-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 9.525e-05% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.001103% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `fansi-nltv` | `fansi-nltv` → `fansi-nltv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.003387% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.006892% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `fansi-nltgv` | `fansi-nltgv` → `fansi-nltgv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.003419% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.006343% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `l1qsm` | `l1qsm` → `l1qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.002988% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.002205% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `whqsm` | `whqsm` → `whqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.00337% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/inversion/whqsm.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.001819% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/inversion/whqsm.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `hdqsm` | `hdqsm` → `hdqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0008346% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.001482% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `resharp` | `resharp` → `resharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 3.861e-09% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 1.49e-08% | ⚠️ stale: QSM.rs main changed `src/fft.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `pdf` | `pdf-cornell` → `pdf-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 2.107e-05% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/utils/multi_echo.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.01461% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/utils/multi_echo.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `lbv` | `lbv-cornell` → `lbv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.001839% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 0.0007665% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
| `tfi` | `tfi-cornell` → `tfi-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 1.256% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs`, `src/utils/multi_echo.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |
|  |  | sim | [2026-11-21](https://github.com/QSMxT/QSM-CI/actions/runs/44816299994) | `dff62e2` | ✅ pass | 3.56% | ⚠️ stale: QSM.rs main changed `src/fft.rs`, `src/pipeline/inversion.rs`, `src/utils/multi_echo.rs` since the checked dff62e2 (11 commits); QSMxT main changed `Cargo.lock` since the checked 7473f09 (28 commits) |

Refresh every stale pair against QSM.rs `main`:

```bash
gh workflow run parity.yml -R QSMxT/QSM-CI -f algorithm=qsmart,ilsqr,vsharp,iharperella,star,medi,toolbox-pipeline-medi-cornell,toolbox-pipeline-chisep-ilsqr,toolbox-pipeline-chisep-medi,toolbox-pipeline-decompose,toolbox-pipeline-qsmart,toolbox-pipeline-sti,toolbox-pipeline-ukb,fit-ppm-complex,amp-pe,decompose,chisep-ilsqr,chisep-medi,wavesep,tkd,tsvd,tikhonov,tv,nltv,rts,ismv,sharp,sharp-qsmjl,vsharp-qsmjl,laplacian,romeo,tgv,xqsm,qsmnet,qsmnet-plus,lpcnn,qsmgan,modl-qsm,ir2qsm,autoqsm,nextqsm,bfrnet,chisepnet,qsmnetme,susep-net,hd-bet,mindgrab,r2primenet,iqsm,iqsm-plus,iqfm,lsqr,heidi,ndi,fansi-nltv,fansi-nltgv,l1qsm,whqsm,hdqsm,resharp,pdf,lbv,tfi -f dataset=configured -f qsmrs_ref=main
```

## No original

No original code to check against (QSMxT/QSM-CI#302; tested against ground truth in QSM.rs instead):

| Method | Covers | Note |
|---|---|---|
| `cosmos` | COSMOS (`cosmos`, `cosmos_weighted`) |  |
| `harperella` | HARPERELLA (`harperella`) | not in STI Suite 3.0 (paper-based); iHARPERELLA is paired with STI Suite's |
| `slicewise-unwrap` | slice-wise (2D) unwrapping (`unwrap_slicewise`, `unwrap_slicewise_multi_echo`) | QSM.rs's own wrapper (any unwrapper per slice, plus an inter-echo 2π pass) |
| `robust-fit` | robust echo combination (`multi_echo_robust_fit`) | QSM.rs's own IRLS fit (Tukey/Huber loss, one robust scale over the mask) |
| `motion-correction` | motion correction (`motion`) | QSM.rs's own rigid registration (NCC, Powell, pyramid) and complex-domain resampling |
| `morphology` | erosion / dilation, closing (`erode_mask`, `dilate_mask`, `morphological_close`) | set definitions, no authored algorithm; identical to scipy.ndimage |

## Release history

| Pair | v12.3.0 | v12.2.0 | v12.1.0 | v12.0.0 | v11.0.0 | v10.0.0 |
|---|---|---|---|---|---|---|
| `amp-pe` | failing · v12.3.0 | 0.48 % · v12.2.0 | 0.48 % · v12.1.0 | 0.48 % · v12.0.0 | 0.48 % · v11.0.0 | 0.48 % · v10.0.0 |
| `autoqsm` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `bfrnet` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `chisep-ilsqr` | failing · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `chisep-medi` | 0.58 % · v12.3.0 | 0.63 % · v12.2.0 | 0.58 % · v12.1.0 | 0.58 % · v12.0.0 | 0.58 % · v11.0.0 | not in v10.0.0 |
| `chisepnet` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `decompose` | 4.9 % · v12.3.0 | 4.9 % · v12.2.0 | 4.9 % · v12.1.0 | 4.9 % · v12.0.0 | 4.9 % · v11.0.0 | failing · v10.0.0 · no unwrap_phase |
| `fansi-nltgv` | 0.0063 % · v12.3.0 | 0.0063 % · v12.2.0 | 0.0063 % · v12.1.0 | 0.0063 % · v12.0.0 | 0.0063 % · v11.0.0 | failing · v10.0.0 |
| `fansi-nltv` | 0.0069 % · v12.3.0 | 0.0069 % · v12.2.0 | 0.0069 % · v12.1.0 | 0.0069 % · v12.0.0 | 0.0069 % · v11.0.0 | failing · v10.0.0 |
| `fit-ppm-complex` | identical · v12.3.0 | identical · v12.2.0 | identical · v12.1.0 | identical · v12.0.0 | identical · v11.0.0 | not in v10.0.0 |
| `hd-bet` | pass · v12.3.0 | pass · v12.2.0 | pass · v12.1.0 | pass · v12.0.0 | pass · v11.0.0 | pass · v10.0.0 |
| `hdqsm` | 0.0015 % · v12.3.0 | 0.0015 % · v12.2.0 | 0.0015 % · v12.1.0 | 0.0015 % · v12.0.0 | 0.0015 % · v11.0.0 | failing · v10.0.0 |
| `heidi` | 0.16 % · v12.3.0 | 0.16 % · v12.2.0 | 0.11 % · v12.1.0 | 0.16 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no denoise_reference_itk |
| `iharperella` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | not in v11.0.0 | failing · v10.0.0 |
| `ilsqr` | failing · v12.3.0 | 0.026 % · v12.2.0 | 0.026 % · v12.1.0 | 0.026 % · v12.0.0 | 0.017 % · v11.0.0 | failing · v10.0.0 |
| `iqfm` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `iqsm` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `iqsm-plus` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `ir2qsm` | 0.0015 % · v12.3.0 | 0.0015 % · v12.2.0 | 0.0012 % · v12.1.0 | 0.0012 % · v12.0.0 | 0.0011 % · v11.0.0 | 0.0014 % · v10.0.0 |
| `ismv` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no variant |
| `l1qsm` | 0.003 % · v12.3.0 | 0.003 % · v12.2.0 | 0.003 % · v12.1.0 | 0.003 % · v12.0.0 | 0.0026 % · v11.0.0 | failing · v10.0.0 |
| `laplacian` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `lbv` | 0.0011 % · v12.3.0 | 0.0018 % · v12.2.0 | 0.0018 % · v12.1.0 | 0.0018 % · v12.0.0 | 0.0018 % · v11.0.0 | failing · v10.0.0 |
| `lpcnn` | 0.0091 % · v12.3.0 | 0.0092 % · v12.2.0 | 0.0092 % · v12.1.0 | 0.0092 % · v12.0.0 | 0.0077 % · v11.0.0 | 0.0078 % · v10.0.0 |
| `lsqr` | 0.13 % · v12.3.0 | < 0.001 % · v12.2.0 | 0.089 % · v12.1.0 | 0.089 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `medi` | 0.029 % · v12.3.0 | 0.0037 % · v12.2.0 | 0.029 % · v12.1.0 | 0.029 % · v12.0.0 | 0.029 % · v11.0.0 | failing · v10.0.0 |
| `mindgrab` | pass · v12.3.0 | pass · v12.2.0 | pass · v12.1.0 | pass · v12.0.0 | pass · v11.0.0 | not in v10.0.0 |
| `modl-qsm` | failing · v12.3.0 | failing · v12.2.0 | 0.014 % · v12.1.0 | 0.014 % · v12.0.0 | 0.014 % · v11.0.0 | 0.014 % · v10.0.0 |
| `ndi` | 0.0011 % · v12.3.0 | 0.0011 % · v12.2.0 | 0.0011 % · v12.1.0 | 0.0011 % · v12.0.0 | 0.0011 % · v11.0.0 | failing · v10.0.0 |
| `nextqsm` | 0.15 % · v12.3.0 | 0.1 % · v12.2.0 | 0.1 % · v12.1.0 | 0.1 % · v12.0.0 | 0.1 % · v11.0.0 | failing · v10.0.0 |
| `nltv` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `pdf` | 0.0064 % · v12.3.0 | 0.015 % · v12.2.0 | 0.015 % · v12.1.0 | 0.015 % · v12.0.0 | 0.015 % · v11.0.0 | failing · v10.0.0 |
| `qsmart` | 0.78 % · v12.3.0 | 0.79 % · v12.2.0 | 0.79 % · v12.1.0 | 0.78 % · v12.0.0 | 0.78 % · v11.0.0 | failing · v10.0.0 · no reliability, no offset_grid |
| `qsmgan` | 0.0056 % · v12.3.0 | 0.0056 % · v12.2.0 | 0.0048 % · v12.1.0 | 0.0056 % · v12.0.0 | 0.0056 % · v11.0.0 | 0.0056 % · v10.0.0 |
| `qsmnet` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | failing · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `qsmnet-plus` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `qsmnetme` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `r2primenet` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `resharp` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `romeo` | 1.6 % · v12.3.0 | 1.6 % · v12.2.0 | 1.6 % · v12.1.0 | 1.6 % · v12.0.0 | 1.6 % · v11.0.0 | failing · v10.0.0 |
| `rts` | failing · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `sharp` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `sharp-qsmjl` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no variant |
| `star` | 0.0023 % · v12.3.0 | 0.0023 % · v12.2.0 | 0.0023 % · v12.1.0 | 0.0023 % · v12.0.0 | 0.0023 % · v11.0.0 | not in v10.0.0 |
| `susep-net` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `tfi` | failing · v12.3.0 | 3.6 % · v12.2.0 | 3.6 % · v12.1.0 | 3.6 % · v12.0.0 | 3.6 % · v11.0.0 | failing · v10.0.0 |
| `tgv` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no reference_divergence, no reference_edge_erosion, no reference_output_box |
| `tikhonov` | identical · v12.3.0 | identical · v12.2.0 | identical · v12.1.0 | identical · v12.0.0 | identical · v11.0.0 | failing · v10.0.0 |
| `tkd` | identical · v12.3.0 | identical · v12.2.0 | identical · v12.1.0 | identical · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `toolbox-pipeline-chisep-ilsqr` | failing · v12.3.0 | 0.0033 % · v12.2.0 | 0.0033 % · v12.1.0 | 0.0033 % · v12.0.0 | — | — |
| `toolbox-pipeline-chisep-medi` | failing · v12.3.0 | 0.0033 % · v12.2.0 | 0.0033 % · v12.1.0 | 0.0033 % · v12.0.0 | — | — |
| `toolbox-pipeline-decompose` | failing · v12.3.0 | 8.1 % · v12.2.0 | 8.1 % · v12.1.0 | 8.2 % · v12.0.0 | — | — |
| `toolbox-pipeline-medi-cornell` | failing · v12.3.0 | 0.024 % · v12.2.0 | 0.024 % · v12.1.0 | 0.024 % · v12.0.0 | — | — |
| `toolbox-pipeline-qsmart` | 9 % · v12.3.0 | 8.6 % · v12.2.0 | 8.6 % · v12.1.0 | 8.6 % · v12.0.0 | — | — |
| `toolbox-pipeline-sti` | failing · v12.3.0 | 0.3 % · v12.2.0 | 0.3 % · v12.1.0 | 0.3 % · v12.0.0 | — | — |
| `toolbox-pipeline-ukb` | failing · v12.3.0 | 0.0027 % · v12.2.0 | 0.0027 % · v12.1.0 | 0.0027 % · v12.0.0 | — | — |
| `tsvd` | identical · v12.3.0 | identical · v12.2.0 | identical · v12.1.0 | identical · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `tv` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `vsharp` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `vsharp-qsmjl` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no ball, no radius_step |
| `wavesep` | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `whqsm` | 0.0033 % · v12.3.0 | 0.0034 % · v12.2.0 | 0.0034 % · v12.1.0 | 0.0034 % · v12.0.0 | 0.0038 % · v11.0.0 | failing · v10.0.0 |
| `xqsm` | failing · v12.3.0 | 0.0018 % · v12.2.0 | 0.0018 % · v12.1.0 | 0.0018 % · v12.0.0 | 0.0014 % · v11.0.0 | 0.0016 % · v10.0.0 |
