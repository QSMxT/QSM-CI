# Port parity status

Generated 2026-12-07 by `scripts/parity.py status` from `parity/results.json` and `parity/thresholds.yml`; do not edit by hand. How checks run, the two tracks, and what makes a check stale: [docs/parity.md](../docs/parity.md).

## Released: QSMxT v13.0.0

Tested: QSMxT **v13.0.0** (the binary the release ships) with QSM.rs v0.46.0 `13edc2b`.

The latest QSMxT release against each verified original. A release does not change, so it is rerun only for a new release, or when a pair's reference image or settings change. A failure here is that release's result; **not in** means the release has no such command or option yet.

| Pair | Original → port | Dataset | Last check | QSM.rs | Result | NRMSE | Status |
|---|---|---|---|---|---|---|---|
| `qsmart` | `qsmart-matlab` → `qsmart-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `ilsqr` | `ilsqr-sti` → `ilsqr-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47723205306) | v0.46.0 `13edc2b` | ✅ pass | 0.02507% | ✅ current |
|  |  | sim | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47723205306) | v0.46.0 `13edc2b` | ✅ pass | 0.002378% | ✅ current |
| `vsharp` | `vsharp-sti` → `vsharp-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `iharperella` | `iharperella-sti` → `iharperella-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `star` | `star-sti` → `star-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `medi` | `medi-cornell` → `medi-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `toolbox-pipeline-medi-cornell` | `toolbox-pipeline-medi-cornell` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47721751614) | v0.46.0 `13edc2b` | ✅ pass | 0.02439% | ✅ current |
| `toolbox-pipeline-chisep-ilsqr` | `toolbox-pipeline-chisep` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47721751614) | v0.46.0 `13edc2b` | ✅ pass | 0.003285% | ✅ current |
| `toolbox-pipeline-chisep-medi` | `toolbox-pipeline-chisep` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47721751614) | v0.46.0 `13edc2b` | ✅ pass | 0.003285% | ✅ current |
| `toolbox-pipeline-decompose` | `toolbox-pipeline-decompose-qsmci` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47721751614) | v0.46.0 `13edc2b` | ✅ pass | 8.177% | ✅ current |
| `toolbox-pipeline-qsmart` | `toolbox-pipeline-qsmart` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47721751614) | v0.46.0 `13edc2b` | ✅ pass | 8.579% | ✅ current |
| `toolbox-pipeline-sti` | `toolbox-pipeline-sti` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47721751614) | v0.46.0 `13edc2b` | ✅ pass | 0.298% | ✅ current |
| `toolbox-pipeline-ukb` | `toolbox-pipeline-ukb` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47721751614) | v0.46.0 `13edc2b` | ✅ pass | 0.002657% | ✅ current |
| `fit-ppm-complex` | `fit-ppm-complex-cornell` → `fit-ppm-complex-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `amp-pe` | `amp-pe` → `amp-pe-qsmrs` | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `decompose` | `decompose-qsm` → `decompose-qsmrs` | chisep-mc | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `chisep-ilsqr` | `chisep-ilsqr` → `chisep-ilsqr-qsmrs` | chisep-mc | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `chisep-medi` | `chisep-medi` → `chisep-medi-qsmrs` | chisep-mc | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `wavesep` | `wavesep` → `wavesep-qsmrs` | chisep-mc | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `tkd` | `tkd-qsmjl` → `tkd-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `tsvd` | `tsvd-qsmjl` → `tsvd-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `tikhonov` | `tikhonov-qsmjl` → `tikhonov-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `tv` | `tv-qsmjl` → `tv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `nltv` | `nltv-qsmjl` → `nltv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `rts` | `rts-qsmjl` → `rts-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `ismv` | `ismv-qsmjl` → `ismv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `sharp` | `sharp-sepia` → `sharp-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `sharp-qsmjl` | `sharp-qsmjl` → `sharp-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `vsharp-qsmjl` | `vsharp-qsmjl` → `vsharp-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `laplacian` | `laplacian-qsmjl` → `laplacian-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `romeo` | `romeo-romeojl` → `romeo-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `tgv` | `tgv-tgvjl` → `tgv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `xqsm` | `xqsm` → `xqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47723205306) | v0.46.0 `13edc2b` | ✅ pass | 0.001846% | ✅ current |
|  |  | sim | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47723205306) | v0.46.0 `13edc2b` | ✅ pass | 0.001641% | ✅ current |
| `qsmnet` | `qsmnet` → `qsmnet-qsmrs` | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47717440805) | v0.46.0 `13edc2b` | ✅ pass | 0.0001349% | ✅ current |
| `qsmnet-plus` | `qsmnet-plus` → `qsmnet-plus-qsmrs` | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `lpcnn` | `lpcnn` → `lpcnn-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `qsmgan` | `qsmgan` → `qsmgan-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `modl-qsm` | `modl-qsm` → `modl-qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `ir2qsm` | `ir2qsm` → `ir2qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `autoqsm` | `autoqsm` → `autoqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `nextqsm` | `nextqsm` → `nextqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `bfrnet` | `bfrnet` → `bfrnet-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `chisepnet` | `chisepnet` → `chisepnet-qsmrs` | chisep-mc | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `qsmnetme` | `qsmnetme` → `qsmnetme-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `susep-net` | `susep-net` → `susep-net-qsmrs` | chisep-mc | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `hd-bet` | `hd-bet-qsmci` → `hd-bet-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `mindgrab` | `mindgrab` → `mindgrab-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `r2primenet` | `r2primenet` → `r2primenet-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `iqsm` | `iqsm` → `iqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `iqsm-plus` | `iqsm-plus` → `iqsm-plus-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `iqfm` | `iqfm` → `iqfm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `lsqr` | `lsqr` → `lsqr-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `heidi` | `heidi` → `heidi-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `ndi` | `ndi` → `ndi-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `fansi-nltv` | `fansi-nltv` → `fansi-nltv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `fansi-nltgv` | `fansi-nltgv` → `fansi-nltgv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `l1qsm` | `l1qsm` → `l1qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `whqsm` | `whqsm` → `whqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `hdqsm` | `hdqsm` → `hdqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `resharp` | `resharp` → `resharp-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `pdf` | `pdf-cornell` → `pdf-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `lbv` | `lbv-cornell` → `lbv-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
| `tfi` | `tfi-cornell` → `tfi-qsmrs` | s002001-site1-achieva-bridge-run1 | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |
|  |  | sim | never | — | — | — | ⚠️ stale: not run against QSMxT v13.0.0 |

