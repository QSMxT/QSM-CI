# Port parity status

Generated 2026-12-19 by `scripts/parity.py status` from `parity/results.json` and `parity/thresholds.yml`; do not edit by hand. How checks run, the two tracks, and what makes a check stale: [docs/parity.md](../docs/parity.md).

## Released: QSMxT v13.3.0

Tested: QSMxT **v13.3.0** (the binary the release ships) with QSM.rs v0.47.0 `631f4f0`.

The latest QSMxT release against each verified original. A release does not change, so it is rerun only for a new release, or when a pair's reference image or settings change. A failure here is that release's result; **not in** means the release has no such command or option yet.

| Pair | Original → port | Dataset | Last check | QSM.rs | Result | NRMSE | Status |
|---|---|---|---|---|---|---|---|
| `qsmart` | `qsmart-matlab` → `qsmart-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.7947% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.3588% | ✅ current |
| `ilsqr` | `ilsqr-sti` → `ilsqr-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.02507% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.002378% | ✅ current |
| `vsharp` | `vsharp-sti` → `vsharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0002406% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0009001% | ✅ current |
| `iharperella` | `iharperella-sti` → `iharperella-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 4.27e-05% | ✅ current |
| `star` | `star-sti` → `star-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.002033% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.002332% | ✅ current |
| `medi` | `medi-cornell` → `medi-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0225% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.02896% | ✅ current |
| `toolbox-pipeline-medi-cornell` | `toolbox-pipeline-medi-cornell` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.02439% | ✅ current |
| `toolbox-pipeline-chisep-ilsqr` | `toolbox-pipeline-chisep` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.003285% | ✅ current |
| `toolbox-pipeline-chisep-medi` | `toolbox-pipeline-chisep` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.003285% | ✅ current |
| `toolbox-pipeline-decompose` | `toolbox-pipeline-decompose-qsmci` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 8.177% | ✅ current |
| `toolbox-pipeline-qsmart` | `toolbox-pipeline-qsmart` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 8.579% | ✅ current |
| `toolbox-pipeline-sti` | `toolbox-pipeline-sti` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.298% | ✅ current |
| `toolbox-pipeline-ukb` | `toolbox-pipeline-ukb` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.002657% | ✅ current |
| `fit-ppm-complex` | `fit-ppm-complex-cornell` → `fit-ppm-complex-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0% | ✅ current |
| `amp-pe` | `amp-pe` → `amp-pe-qsmrs` | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.4767% | ✅ current |
| `decompose` | `decompose-qsm` → `decompose-qsmrs` | chisep-mc | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 4.89% | ✅ current |
| `chisep-ilsqr` | `chisep-ilsqr` → `chisep-ilsqr-qsmrs` | chisep-mc | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 7.442e-08% | ✅ current |
| `chisep-medi` | `chisep-medi` → `chisep-medi-qsmrs` | chisep-mc | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ❌ error | — | ⚠️ stale: the run against v13.3.0 ended without a result |
| `wavesep` | `wavesep` → `wavesep-qsmrs` | chisep-mc | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 2.138e-07% | ✅ current |
| `tkd` | `tkd-qsmjl` → `tkd-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0% | ✅ current |
| `tsvd` | `tsvd-qsmjl` → `tsvd-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0% | ✅ current |
| `tikhonov` | `tikhonov-qsmjl` → `tikhonov-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0% | ✅ current |
| `tv` | `tv-qsmjl` → `tv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 2.024e-16% | ✅ current |
| `nltv` | `nltv-qsmjl` → `nltv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 7.299e-15% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 1.944e-10% | ✅ current |
| `rts` | `rts-qsmjl` → `rts-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 3.932e-10% | ✅ current |
| `ismv` | `ismv-qsmjl` → `ismv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 2.687e-09% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 6.026e-09% | ✅ current |
| `sharp` | `sharp-sepia` → `sharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 7.098e-09% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 1.058e-08% | ✅ current |
| `sharp-qsmjl` | `sharp-qsmjl` → `sharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 6.322e-12% | ✅ current |
| `vsharp-qsmjl` | `vsharp-qsmjl` → `vsharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 5.971e-15% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 5.205e-12% | ✅ current |
| `laplacian` | `laplacian-qsmjl` → `laplacian-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 4.62e-06% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 4.767e-14% | ✅ current |
| `romeo` | `romeo-romeojl` → `romeo-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 1.498% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 1.645% | ✅ current |
| `tgv` | `tgv-tgvjl` → `tgv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0002267% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0003668% | ✅ current |
| `xqsm` | `xqsm` → `xqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.002446% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.001641% | ✅ current |
| `qsmnet` | `qsmnet` → `qsmnet-qsmrs` | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0001346% | ✅ current |
| `qsmnet-plus` | `qsmnet-plus` → `qsmnet-plus-qsmrs` | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0002079% | ✅ current |
| `lpcnn` | `lpcnn` → `lpcnn-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.009142% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 3.537e-05% | ✅ current |
| `qsmgan` | `qsmgan` → `qsmgan-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0001073% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.005643% | ✅ current |
| `modl-qsm` | `modl-qsm` → `modl-qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 6.182e-05% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.01412% | ✅ current |
| `ir2qsm` | `ir2qsm` → `ir2qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.001195% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0005049% | ✅ current |
| `autoqsm` | `autoqsm` → `autoqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0001102% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0001443% | ✅ current |
| `nextqsm` | `nextqsm` → `nextqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.1493% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.01711% | ✅ current |
| `bfrnet` | `bfrnet` → `bfrnet-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0001554% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0002169% | ✅ current |
| `chisepnet` | `chisepnet` → `chisepnet-qsmrs` | chisep-mc | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 4.001e-05% | ✅ current |
| `qsmnetme` | `qsmnetme` → `qsmnetme-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 9.876e-05% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 6.011e-05% | ✅ current |
| `susep-net` | `susep-net` → `susep-net-qsmrs` | chisep-mc | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ❌ error | — | ⚠️ stale: the run against v13.3.0 ended without a result |
| `hd-bet` | `hd-bet-qsmci` → `hd-bet-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | — | ✅ current |
| `mindgrab` | `mindgrab` → `mindgrab-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | — | ✅ current |
| `r2primenet` | `r2primenet` → `r2primenet-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 2.033e-05% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 2.047e-05% | ✅ current |
| `iqsm` | `iqsm` → `iqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0002244% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0002789% | ✅ current |
| `iqsm-plus` | `iqsm-plus` → `iqsm-plus-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0001166% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0001549% | ✅ current |
| `iqfm` | `iqfm` → `iqfm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0001829% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.000216% | ✅ current |
| `lsqr` | `lsqr` → `lsqr-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.1148% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.1322% | ✅ current |
| `heidi` | `heidi` → `heidi-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.1403% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0004536% | ✅ current |
| `ndi` | `ndi` → `ndi-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 7.136e-05% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.001103% | ✅ current |
| `fansi-nltv` | `fansi-nltv` → `fansi-nltv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.003329% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.006892% | ✅ current |
| `fansi-nltgv` | `fansi-nltgv` → `fansi-nltgv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.003378% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.006343% | ✅ current |
| `l1qsm` | `l1qsm` → `l1qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.002982% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.002205% | ✅ current |
| `whqsm` | `whqsm` → `whqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.003295% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.001819% | ✅ current |
| `hdqsm` | `hdqsm` → `hdqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0008301% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.001482% | ✅ current |
| `resharp` | `resharp` → `resharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 3.551e-09% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 1.49e-08% | ✅ current |
| `pdf` | `pdf-cornell` → `pdf-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 1.841e-05% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0064% | ✅ current |
| `lbv` | `lbv-cornell` → `lbv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.001138% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 0.0007665% | ✅ current |
| `tfi` | `tfi-cornell` → `tfi-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 7.415% | ✅ current |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50398976402) | v0.47.0 `631f4f0` | ✅ pass | 3.56% | ✅ current |

Run the flagged pairs against v13.3.0:

```bash
gh workflow run parity.yml -R QSMxT/QSM-CI -f algorithm=chisep-medi,susep-net -f dataset=configured -f qsmxt_release=v13.3.0
```

## Development: QSMxT main × QSM.rs main

Tested: QSMxT main `7464df9` with qsm-core at QSM.rs main `631f4f0`.

A check is **stale** when the reference image changed, QSM.rs `main` changed the port's source files or `Cargo.lock`, QSMxT `main` changed the step's wiring or `Cargo.lock`, the pair's limits changed, or it failed. There is no age limit. A **gap** is a pair whose port does not match its original yet: it is not enabled, and has no limits that would pass it.

| Pair | Original → port | Dataset | Last check | QSM.rs | Result | NRMSE | Status |
|---|---|---|---|---|---|---|---|
| `qsmart` | `qsmart-matlab` → `qsmart-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.7947% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.3834% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `ilsqr` | `ilsqr-sti` → `ilsqr-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.02507% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.002378% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `vsharp` | `vsharp-sti` → `vsharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0002406% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0009001% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `iharperella` | `iharperella-sti` → `iharperella-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0002709% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `star` | `star-sti` → `star-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.002033% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.002332% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `medi` | `medi-cornell` → `medi-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.003225% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.02896% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `toolbox-pipeline-medi-cornell` | `toolbox-pipeline-medi-cornell` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.02439% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `toolbox-pipeline-chisep-ilsqr` | `toolbox-pipeline-chisep` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.003285% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `toolbox-pipeline-chisep-medi` | `toolbox-pipeline-chisep` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.003285% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `toolbox-pipeline-decompose` | `toolbox-pipeline-decompose-qsmci` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 8.177% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `toolbox-pipeline-qsmart` | `toolbox-pipeline-qsmart` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 8.579% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `toolbox-pipeline-sti` | `toolbox-pipeline-sti` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.298% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `toolbox-pipeline-ukb` | `toolbox-pipeline-ukb` → `toolbox-pipeline-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.002657% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `fit-ppm-complex` | `fit-ppm-complex-cornell` → `fit-ppm-complex-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `amp-pe` | `amp-pe` → `amp-pe-qsmrs` | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.4767% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `decompose` | `decompose-qsm` → `decompose-qsmrs` | chisep-mc | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 4.89% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `chisep-ilsqr` | `chisep-ilsqr` → `chisep-ilsqr-qsmrs` | chisep-mc | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 8.808e-09% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `chisep-medi` | `chisep-medi` → `chisep-medi-qsmrs` | chisep-mc | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.6334% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `wavesep` | `wavesep` → `wavesep-qsmrs` | chisep-mc | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 2.138e-07% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `tkd` | `tkd-qsmjl` → `tkd-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `tsvd` | `tsvd-qsmjl` → `tsvd-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `tikhonov` | `tikhonov-qsmjl` → `tikhonov-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `tv` | `tv-qsmjl` → `tv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 2.024e-16% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `nltv` | `nltv-qsmjl` → `nltv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 7.299e-15% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 1.944e-10% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `rts` | `rts-qsmjl` → `rts-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 3.932e-10% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `ismv` | `ismv-qsmjl` → `ismv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 2.687e-09% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 6.026e-09% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `sharp` | `sharp-sepia` → `sharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 7.098e-09% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 1.058e-08% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `sharp-qsmjl` | `sharp-qsmjl` → `sharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 6.322e-12% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `vsharp-qsmjl` | `vsharp-qsmjl` → `vsharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 5.971e-15% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 5.205e-12% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `laplacian` | `laplacian-qsmjl` → `laplacian-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 4.62e-06% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 4.767e-14% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `romeo` | `romeo-romeojl` → `romeo-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 1.498% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 1.645% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `tgv` | `tgv-tgvjl` → `tgv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0005495% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0003669% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `xqsm` | `xqsm` → `xqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.001846% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0008659% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `qsmnet` | `qsmnet` → `qsmnet-qsmrs` | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0001349% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `qsmnet-plus` | `qsmnet-plus` → `qsmnet-plus-qsmrs` | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0002079% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `lpcnn` | `lpcnn` → `lpcnn-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.009142% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 3.92e-05% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `qsmgan` | `qsmgan` → `qsmgan-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0001073% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.004818% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `modl-qsm` | `modl-qsm` → `modl-qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 6.164e-05% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.01412% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `ir2qsm` | `ir2qsm` → `ir2qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.001195% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0007882% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `autoqsm` | `autoqsm` → `autoqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0001124% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0001443% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `nextqsm` | `nextqsm` → `nextqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.1493% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.01823% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `bfrnet` | `bfrnet` → `bfrnet-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0001554% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0002169% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `chisepnet` | `chisepnet` → `chisepnet-qsmrs` | chisep-mc | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 4.001e-05% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `qsmnetme` | `qsmnetme` → `qsmnetme-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 9.876e-05% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 6.011e-05% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `susep-net` | `susep-net` → `susep-net-qsmrs` | chisep-mc | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 2.434e-05% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `hd-bet` | `hd-bet-qsmci` → `hd-bet-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | — | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `mindgrab` | `mindgrab` → `mindgrab-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | — | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `r2primenet` | `r2primenet` → `r2primenet-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 2.033e-05% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 2.047e-05% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `iqsm` | `iqsm` → `iqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0002244% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0002789% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `iqsm-plus` | `iqsm-plus` → `iqsm-plus-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.00012% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0001491% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `iqfm` | `iqfm` → `iqfm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0001829% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.000216% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `lsqr` | `lsqr` → `lsqr-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.1148% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0003931% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `heidi` | `heidi` → `heidi-qsmrs` | s005001-site5-prisma-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.1403% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.1622% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `ndi` | `ndi` → `ndi-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 7.136e-05% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.001103% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `fansi-nltv` | `fansi-nltv` → `fansi-nltv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.003329% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.006892% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `fansi-nltgv` | `fansi-nltgv` → `fansi-nltgv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.003378% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.006343% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `l1qsm` | `l1qsm` → `l1qsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.002982% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.002205% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `whqsm` | `whqsm` → `whqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.003295% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.001819% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `hdqsm` | `hdqsm` → `hdqsm-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50330786047) | `631f4f0` | ✅ pass | 0.0008301% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50330786047) | `631f4f0` | ✅ pass | 0.001482% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `resharp` | `resharp` → `resharp-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 3.551e-09% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 1.595e-08% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `pdf` | `pdf-cornell` → `pdf-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 1.841e-05% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.01461% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `lbv` | `lbv-cornell` → `lbv-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.001138% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 0.0007665% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
| `tfi` | `tfi-cornell` → `tfi-qsmrs` | s002001-site1-achieva-bridge-run1 | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 7.472% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |
|  |  | sim | [2026-12-18](https://github.com/QSMxT/QSM-CI/actions/runs/50329392241) | `631f4f0` | ✅ pass | 3.606% | ⚠️ stale: QSMxT main changed `Cargo.lock` since the checked 7464df9 (1 commits) |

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

| Pair | v13.3.0 | v13.2.0 | v13.1.0 | v13.0.0 | v12.3.1 | v12.3.0 | v12.2.0 | v12.1.0 | v12.0.0 | v11.0.0 | v10.0.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `amp-pe` | 0.48 % · v13.3.0 | 0.48 % · v13.2.0 | 0.48 % · v13.1.0 | 0.48 % · v13.0.0 | 0.48 % · v12.3.1 | failing · v12.3.0 | 0.48 % · v12.2.0 | 0.48 % · v12.1.0 | 0.48 % · v12.0.0 | 0.48 % · v11.0.0 | 0.48 % · v10.0.0 |
| `autoqsm` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `bfrnet` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `chisep-ilsqr` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | failing · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `chisep-medi` | failing · v13.3.0 | 0.58 % · v13.2.0 | 0.58 % · v13.1.0 | 0.63 % · v13.0.0 | 0.58 % · v12.3.1 | 0.58 % · v12.3.0 | 0.63 % · v12.2.0 | 0.58 % · v12.1.0 | 0.58 % · v12.0.0 | 0.58 % · v11.0.0 | not in v10.0.0 |
| `chisepnet` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `decompose` | 4.9 % · v13.3.0 | 4.9 % · v13.2.0 | 4.9 % · v13.1.0 | 4.9 % · v13.0.0 | 4.9 % · v12.3.1 | 4.9 % · v12.3.0 | 4.9 % · v12.2.0 | 4.9 % · v12.1.0 | 4.9 % · v12.0.0 | 4.9 % · v11.0.0 | failing · v10.0.0 · no unwrap_phase |
| `fansi-nltgv` | 0.0063 % · v13.3.0 | 0.0063 % · v13.2.0 | 0.0063 % · v13.1.0 | 0.0063 % · v13.0.0 | 0.0063 % · v12.3.1 | 0.0063 % · v12.3.0 | 0.0063 % · v12.2.0 | 0.0063 % · v12.1.0 | 0.0063 % · v12.0.0 | 0.0063 % · v11.0.0 | failing · v10.0.0 |
| `fansi-nltv` | 0.0069 % · v13.3.0 | 0.0069 % · v13.2.0 | 0.0069 % · v13.1.0 | 0.0069 % · v13.0.0 | 0.0069 % · v12.3.1 | 0.0069 % · v12.3.0 | 0.0069 % · v12.2.0 | 0.0069 % · v12.1.0 | 0.0069 % · v12.0.0 | 0.0069 % · v11.0.0 | failing · v10.0.0 |
| `fit-ppm-complex` | identical · v13.3.0 | identical · v13.2.0 | identical · v13.1.0 | identical · v13.0.0 | identical · v12.3.1 | identical · v12.3.0 | identical · v12.2.0 | identical · v12.1.0 | identical · v12.0.0 | identical · v11.0.0 | not in v10.0.0 |
| `hd-bet` | pass · v13.3.0 | pass · v13.2.0 | pass · v13.1.0 | pass · v13.0.0 | pass · v12.3.1 | pass · v12.3.0 | pass · v12.2.0 | pass · v12.1.0 | pass · v12.0.0 | pass · v11.0.0 | pass · v10.0.0 |
| `hdqsm` | 0.0015 % · v13.3.0 | 0.0015 % · v13.2.0 | 0.0015 % · v13.1.0 | 0.0015 % · v13.0.0 | 0.0015 % · v12.3.1 | 0.0015 % · v12.3.0 | 0.0015 % · v12.2.0 | 0.0015 % · v12.1.0 | 0.0015 % · v12.0.0 | 0.0015 % · v11.0.0 | failing · v10.0.0 |
| `heidi` | 0.14 % · v13.3.0 | 0.14 % · v13.2.0 | 0.16 % · v13.1.0 | 0.16 % · v13.0.0 | 0.14 % · v12.3.1 | 0.16 % · v12.3.0 | 0.16 % · v12.2.0 | 0.11 % · v12.1.0 | 0.16 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no denoise_reference_itk |
| `iharperella` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | not in v11.0.0 | failing · v10.0.0 |
| `ilsqr` | 0.025 % · v13.3.0 | 0.025 % · v13.2.0 | 0.025 % · v13.1.0 | 0.025 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 0.026 % · v12.2.0 | 0.026 % · v12.1.0 | 0.026 % · v12.0.0 | 0.017 % · v11.0.0 | failing · v10.0.0 |
| `iqfm` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `iqsm` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `iqsm-plus` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `ir2qsm` | 0.0012 % · v13.3.0 | 0.0012 % · v13.2.0 | 0.0012 % · v13.1.0 | 0.0015 % · v13.0.0 | 0.0012 % · v12.3.1 | 0.0015 % · v12.3.0 | 0.0015 % · v12.2.0 | 0.0012 % · v12.1.0 | 0.0012 % · v12.0.0 | 0.0011 % · v11.0.0 | 0.0014 % · v10.0.0 |
| `ismv` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no variant |
| `l1qsm` | 0.003 % · v13.3.0 | 0.003 % · v13.2.0 | 0.003 % · v13.1.0 | 0.003 % · v13.0.0 | 0.003 % · v12.3.1 | 0.003 % · v12.3.0 | 0.003 % · v12.2.0 | 0.003 % · v12.1.0 | 0.003 % · v12.0.0 | 0.0026 % · v11.0.0 | failing · v10.0.0 |
| `laplacian` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `lbv` | 0.0011 % · v13.3.0 | 0.0011 % · v13.2.0 | 0.0011 % · v13.1.0 | 0.0011 % · v13.0.0 | 0.0011 % · v12.3.1 | 0.0011 % · v12.3.0 | 0.0018 % · v12.2.0 | 0.0018 % · v12.1.0 | 0.0018 % · v12.0.0 | 0.0018 % · v11.0.0 | failing · v10.0.0 |
| `lpcnn` | 0.0091 % · v13.3.0 | 0.0091 % · v13.2.0 | 0.0091 % · v13.1.0 | 0.0091 % · v13.0.0 | 0.0091 % · v12.3.1 | 0.0091 % · v12.3.0 | 0.0092 % · v12.2.0 | 0.0092 % · v12.1.0 | 0.0092 % · v12.0.0 | 0.0077 % · v11.0.0 | 0.0078 % · v10.0.0 |
| `lsqr` | 0.13 % · v13.3.0 | failing · v13.2.0 | 0.13 % · v13.1.0 | 0.11 % · v13.0.0 | 0.13 % · v12.3.1 | 0.13 % · v12.3.0 | < 0.001 % · v12.2.0 | 0.089 % · v12.1.0 | 0.089 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `medi` | 0.029 % · v13.3.0 | 0.029 % · v13.2.0 | 0.022 % · v13.1.0 | 0.029 % · v13.0.0 | 0.029 % · v12.3.1 | 0.029 % · v12.3.0 | 0.0037 % · v12.2.0 | 0.029 % · v12.1.0 | 0.029 % · v12.0.0 | 0.029 % · v11.0.0 | failing · v10.0.0 |
| `mindgrab` | pass · v13.3.0 | pass · v13.2.0 | pass · v13.1.0 | pass · v13.0.0 | pass · v12.3.1 | pass · v12.3.0 | pass · v12.2.0 | pass · v12.1.0 | pass · v12.0.0 | pass · v11.0.0 | not in v10.0.0 |
| `modl-qsm` | 0.014 % · v13.3.0 | 0.014 % · v13.2.0 | 0.014 % · v13.1.0 | 0.014 % · v13.0.0 | 0.014 % · v12.3.1 | failing · v12.3.0 | failing · v12.2.0 | 0.014 % · v12.1.0 | 0.014 % · v12.0.0 | 0.014 % · v11.0.0 | 0.014 % · v10.0.0 |
| `ndi` | 0.0011 % · v13.3.0 | 0.0011 % · v13.2.0 | 0.0011 % · v13.1.0 | 0.0011 % · v13.0.0 | 0.0011 % · v12.3.1 | 0.0011 % · v12.3.0 | 0.0011 % · v12.2.0 | 0.0011 % · v12.1.0 | 0.0011 % · v12.0.0 | 0.0011 % · v11.0.0 | failing · v10.0.0 |
| `nextqsm` | 0.15 % · v13.3.0 | 0.15 % · v13.2.0 | 0.11 % · v13.1.0 | 0.11 % · v13.0.0 | 0.11 % · v12.3.1 | 0.15 % · v12.3.0 | 0.1 % · v12.2.0 | 0.1 % · v12.1.0 | 0.1 % · v12.0.0 | 0.1 % · v11.0.0 | failing · v10.0.0 |
| `nltv` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `pdf` | 0.0064 % · v13.3.0 | 0.015 % · v13.2.0 | 0.015 % · v13.1.0 | 0.015 % · v13.0.0 | 0.015 % · v12.3.1 | 0.0064 % · v12.3.0 | 0.015 % · v12.2.0 | 0.015 % · v12.1.0 | 0.015 % · v12.0.0 | 0.015 % · v11.0.0 | failing · v10.0.0 |
| `qsmart` | 0.79 % · v13.3.0 | 0.78 % · v13.2.0 | 0.79 % · v13.1.0 | 0.79 % · v13.0.0 | 0.78 % · v12.3.1 | 0.78 % · v12.3.0 | 0.79 % · v12.2.0 | 0.79 % · v12.1.0 | 0.78 % · v12.0.0 | 0.78 % · v11.0.0 | failing · v10.0.0 · no reliability, no offset_grid |
| `qsmgan` | 0.0056 % · v13.3.0 | 0.0048 % · v13.2.0 | 0.0048 % · v13.1.0 | 0.0048 % · v13.0.0 | 0.0056 % · v12.3.1 | 0.0056 % · v12.3.0 | 0.0056 % · v12.2.0 | 0.0048 % · v12.1.0 | 0.0056 % · v12.0.0 | 0.0056 % · v11.0.0 | 0.0056 % · v10.0.0 |
| `qsmnet` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | failing · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `qsmnet-plus` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | failing · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `qsmnetme` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `r2primenet` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | not in v10.0.0 |
| `resharp` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `romeo` | 1.6 % · v13.3.0 | 1.6 % · v13.2.0 | 1.6 % · v13.1.0 | 1.6 % · v13.0.0 | 1.6 % · v12.3.1 | 1.6 % · v12.3.0 | 1.6 % · v12.2.0 | 1.6 % · v12.1.0 | 1.6 % · v12.0.0 | 1.6 % · v11.0.0 | failing · v10.0.0 |
| `rts` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | failing · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `sharp` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `sharp-qsmjl` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no variant |
| `star` | 0.0023 % · v13.3.0 | 0.0023 % · v13.2.0 | 0.0023 % · v13.1.0 | 0.0023 % · v13.0.0 | 0.0023 % · v12.3.1 | 0.0023 % · v12.3.0 | 0.0023 % · v12.2.0 | 0.0023 % · v12.1.0 | 0.0023 % · v12.0.0 | 0.0023 % · v11.0.0 | not in v10.0.0 |
| `susep-net` | failing · v13.3.0 | < 0.001 % · v13.2.0 | failing · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | < 0.001 % · v10.0.0 |
| `tfi` | 7.4 % · v13.3.0 | 7.4 % · v13.2.0 | 7.4 % · v13.1.0 | 7.4 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 3.6 % · v12.2.0 | 3.6 % · v12.1.0 | 3.6 % · v12.0.0 | 3.6 % · v11.0.0 | failing · v10.0.0 |
| `tgv` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no reference_divergence, no reference_edge_erosion, no reference_output_box |
| `tikhonov` | identical · v13.3.0 | identical · v13.2.0 | identical · v13.1.0 | identical · v13.0.0 | identical · v12.3.1 | identical · v12.3.0 | identical · v12.2.0 | identical · v12.1.0 | identical · v12.0.0 | identical · v11.0.0 | failing · v10.0.0 |
| `tkd` | identical · v13.3.0 | identical · v13.2.0 | identical · v13.1.0 | identical · v13.0.0 | identical · v12.3.1 | identical · v12.3.0 | identical · v12.2.0 | identical · v12.1.0 | identical · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `toolbox-pipeline-chisep-ilsqr` | 0.0033 % · v13.3.0 | 0.0033 % · v13.2.0 | 0.0033 % · v13.1.0 | 0.0033 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 0.0033 % · v12.2.0 | 0.0033 % · v12.1.0 | 0.0033 % · v12.0.0 | — | — |
| `toolbox-pipeline-chisep-medi` | 0.0033 % · v13.3.0 | 0.0033 % · v13.2.0 | 0.0033 % · v13.1.0 | 0.0033 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 0.0033 % · v12.2.0 | 0.0033 % · v12.1.0 | 0.0033 % · v12.0.0 | — | — |
| `toolbox-pipeline-decompose` | 8.2 % · v13.3.0 | 8.2 % · v13.2.0 | 8.2 % · v13.1.0 | 8.1 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 8.1 % · v12.2.0 | 8.1 % · v12.1.0 | 8.2 % · v12.0.0 | — | — |
| `toolbox-pipeline-medi-cornell` | 0.024 % · v13.3.0 | 0.0032 % · v13.2.0 | 0.0032 % · v13.1.0 | 0.024 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 0.024 % · v12.2.0 | 0.024 % · v12.1.0 | 0.024 % · v12.0.0 | — | — |
| `toolbox-pipeline-qsmart` | 8.6 % · v13.3.0 | failing · v13.2.0 | 8.6 % · v13.1.0 | 8.6 % · v13.0.0 | 9 % · v12.3.1 | 9 % · v12.3.0 | 8.6 % · v12.2.0 | 8.6 % · v12.1.0 | 8.6 % · v12.0.0 | — | — |
| `toolbox-pipeline-sti` | 0.3 % · v13.3.0 | 0.3 % · v13.2.0 | 0.3 % · v13.1.0 | 0.3 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 0.3 % · v12.2.0 | 0.3 % · v12.1.0 | 0.3 % · v12.0.0 | — | — |
| `toolbox-pipeline-ukb` | 0.0027 % · v13.3.0 | 0.0027 % · v13.2.0 | 0.0027 % · v13.1.0 | 0.0027 % · v13.0.0 | failing · v12.3.1 | failing · v12.3.0 | 0.0027 % · v12.2.0 | 0.0027 % · v12.1.0 | 0.0027 % · v12.0.0 | — | — |
| `tsvd` | identical · v13.3.0 | identical · v13.2.0 | identical · v13.1.0 | identical · v13.0.0 | identical · v12.3.1 | identical · v12.3.0 | identical · v12.2.0 | identical · v12.1.0 | identical · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `tv` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `vsharp` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `vsharp-qsmjl` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 · no ball, no radius_step |
| `wavesep` | < 0.001 % · v13.3.0 | < 0.001 % · v13.2.0 | < 0.001 % · v13.1.0 | < 0.001 % · v13.0.0 | < 0.001 % · v12.3.1 | < 0.001 % · v12.3.0 | < 0.001 % · v12.2.0 | < 0.001 % · v12.1.0 | < 0.001 % · v12.0.0 | < 0.001 % · v11.0.0 | failing · v10.0.0 |
| `whqsm` | 0.0033 % · v13.3.0 | 0.0033 % · v13.2.0 | 0.0033 % · v13.1.0 | 0.0033 % · v13.0.0 | 0.0033 % · v12.3.1 | 0.0033 % · v12.3.0 | 0.0034 % · v12.2.0 | 0.0034 % · v12.1.0 | 0.0034 % · v12.0.0 | 0.0038 % · v11.0.0 | failing · v10.0.0 |
| `xqsm` | 0.0024 % · v13.3.0 | 0.0018 % · v13.2.0 | 0.0024 % · v13.1.0 | 0.0024 % · v13.0.0 | 0.0018 % · v12.3.1 | failing · v12.3.0 | 0.0018 % · v12.2.0 | 0.0018 % · v12.1.0 | 0.0018 % · v12.0.0 | 0.0014 % · v11.0.0 | 0.0016 % · v10.0.0 |
