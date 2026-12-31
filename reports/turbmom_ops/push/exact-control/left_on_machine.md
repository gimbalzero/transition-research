# What is left on the machine of C-exact (Cressida, 2026-12-31)
**Nothing is lost, and nothing public is unpushed.** The first container's disk came along: all files of 26 December are here, and on 28 December the seven end states matched the hashes in the logs.
What stays behind can be made again from the committed program and seeds. The words don't need it: `tracks/` and `validation/turbmom_exact_control_recompute.py` give them in under a second.
None of it is pushed: the files hold the mean flow or the bulk velocity, and most are over 5 MB. No closed file was opened.

## End states and full tracks (`/root/exact/prod`)
`.npz`: swirls, mean flow and track at the end. `_track.npy`: one row a step, with the work of the driving and each draw's energy.

| File | Size, bytes | sha256 of the file | Step, seed | Time on 4 cores |
|---|---|---|---|---|
| E0.npz | 18705266 | `55aa7388c8b0a54a1896c705c3bc1e6b757d45385014be21e2364aa9cc67ad9d` | 0.004, 1 | 15 min |
| E0_track.npy | 5401208 | `ac72f3829608b0aabd971f60add3901a3ba27d495e90404f25e68a2484eb6d95` | 0.004, 1 | 15 min |
| E1.npz | 18705266 | `cd47389f970be45e10e17944f7caa9645de586d7f6dc43c4d5908ac0f69d58fe` | 0.004, 1 | 54 min |
| E1_track.npy | 5401208 | `41564bee15aa79e2324ce5f0f41ebfeca4688075c43e90742119f79335543183` | 0.004, 1 | 54 min |
| E2.npz | 24105266 | `ec12891d0301a7531516732ee85c06bc9dc688ebfbf74de7c57a0053a6222599` | 0.002, 1 | 2 h |
| E2_track.npy | 10801208 | `648797f8fc6d1d403385c2d3e3bc83e44f194d5cf1d1d35ba4782332bd8fcb8d` | 0.002, 1 | 2 h |
| E3.npz | 18705266 | `a4bc70fafc6a417cdada333d1baf0baf65d035c4385c848a3c80d4dee7f438a8` | 0.004, 2 | 1 h |
| E3_track.npy | 5401208 | `ae0a06dd3d07c97d6c2ad48bb0276b89ac028764f5846dbdd25ab6be750a7220` | 0.004, 2 | 1 h |
| ON-E1.npz | 21405266 | `4cd9003f7bd581364173528caa54690cdc81ae680c2f97fcfbc15f9fa3d6ef7b` | 0.004, 1 | E1, then 34 min |
| ON-E1_track.npy | 8101208 | `9983a6318b8b4342188b88cefc53d209bf3b0371f1e4374ccc2b87a7f9276b9c` | 0.004, 1 | E1, then 34 min |
| ON-E2.npz | 29505266 | `141ff34f5ed3078cd29dd5c00fe911754acdb0aeb0823c5c4aae6728fe1df178` | 0.002, 1 | E2, then 66 min |
| ON-E2_track.npy | 16201208 | `2854b76466f247655f44489bb34b0d3946625f799b0c180b479ed8bc8dd73113` | 0.002, 1 | E2, then 66 min |
| ON-E3.npz | 21405266 | `da50c9c29ccac68a632f66feae687dfb148e6b8e3255d138e7e2fd0f161a9ff6` | 0.004, 2 | E3, then 32 min |
| ON-E3_track.npy | 8101208 | `fad6b31582f7015ec2252126eb41b5f263307df0a38cf72ba2970f10c4b64064` | 0.004, 2 | E3, then 32 min |

**To make them again:** `python tools/exact_control_run.py RUN DIR`, with RUN = E0, E1, E2, E3, then ON-E1, ON-E2, ON-E3 in the same DIR outside the repository; program as at 460297a, draws from the seeds. About 6 hours one after the other.
Compare the "end state sha256" printed in `run_logs/`, not the hash of the file: whether the files come out byte for byte the same wasn't tried.

**Same numbers only on a like processor.** The runs were made on an Intel Xeon at 2.30 GHz (AVX-512, OpenBLAS kernel SkylakeX). Elsewhere the same seed can give another, equally good sample ([report](report.md), "What went wrong"). Repeating a small trial (T, 8 draws to t = 1) gave the same hash on the machine of the runs; no production run was repeated.

## The rest, not needed
| What | Where | Remark |
|---|---|---|
| `*_guard.closed`, 7 files of 406 to 693 bytes | `/root/exact/prod` | the row guard's closed answers; unopened. No hash is given: a file this short could be guessed from it. Made again with each run |
| copies of E1, E2, E3 (state and track; E3 with its guard file) | `/root/exact` | the hashes of the states and tracks are those above |
| small trials T, TT, ON-T, with their guard files | `/root/exact/c`, `/root/exact/e` | seconds to a minute; the plan page says what they showed |
| `a.npz`, `b.npz`, `cls.py` | `/root/exact` | the basis on two processor classes, small net; result in the report |
| `COMPARE.out`, `COMPARE30.out`, outputs of the checks | `/root/exact` | the committed logs hold the same |
| `chain.sh` | `/root/exact` | starts the runs one after the other through `tools/run_resumable.sh` |
