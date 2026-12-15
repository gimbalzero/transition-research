# BL family (34 rows) under the Result 113 reading: Principle against S-A

Data-only diagnostic by a coordinator subagent, 2026-12-15, from committed files at main bf6f354. Not evidence for any law; section 3 extrapolations are screen-grade.

Data only. No solver was run and no rule is proposed. The extra figures in section 3 are arithmetic on committed runs and are **screen-grade**: they are not scored values.

## Sources and how the reading was rebuilt
- Rows: `progress_benchmark.json`, family `bl`, prefixes "ZPG boundary layer (marched" and "APG boundary layer (marched". That gives 9 ZPG rows (marched from Re_theta 677) and 25 APG rows (Bobke et al. 2017 LES, marched from x = 347). The high-Re ZPG rows do not match these prefixes and are not in the family.
- Values: R113 says "R109 S for untouched cells; touched cells by R2.4 + C1-C8".
  - Untouched cells use Result 106's `Vf` and label from `validation/turbmom_r106_verdict.json`. A cell passes only if it is CONVERGED with `Vf` in the band (`new_pass`; R109 S).
  - Touched cells use R113's `Vf'` (`validation/turbmom_r113_rescore.json` "moved" and log section 4): Principle apg m16n:1500, m16n:2100 and m18n:1500/1800/2100/2300; S-A zpg 3626/3969/4061 (all by F1).
  - The rebuild reproduces the log's totals: **Principle 12/34, S-A 19/34**.
- The row quantity is the C_f error in %, so each value is its own signed error. Bands: ZPG ±3% (DNS), APG ±5% (LES).
- Context columns (beta, H = delta*/theta, Re_theta) are the target's own values from `data/apg_bl_dns/bobke2017_<case>.npz` at the station. These are measured values, not model outputs.

## 1. Every BL row

| # | Row (key) | Band (C_f error %) | beta / H / Re_theta (target) | Principle value = signed error | P pass | P label | S-A value = signed error | S-A pass | S-A label | committed P / S-A |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | zpg:1007 | -3..+3 | 0 / - / 1007 | -6.26 | fail | CONVERGED | -7.17 | fail | CONVERGED | -6.3% ✗ / -7.0% ✗ |
| 2 | zpg:1421 | -3..+3 | 0 / - / 1421 | -5.27 | fail | CONVERGED | -4.80 | fail | CONVERGED | -5.3% ✗ / -4.4% ✗ |
| 3 | zpg:2001 | -3..+3 | 0 / - / 2001 | -3.36 | fail | CONVERGED | -2.10 | PASS | CONVERGED | -3.5% ✗ / -1.2%† ✓ |
| 4 | zpg:2537 | -3..+3 | 0 / - / 2537 | -2.09 | PASS | CONVERGED | -0.25 | PASS | CONVERGED | -2.2% ✓ / +1.1%† ✓ |
| 5 | zpg:3032 | -3..+3 | 0 / - / 3032 | -1.40 | PASS | CONVERGED | +0.90 | PASS | CONVERGED | -1.5% ✓ / +2.7%† ✓ |
| 6 | zpg:3274 | -3..+3 | 0 / - / 3274 | -0.81 | PASS | CONVERGED | +1.71 | PASS | CONVERGED | -0.9% ✓ / +3.8%† ✗ |
| 7 | zpg:3626 | -3..+3 | 0 / - / 3626 | -0.62 | PASS | CONVERGED | +1.53 | PASS | F1 re-read (R113) | -0.7% ✓ / +4.6%† ✗ |
| 8 | zpg:3969 | -3..+3 | 0 / - / 3969 | -0.09 | PASS | CONVERGED | +2.23 | PASS | F1 re-read (R113) | -0.2% ✓ / +5.7%† ✗ |
| 9 | zpg:4061 | -3..+3 | 0 / - / 4061 | +0.01 | PASS | CONVERGED | +2.28 | PASS | F1 re-read (R113) | -0.1% ✓ / +6.0%† ✗ |
| 10 | apg:b1n:600 | -5..+5 | 1.06 / 1.612 / 1106 | -15.78 | fail | CONVERGED | -15.81 | fail | CONVERGED | -16.2% ✗ / -16.0% ✗ |
| 11 | apg:b1n:1500 | -5..+5 | 0.96 / 1.584 / 2424 | -8.12 | fail | CONVERGED | -3.46 | PASS | CONVERGED | -8.7% ✗ / -4.3% ✓ |
| 12 | apg:b1n:1800 | -5..+5 | 0.92 / 1.567 / 2761 | -6.52 | fail | CONVERGED | -1.14 | PASS | CONVERGED | -7.1% ✗ / -2.1% ✓ |
| 13 | apg:b1n:2100 | -5..+5 | 0.85 / 1.553 / 3077 | -5.84 | fail | CONVERGED | +0.04 | PASS | CONVERGED | -6.4% ✗ / -0.9% ✓ |
| 14 | apg:b1n:2300 | -5..+5 | 0.66 / 1.541 / 3249 | -5.19 | fail | CONVERGED | +0.96 | PASS | CONVERGED | -5.8% ✗ / +0.0% ✓ |
| 15 | apg:b2n:600 | -5..+5 | 1.58 / 1.649 / 1165 | -18.37 | fail | CONVERGED | -18.93 | fail | CONVERGED | -19.0% ✗ / -19.2% ✗ |
| 16 | apg:b2n:1500 | -5..+5 | 2.07 / 1.703 / 2829 | -7.02 | fail | CONVERGED | -3.52 | PASS | CONVERGED | -8.4%† ✗ / -5.2% ✗ |
| 17 | apg:b2n:1800 | -5..+5 | 2.00 / 1.683 / 3259 | -5.94 | fail | CONVERGED | -1.20 | PASS | CONVERGED | -7.2%† ✗ / -3.1% ✓ |
| 18 | apg:b2n:2100 | -5..+5 | 1.74 / 1.662 / 3647 | -5.93 | fail | CONVERGED | -0.19 | PASS | CONVERGED | -7.2%† ✗ / -2.1% ✓ |
| 19 | apg:b2n:2300 | -5..+5 | 1.08 / 1.638 / 3844 | -4.86 | PASS | CONVERGED | +1.09 | PASS | CONVERGED | -6.1%† ✗ / -0.8% ✓ |
| 20 | apg:m13n:600 | -5..+5 | 1.62 / 1.675 / 1219 | -18.03 | fail | CONVERGED | -18.99 | fail | CONVERGED | -18.8%† ✗ / -19.3% ✗ |
| 21 | apg:m13n:1500 | -5..+5 | 1.09 / 1.608 / 2588 | -7.61 | fail | CONVERGED | -2.34 | PASS | CONVERGED | -8.4% ✗ / -3.5% ✓ |
| 22 | apg:m13n:1800 | -5..+5 | 1.01 / 1.582 / 2922 | -7.31 | fail | CONVERGED | -1.01 | PASS | CONVERGED | -8.1% ✗ / -2.2% ✓ |
| 23 | apg:m13n:2100 | -5..+5 | 0.92 / 1.560 / 3228 | -6.60 | fail | CONVERGED | +0.41 | PASS | CONVERGED | -7.3% ✗ / -0.7% ✓ |
| 24 | apg:m13n:2300 | -5..+5 | 0.76 / 1.545 / 3405 | -7.34 | fail | CONVERGED | +0.02 | PASS | CONVERGED | -7.9% ✗ / -1.1% ✓ |
| 25 | apg:m16n:600 | -5..+5 | 2.26 / 1.707 / 1258 | -20.74 | fail | CONVERGED | -21.91 | fail | CONVERGED | -21.8%† ✗ / -22.4% ✗ |
| 26 | apg:m16n:1500 | -5..+5 | 2.36 / 1.748 / 2987 | -4.60 | PASS | F1 re-read (R113) | -2.00 | fail | NOT CONVERGED GRID-y | -7.8%† ✗ / -4.3% ✓ |
| 27 | apg:m16n:1800 | -5..+5 | 2.10 / 1.711 / 3408 | -5.71 | fail | CONVERGED | -0.26 | fail | NOT CONVERGED GRID-y | -7.4%† ✗ / -2.6% ✓ |
| 28 | apg:m16n:2100 | -5..+5 | 1.71 / 1.675 / 3761 | -4.75 | PASS | F1 re-read (R113) | +0.79 | fail | NOT CONVERGED GRID-y | -7.8% ✗ / -1.5% ✓ |
| 29 | apg:m16n:2300 | -5..+5 | 0.96 / 1.639 / 3934 | -6.96 | fail | CONVERGED | +0.17 | fail | NOT CONVERGED GRID-y | -8.4%† ✗ / -2.0% ✓ |
| 30 | apg:m18n:600 | -5..+5 | 2.28 / 1.698 / 1235 | -20.14 | fail | CONVERGED | -21.06 | fail | CONVERGED | -21.2%† ✗ / -21.5% ✗ |
| 31 | apg:m18n:1500 | -5..+5 | 4.26 / 1.900 / 3261 | -0.85 | PASS | F1 re-read (R113) | -1.73 | fail | NOT CONVERGED GRID-y | -5.1%† ✗ / -5.2% ✗ |
| 32 | apg:m18n:1800 | -5..+5 | 3.55 / 1.863 / 3766 | +0.39 | PASS | F1 re-read (R113) | +1.42 | fail | NOT CONVERGED GRID-y | -4.1%† ✓ / -2.3% ✓ |
| 33 | apg:m18n:2100 | -5..+5 | 2.56 / 1.795 / 4156 | +0.95 | PASS | F1 re-read (R113) | +3.91 | fail | NOT CONVERGED GRID-y | -2.9% ✓ / +0.3% ✓ |
| 34 | apg:m18n:2300 | -5..+5 | 0.93 / 1.717 / 4299 | -5.57 | fail | F1 re-read (R113) | -1.79 | fail | NOT CONVERGED GRID-y | -8.8%† ✗ / -4.9% ✓ |

"committed" is the raw `validation/turbmom_scorecard_k.log` cell, shown for reference only. It is not the R113 reading.

## 2. Principle's 22 failures

| Block | Rows | Principle errors | S-A in the same rows |
|---|---|---|---|
| ZPG, low Re_theta | 1007, 1421, 2001 | −6.26, −5.27, −3.36 | passes 2001 only |
| APG, x = 600 | all 5 cases | −15.8 to −20.7 | fails all 5 (−15.8 to −21.9) |
| APG, x 1500-2300 | b1n ×4, b2n 1500/1800/2100, m13n ×4, m16n 1800/2300, m18n 2300 (14 rows) | −5.19 to −8.12, mean −6.5 | passes 11 |

All 22 errors are **negative**: C_f is under-predicted in every failing row. None of the 22 is a positive miss.

## 3. Groups (the groups overlap; a disjoint split follows)

| Group | Count of P failures | Sign | S-A passes in the group | Notes |
|---|---|---|---|---|
| **APG or FPG** | 19 (all APG; the benchmark has no FPG row) | all − | 11 (b1n 1500-2300, b2n 1500-2100, m13n 1500-2300) | S-A fails the 5 x = 600 rows on value. It fails m16n:1800, m16n:2300 and m18n:2300 only on a GRID-y tag; its Vf there is inside the band (−0.26, +0.17, −1.79). |
| **Reynolds-number trend** (ZPG) | 3 (Re_theta 1007, 1421, 2001) | − | 1 (2001, at −2.10) | P error rises monotonically from −6.26 to +0.01 between 1007 and 4061, about +4.7 points per unit ln Re_theta. The trend flattens above that: the high-Re ZPG rows outside the family read 0.0, +0.6 and +1.2% at 15000-50000, about 0.5 points per unit ln Re. A slope that decays like this looks more like recovery from the Re_theta 677 inflow than like a Re law, but these files cannot separate the two. S-A has the same low-Re deficit (−7.17, −4.80). |
| **C_f against H** | 0 directly testable | − | — | The BL rows score C_f only, and no model H for these 34 rows is committed. Indirect evidence: over the 20 APG cells at x ≥ 1500, P's error correlates with target H (r = +0.80) and with beta (r = +0.78). S-A shows r ≈ +0.1. P's error is worst at low H (b1n and m13n, H 1.54-1.61: −5.2 to −8.1) and vanishes at the highest H (m18n x 1500-2100, H 1.80-1.90: −0.9 to +1.0). Against P's own ZPG error at the same Re_theta, the APG excess is −4.3 to −6.8 points for beta ≈ 1-2 and ≈ 0 for m18n (beta 2.6-4.3). This is non-monotone in beta: about 0 at ZPG, about −5 at mild APG, about 0 at strong APG. It describes the APG x ≥ 1500 block; it is not a separate set of rows. |
| **Relaxation / non-equilibrium history** | 7 core: the 5 x = 600 rows plus m16n:2300 and m18n:2300. 10 if the 3 low-Re ZPG rows nearest the inflow are counted. | all − | 1 (zpg:2001). At m16n:2300 and m18n:2300 S-A's value is in the band but carries a GRID-y tag. | x = 600 lies 253 units after the x = 347 inflow, where beta is still rising (+0.5 to +1.4 over the last 200 units). Every model fails there: P −15.8 to −20.7, S-A −15.8 to −21.9, k-ω −9.5 to −11.7. At x = 2300 beta falls sharply near the domain end (m18n: 2.56 → 0.93; m16n: 1.71 → 0.96). P drops out of the band again there (m18n +0.95 → −5.57), and S-A dips the same way (+3.91 → −1.79). The x ≥ 1500 deficit itself may also be slow recovery from the shared x = 600 deficit: both models start at about −16 to −22%, and by x = 1500 S-A has recovered to −2 to −3.5 while P is at −7 to −8 (except m18n). These files cannot tell this apart from the H/beta reading above. |
| **Stop (*) or grid (†) flags rather than wrong values** | 0 strictly | — | — | All 22 P failures are CONVERGED (or untagged after the F1 re-read), with Vf outside the band. No * appears anywhere in the family. **Soft subset (step-sensitive and near the band): up to 4.** (a) m16n:1800, measured. R113's own F1 runs give −4.70 at dx 0.005 and −4.46 at dx 0.0025, both inside the band. The cell was not re-read because Result 106 labelled it CONVERGED: its R2x shift of 1.85 points sits just under the 2% trigger. (b) b1n:2300, b2n:1800 and b2n:2100, extrapolated (screen-grade). The step sequences on m16n/m18n show that the dx → dx/8 shift is about 1.6-1.8 × the dx → dx/2 shift. Applying that to these cells puts them at about −4.8 to −5.2: borderline. The other 10 APG x ≥ 1500 failures stay at about −5.4 to −7.7 even under that extrapolation. R113 itself says untouched marched cells are not shown to be step-converged. |
| **Rows S-A also fails** | 10 (zpg 1007 and 1421, the 5 x = 600 rows, m16n:1800, m16n:2300, m18n:2300) | P all −; S-A − in its 7 value failures | — | 7 of the 10 are shared value failures (S-A −4.8 to −21.9). In the other 3, S-A fails only on GRID-y with an in-band Vf. |

Disjoint split of the 22: **A** APG x = 600: 5 (S-A passes 0). **B** ZPG low Re: 3 (S-A passes 1). **C** APG x 1500-2300: 14 (S-A passes 11). 5 + 3 + 14 = 22.

## 4. Which single group, if fixed, gains the most rows

**Group C, the persistent C_f under-prediction in APG at x 1500-2300: 14 rows.** Fixing it would take the Principle from 12 to 26 of 34.
- It is the group where S-A shows the deficit is not intrinsic to the benchmark. S-A passes 11 of the 14, all in the mild or moderate cases b1n, b2n and m13n. Its 3 non-passes are tag-only.
- The deficit is about −5 to −7 points, roughly uniform, in the cases with beta ≈ 1-2 and H ≈ 1.54-1.75. It is absent in the strongest case (m18n), so a fix has to remove the deficit at mild APG without moving m18n, where 4 passes are already held.
- Caveat: 1 to 4 of these 14 rows (m16n:1800 measured; b1n:2300, b2n:1800, b2n:2100 extrapolated) sit within the step error of the band edge. Applying the F1 step refinement to them would gain at most those 4. It is not a fix of the other 10.

The other groups gain less:
- Group A (x = 600, 5 rows): every model fails it by 10-22 points, S-A and k-ω included. It is an inflow or history problem shared by all closures, and S-A passes none of it.
- Group B (low-Re ZPG, 3 rows): S-A passes only one of them.