Run the flagged pairs against v13.0.0:

```bash
gh workflow run parity.yml -R QSMxT/QSM-CI -f algorithm=qsmart,vsharp,iharperella,star,medi,fit-ppm-complex,amp-pe,decompose,chisep-ilsqr,chisep-medi,wavesep,tkd,tsvd,tikhonov,tv,nltv,rts,ismv,sharp,sharp-qsmjl,vsharp-qsmjl,laplacian,romeo,tgv,qsmnet-plus,lpcnn,qsmgan,modl-qsm,ir2qsm,autoqsm,nextqsm,bfrnet,chisepnet,qsmnetme,susep-net,hd-bet,mindgrab,r2primenet,iqsm,iqsm-plus,iqfm,lsqr,heidi,ndi,fansi-nltv,fansi-nltgv,l1qsm,whqsm,hdqsm,resharp,pdf,lbv,tfi -f dataset=configured -f qsmxt_release=v13.0.0
```

## Development: QSMxT main × QSM.rs main

Tested: QSMxT main `e76b026` with qsm-core at QSM.rs main `ed45cf2` (2 older build(s) for pairs not rerun since).

A check is **stale** when the reference image changed, QSM.rs `main` changed the port's source files or `Cargo.lock`, QSMxT `main` changed the step's wiring or `Cargo.lock`, the pair's limits changed, or it failed. There is no age limit. A **gap** is a pair whose port does not match its original yet: it is not enabled, and has no limits that would pass it.

