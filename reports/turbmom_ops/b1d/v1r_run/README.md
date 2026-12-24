# principle-c1r: the scored run of the seven fully rough rows

One run on 2026-12-23 at commit 8596740b, seven parts in one process, no solve held. Published once: [page.md](page.md), [answers.json](answers.json), raw records in `v1r_records/`; run list [v1r_runs.jsonl](../v1r_runs.jsonl). [Audit](../../judge/v1r_audit.md): UPHELD WITH LIMITS.

**Result: 2 of 7 pass, both channel rows; no pipe passes. 32 of 115, final check not run:** 21 of 63 calibration rows, 11 of 52 outside them. First edition of the limits: 29 of 117. All 13 roughness rows are calibration rows of this version; six of them have no form ("cannot run").

| Row | Limit | Error (rule minus measurement) | Predicted | Inside the stated range? |
|---|---|---|---|---|
| pipe, R/k_s 15 | 2% | -8.7% | -7.9, range -13 to -5 | yes |
| pipe, 30.6 | 2% | -8.3% | -7.2, -10 to -5 | yes |
| pipe, 60 | 2% | -7.3% | -6.7, -9 to -4.5 | yes |
| pipe, 126 | 2% | -5.6% | -6.3, -8.5 to -4 | yes |
| pipe, 252 | 2% | -6.7% | -6.0, -8 to -4 | yes |
| channel, Re_tau 750 | 0.80 in U+ | -0.56 | +0.2, -0.15 to +0.5 | **no, opposite sign** |
| channel, Re_tau 1000 | 0.89 | -0.75 | +0.1, -0.2 to +0.45 | **no, opposite sign** |

- The prediction gave all seven verdicts, but the pipe part was not blind, and it **missed** on both channel rows: errors outside the stated range, with the opposite sign. The rule's own numbers came out as predicted (7.42 and 8.15). The references are 0.74 and 0.90 higher than estimated, because the source's one-height fit was used for the benchmark's window (0.54 and 0.73) and the smooth simulations were put too low (0.19 and 0.16).
- S-A passes the same two channel rows, with errors of -0.66 and -0.76. The two passes use 71% and 84% of their limit and would fail at half of it.
- R/k_s 126 fails also with a 0.46% lower centre (-5.1%).
- **The pipe part was not blind** (freeze page). The miss belongs to the combination of B_s = 8.5, the supplied k_s and plane, kappa and the unchanged outer flow; which part is not identified.
- **It isn't progress outside the calibration list,** and no evidence for or against the wall form alone. On the 13 roughness rows S-A passes 6, k-omega 3, SST 3.
