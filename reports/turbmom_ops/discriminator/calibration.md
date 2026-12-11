# Discriminator prediction calibration (filled after each judge audit)

| Result | Run | Rival | Predicted (± unc.) | Observed | Inside? |
|---|---|---|---|---|---|
| 99 | R1 | estimate (k fixed) | −7.3/−6.5 (±1) | −7.15/−6.43 | yes |
| 99 | R2 | estimate | −4.1/−3.4 (±1) | −3.83/−3.22 | yes |
| 99 | R3 at 509/989 | R3 ≈ R1 (±1) | R3 − R1 within ±1 | −8.21/−5.56; R3 − R1 −1.05/+0.88 | no at 509 (−1.05), yes at 989 |
| 99 | R4 | estimate | −6.5/−5.7 (±1) | −6.60/−5.87 | yes |
| 99 | R1 at 170/258 | estimate | −4.0/−4.3 (±3) | −3.74/−4.13 | yes |
| 99 | R3 at 170/258 | estimate | −17.0/−10.5 (±3) | −27.08/−17.22 | **no** (miss 10.1/6.7; cause unverified: the design text's R3 ("2.86y beyond, no cap") may differ from the frozen continuous-offset form, or the 0.1-step estimate missed y/h 0.05–0.10) |
| 99 | rival tests | A: R2≈ORA and R2−R1 ≥ 2.4 | predicted "mixed: cap ~9, core ~3" | cap 8.86/8.32, core 3.32/3.21 | yes |

Note (R99, corrected after the audit): 5 of 7 rows inside the stated uncertainty. Both misses are R3 (near-wall-only). Lesson for DESIGN: write each run as a formula, not in words, so that the estimate and the frozen run are the same construction.