| Pair | Original → port | Dataset | Last check | QSM.rs | Result | NRMSE | Status |
|---|---|---|---|---|---|---|---|
| `qsmart` | `qsmart-matlab` → `qsmart-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `ilsqr` | `ilsqr-sti` → `ilsqr-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47723209492) | `ed45cf2` | ✅ pass | 0.02507% | ✅ current |
|  |  | sim | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47723209492) | `ed45cf2` | ✅ pass | 0.002378% | ✅ current |
| `vsharp` | `vsharp-sti` → `vsharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `iharperella` | `iharperella-sti` → `iharperella-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `star` | `star-sti` → `star-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `medi` | `medi-cornell` → `medi-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `toolbox-pipeline-medi-cornell` | `toolbox-pipeline-medi-cornell` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: never checked |
| `toolbox-pipeline-chisep-ilsqr` | `toolbox-pipeline-chisep` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: never checked |
| `toolbox-pipeline-chisep-medi` | `toolbox-pipeline-chisep` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: never checked |
| `toolbox-pipeline-decompose` | `toolbox-pipeline-decompose-qsmci` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | never | — | — | — | ⚠️ stale: never checked |
| `toolbox-pipeline-qsmart` | `toolbox-pipeline-qsmart` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-11-20](https://github.com/QSMxT/QSM-CI/actions/runs/44816285676) | `dff62e2` | ✅ pass | 8.579% | ⚠️ stale: QSM.rs main changed `src/pipeline/config.rs`, `src/pipeline/field_mapping.rs`, `src/pipeline/inversion.rs`, `src/pipeline/masking.rs` … since the checked dff62e2 (14 commits); QSMxT main changed `Cargo.lock`, `crates/qsmxt-engine/src/bids/naming.rs`, `crates/qsmxt-engine/src/bridge/mod.rs`, `crates/qsmxt-engine/src/bridge/stages.rs` … since the checked 7473f09 (72 commits) |
| `toolbox-pipeline-sti` | `toolbox-pipeline-sti` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-11-20](https://github.com/QSMxT/QSM-CI/actions/runs/44816285676) | `dff62e2` | ✅ pass | 0.298% | ⚠️ stale: QSM.rs main changed `src/pipeline/config.rs`, `src/pipeline/field_mapping.rs`, `src/pipeline/inversion.rs`, `src/pipeline/masking.rs` … since the checked dff62e2 (14 commits); QSMxT main changed `Cargo.lock`, `crates/qsmxt-engine/src/bids/naming.rs`, `crates/qsmxt-engine/src/bridge/mod.rs`, `crates/qsmxt-engine/src/bridge/stages.rs` … since the checked 7473f09 (72 commits) |
| `toolbox-pipeline-ukb` | `toolbox-pipeline-ukb` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-11-20](https://github.com/QSMxT/QSM-CI/actions/runs/44816285676) | `dff62e2` | ✅ pass | 0.002657% | ⚠️ stale: QSM.rs main changed `src/pipeline/config.rs`, `src/pipeline/field_mapping.rs`, `src/pipeline/inversion.rs`, `src/pipeline/masking.rs` … since the checked dff62e2 (14 commits); QSMxT main changed `Cargo.lock`, `crates/qsmxt-engine/src/bids/naming.rs`, `crates/qsmxt-engine/src/bridge/mod.rs`, `crates/qsmxt-engine/src/bridge/stages.rs` … since the checked 7473f09 (72 commits) |
| `fit-ppm-complex` | `fit-ppm-complex-cornell` → `fit-ppm-complex-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `amp-pe` | `amp-pe` → `amp-pe-qsmrs` | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `decompose` | `decompose-qsm` → `decompose-qsmrs` | chisep-mc | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `chisep-ilsqr` | `chisep-ilsqr` → `chisep-ilsqr-qsmrs` | chisep-mc | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `chisep-medi` | `chisep-medi` → `chisep-medi-qsmrs` | chisep-mc | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `wavesep` | `wavesep` → `wavesep-qsmrs` | chisep-mc | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `tkd` | `tkd-qsmjl` → `tkd-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `tsvd` | `tsvd-qsmjl` → `tsvd-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `tikhonov` | `tikhonov-qsmjl` → `tikhonov-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `tv` | `tv-qsmjl` → `tv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `nltv` | `nltv-qsmjl` → `nltv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `rts` | `rts-qsmjl` → `rts-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `ismv` | `ismv-qsmjl` → `ismv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `sharp` | `sharp-sepia` → `sharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `sharp-qsmjl` | `sharp-qsmjl` → `sharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `vsharp-qsmjl` | `vsharp-qsmjl` → `vsharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `laplacian` | `laplacian-qsmjl` → `laplacian-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `romeo` | `romeo-romeojl` → `romeo-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `tgv` | `tgv-tgvjl` → `tgv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `xqsm` | `xqsm` → `xqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47723209492) | `ed45cf2` | ✅ pass | 0.001846% | ✅ current |
|  |  | sim | [2026-12-07](https://github.com/QSMxT/QSM-CI/actions/runs/47723209492) | `ed45cf2` | ✅ pass | 0.0008659% | ✅ current |
| `qsmnet` | `qsmnet` → `qsmnet-qsmrs` | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `qsmnet-plus` | `qsmnet-plus` → `qsmnet-plus-qsmrs` | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `lpcnn` | `lpcnn` → `lpcnn-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `qsmgan` | `qsmgan` → `qsmgan-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `modl-qsm` | `modl-qsm` → `modl-qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `ir2qsm` | `ir2qsm` → `ir2qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `autoqsm` | `autoqsm` → `autoqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `nextqsm` | `nextqsm` → `nextqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `bfrnet` | `bfrnet` → `bfrnet-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `chisepnet` | `chisepnet` → `chisepnet-qsmrs` | chisep-mc | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `qsmnetme` | `qsmnetme` → `qsmnetme-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `susep-net` | `susep-net` → `susep-net-qsmrs` | chisep-mc | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `hd-bet` | `hd-bet-qsmci` → `hd-bet-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `mindgrab` | `mindgrab` → `mindgrab-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `r2primenet` | `r2primenet` → `r2primenet-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `iqsm` | `iqsm` → `iqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `iqsm-plus` | `iqsm-plus` → `iqsm-plus-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `iqfm` | `iqfm` → `iqfm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `lsqr` | `lsqr` → `lsqr-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `heidi` | `heidi` → `heidi-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `ndi` | `ndi` → `ndi-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `fansi-nltv` | `fansi-nltv` → `fansi-nltv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `fansi-nltgv` | `fansi-nltgv` → `fansi-nltgv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `l1qsm` | `l1qsm` → `l1qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `whqsm` | `whqsm` → `whqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `hdqsm` | `hdqsm` → `hdqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `resharp` | `resharp` → `resharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `pdf` | `pdf-cornell` → `pdf-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `lbv` | `lbv-cornell` → `lbv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
| `tfi` | `tfi-cornell` → `tfi-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |
|  |  | sim | [2026-12-06](https://github.com/QSMxT/QSM-CI/actions/runs/47714043798) | `13edc2b` | ❌ error | — | ⚠️ stale: the last check ended without a result |

Refresh every stale pair against QSM.rs `main`:

```bash
gh workflow run parity.yml -R QSMxT/QSM-CI -f algorithm=qsmart,vsharp,iharperella,star,medi,toolbox-pipeline-medi-cornell,toolbox-pipeline-chisep-ilsqr,toolbox-pipeline-chisep-medi,toolbox-pipeline-decompose,toolbox-pipeline-qsmart,toolbox-pipeline-sti,toolbox-pipeline-ukb,fit-ppm-complex,amp-pe,decompose,chisep-ilsqr,chisep-medi,wavesep,tkd,tsvd,tikhonov,tv,nltv,rts,ismv,sharp,sharp-qsmjl,vsharp-qsmjl,laplacian,romeo,tgv,qsmnet,qsmnet-plus,lpcnn,qsmgan,modl-qsm,ir2qsm,autoqsm,nextqsm,bfrnet,chisepnet,qsmnetme,susep-net,hd-bet,mindgrab,r2primenet,iqsm,iqsm-plus,iqfm,lsqr,heidi,ndi,fansi-nltv,fansi-nltgv,l1qsm,whqsm,hdqsm,resharp,pdf,lbv,tfi -f dataset=configured -f qsmrs_ref=main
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

| Pair | v13.0.0 | v12.3.1 | v12.3.0 | v12.2.0 | v12.1.0 | v12.0.0 | v11.0.0 | v10.0.0 |
|---|---|---|---|---|---|---|---|---|
| `amp-pe` | — | 0.48 % · v12.3.1 | failing · v12.3.0 | 0.48 % · v12.2.0 | 0.48 % · v12.1.0 | 0.48 % · v12.0.0 | 0.48 % · v11.0.0 | 0.48 % · v10.0.0 |
| `autoqsm` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `bfrnet` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `chisep-ilsqr` | — | < 0.001 % · v12.3.1 | failing · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `chisep-medi` | — | 0.58 % · v12.3.1 | 0.58 % · v12.3.0 | 0.63 % · v12.2.0 | 0.58 % · v12.1.0 | 0.58 % · v12.0.0 | 0.58 % · v11.0.0 | not in v10.0.0 |
| `chisepnet` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `decompose` | — | 4.9 % · v12.3.1 | 4.9 % · v12.3.0 | 4.9 % · v12.2.0 | 4.9 % · v12.1.0 | 4.9 % · v12.0.0 | 4.9 % · v11.0.0 | failing · v10.0.0 · no unwrap_phase |
| `fansi-nltgv` | — | 0.0063 % · v12.3.1 | 0.0063 % · v12.3.0 | 0.0063 % · v12.2.0 | 0.0063 % · v12.1.0 | 0.0063 % · v12.0.0 | 0.0063 % · v11.0.0 | failing · v10.0.0 |
| `fansi-nltv` | — | 0.0069 % · v12.3.1 | 0.0069 % · v12.3.0 | 0.0069 % · v12.2.0 | 0.0069 % · v12.1.0 | 0.0069 % · v12.0.0 | 0.0069 % · v11.0.0 | failing · v10.0.0 |
| `fit-ppm-complex` | — | identical · v12.3.1 | identical · v12.3.0 | identical · v12.2.0 | identical · v12.1.0 | identical · v12.0.0 | identical · v11.0.0 | not in v10.0.0 |
| `hd-bet` | — | pass · v12.3.1 | pass · v12.3.0 | pass · v12.2.0 | pass · v12.1.0 | pass · v12.0.0 | pass · v11.0.0 | pass · v10.0.0 |
| `hdqsm` | — | 0.0015 % · v12.3.1 | 0.0015 % · v12.3.0 | 0.0015 % · v12.2.0 | 0.0015 % · v12.1.0 | 0.0015 % · v12.0.0 | 0.0015 % · v11.0.0 | failing · v10.0.0 |
| `heidi` | — | 0.14 % · v12.3.1 | 0.16 % · v12.3.0 | 0.16 % · v12.2.0 | 0.11 % · v12.1.0 | 0.16 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no denoise_reference_itk |
| `iharperella` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | not in v11.0.0 | failing · v10.0.0 |
| `ilsqr` | 0.025 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 0.026 % · v12.2.0 | 0.026 % · v12.1.0 | 0.026 % · v12.0.0 | 0.017 % · v11.0.0 | failing · v10.0.0 |
| `iqfm` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `iqsm` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `iqsm-plus` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `ir2qsm` | — | 0.0012 % · v12.3.1 | 0.0015 % · v12.3.0 | 0.0015 % · v12.2.0 | 0.0012 % · v12.1.0 | 0.0012 % · v12.0.0 | 0.0011 % · v11.0.0 | 0.0014 % · v10.0.0 |
| `ismv` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no variant |
| `l1qsm` | — | 0.003 % · v12.3.1 | 0.003 % · v12.3.0 | 0.003 % · v12.2.0 | 0.003 % · v12.1.0 | 0.003 % · v12.0.0 | 0.0026 % · v11.0.0 | failing · v10.0.0 |
| `laplacian` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `lbv` | — | 0.0011 % · v12.3.1 | 0.0011 % · v12.3.0 | 0.0018 % · v12.2.0 | 0.0018 % · v12.1.0 | 0.0018 % · v12.0.0 | 0.0018 % · v11.0.0 | failing · v10.0.0 |
| `lpcnn` | — | 0.0091 % · v12.3.1 | 0.0091 % · v12.3.0 | 0.0092 % · v12.2.0 | 0.0092 % · v12.1.0 | 0.0092 % · v12.0.0 | 0.0077 % · v11.0.0 | 0.0078 % · v10.0.0 |
| `lsqr` | — | 0.13 % · v12.3.1 | 0.13 % · v12.3.0 | < 0.001 % · v12.2.0 | 0.089 % · v12.1.0 | 0.089 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `medi` | — | 0.029 % · v12.3.1 | 0.029 % · v12.3.0 | 0.0037 % · v12.2.0 | 0.029 % · v12.1.0 | 0.029 % · v12.0.0 | 0.029 % · v11.0.0 | failing · v10.0.0 |
| `mindgrab` | — | pass · v12.3.1 | pass · v12.3.0 | pass · v12.2.0 | pass · v12.1.0 | pass · v12.0.0 | pass · v11.0.0 | not in v10.0.0 |
| `modl-qsm` | — | 0.014 % · v12.3.1 | failing · v12.3.0 | failing · v12.2.0 | 0.014 % · v12.1.0 | 0.014 % · v12.0.0 | 0.014 % · v11.0.0 | 0.014 % · v10.0.0 |
| `ndi` | — | 0.0011 % · v12.3.1 | 0.0011 % · v12.3.0 | 0.0011 % · v12.2.0 | 0.0011 % · v12.1.0 | 0.0011 % · v12.0.0 | 0.0011 % · v11.0.0 | failing · v10.0.0 |
| `nextqsm` | — | 0.11 % · v12.3.1 | 0.15 % · v12.3.0 | 0.1 % · v12.2.0 | 0.1 % · v12.1.0 | 0.1 % · v12.0.0 | 0.1 % · v11.0.0 | failing · v10.0.0 |
| `nltv` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `pdf` | — | 0.015 % · v12.3.1 | 0.0064 % · v12.3.0 | 0.015 % · v12.2.0 | 0.015 % · v12.1.0 | 0.015 % · v12.0.0 | 0.015 % · v11.0.0 | failing · v10.0.0 |
| `qsmart` | — | 0.78 % · v12.3.1 | 0.78 % · v12.3.0 | 0.79 % · v12.2.0 | 0.79 % · v12.1.0 | 0.78 % · v12.0.0 | 0.78 % · v11.0.0 | failing · v10.0.0 · no reliability, no offset_grid |
| `qsmgan` | — | 0.0056 % · v12.3.1 | 0.0056 % · v12.3.0 | 0.0056 % · v12.2.0 | 0.0048 % · v12.1.0 | 0.0056 % · v12.0.0 | 0.0056 % · v11.0.0 | 0.0056 % · v10.0.0 |
| `qsmnet` | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | failing · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `qsmnet-plus` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `qsmnetme` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `r2primenet` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `resharp` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `romeo` | — | 1.6 % · v12.3.1 | 1.6 % · v12.3.0 | 1.6 % · v12.2.0 | 1.6 % · v12.1.0 | 1.6 % · v12.0.0 | 1.6 % · v11.0.0 | failing · v10.0.0 |
| `rts` | — | failing · v12.3.1 | failing · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `sharp` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `sharp-qsmjl` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no variant |
| `star` | — | 0.0023 % · v12.3.1 | 0.0023 % · v12.3.0 | 0.0023 % · v12.2.0 | 0.0023 % · v12.1.0 | 0.0023 % · v12.0.0 | 0.0023 % · v11.0.0 | not in v10.0.0 |
| `susep-net` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `tfi` | — | failing · v12.3.1 | failing · v12.3.0 | 3.6 % · v12.2.0 | 3.6 % · v12.1.0 | 3.6 % · v12.0.0 | 3.6 % · v11.0.0 | failing · v10.0.0 |
| `tgv` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no reference_divergence, no reference_edge_erosion, no reference_output_box |
| `tikhonov` | — | identical · v12.3.1 | identical · v12.3.0 | identical · v12.2.0 | identical · v12.1.0 | identical · v12.0.0 | identical · v11.0.0 | failing · v10.0.0 |
| `tkd` | — | identical · v12.3.1 | identical · v12.3.0 | identical · v12.2.0 | identical · v12.1.0 | identical · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `toolbox-pipeline-chisep-ilsqr` | 0.0033 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 0.0033 % · v12.2.0 | 0.0033 % · v12.1.0 | 0.0033 % · v12.0.0 | — | — |
| `toolbox-pipeline-chisep-medi` | 0.0033 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 0.0033 % · v12.2.0 | 0.0033 % · v12.1.0 | 0.0033 % · v12.0.0 | — | — |
| `toolbox-pipeline-decompose` | 8.2 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 8.1 % · v12.2.0 | 8.1 % · v12.1.0 | 8.2 % · v12.0.0 | — | — |
| `toolbox-pipeline-medi-cornell` | 0.024 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 0.024 % · v12.2.0 | 0.024 % · v12.1.0 | 0.024 % · v12.0.0 | — | — |
| `toolbox-pipeline-qsmart` | 8.6 % · v13.0.0 | 9 % · v12.3.1 | 9 % · v12.3.0 | 8.6 % · v12.2.0 | 8.6 % · v12.1.0 | 8.6 % · v12.0.0 | — | — |
| `toolbox-pipeline-sti` | 0.3 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 0.3 % · v12.2.0 | 0.3 % · v12.1.0 | 0.3 % · v12.0.0 | — | — |
| `toolbox-pipeline-ukb` | 0.0027 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 0.0027 % · v12.2.0 | 0.0027 % · v12.1.0 | 0.0027 % · v12.0.0 | — | — |
| `tsvd` | — | identical · v12.3.1 | identical · v12.3.0 | identical · v12.2.0 | identical · v12.1.0 | identical · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `tv` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `vsharp` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `vsharp-qsmjl` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no ball, no radius_step |
| `wavesep` | — | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `whqsm` | — | 0.0033 % · v12.3.1 | 0.0033 % · v12.3.0 | 0.0034 % · v12.2.0 | 0.0034 % · v12.1.0 | 0.0034 % · v12.0.0 | 0.0038 % · v11.0.0 | failing · v10.0.0 |
| `xqsm` | 0.0018 % · v13.0.0 | 0.0018 % · v12.3.1 | failing · v12.3.0 | 0.0018 % · v12.2.0 | 0.0018 % · v12.1.0 | 0.0018 % · v12.0.0 | 0.0014 % · v11.0.0 | 0.0016 % · v10.0.0 |
