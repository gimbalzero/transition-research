# Discriminator prediction calibration (filled after each judge audit)

| Result | Run | Rival | Predicted (± unc.) | Observed | Inside? |
|---|---|---|---|---|---|
| 99 | R1 | estimate (k fixed) | −7.3/−6.5 (±1) | −7.15/−6.43 | yes |
| 99 | R2 | estimate | −4.1/−3.4 (±1) | −3.83/−3.22 | yes |
| 99 | R3 at 509/989 | estimate ≈ R1 | −7.3/−6.5 (±1) | −8.20/−5.55 | yes (0.9/0.95) |
| 99 | R4 | estimate | −6.5/−5.7 (±1) | −6.60/−5.87 | yes |
| 99 | R1 at 170/258 | estimate | −4.0/−4.3 (±3) | −3.74/−4.13 | yes |
| 99 | R3 at 170/258 | estimate | −17.0/−10.5 (±3) | −27.08/−17.22 | **no** (miss 10.1/6.7; the frozen-k integral on the 0.1-step profile misses the near-wall offset carried through the outer layer) |
| 99 | rival tests | A: R2≈ORA and R2−R1 ≥ 2.4 | predicted "mixed: cap ~9, core ~3" | cap 8.86/8.32, core 3.32/3.21 | yes |

Note (R99): 6 of 7 predictions inside their stated uncertainty. The one miss is a low-Re near-wall construction, where the estimate's coarse 0.1 step in y/h cannot resolve y/h 0.05–0.10 (the discriminator flagged this as NOT CHECKED).
