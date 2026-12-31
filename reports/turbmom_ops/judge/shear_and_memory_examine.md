# Shear and the memory (Solvei), screen-grade. Nothing adjusted towards a mark

## Control: passes only as the paper is printed. Please rule on this
Endless range, A, B (paper: -0.120±0.002, 0.009±0.014):
- Memory held: -0.216, 0.587 (paper -0.21, 0.58; my separate quadrature -0.216, 0.583).
- Memory changed, with the paper's eq. 23 as printed: **-0.1205, 0.011**. Its matrix and source vector (eq. 62) come out within 0.5%.
- With the factor 2 that its Ko = 1.72 needs: **-0.105, -0.066**. This misses by 12% in A.

So I read the paper's published values as using half-strength first-order pressure fading. That is my inference. The program reproduces the paper, so I ran C and report both strengths. If you count this as a failed control, discard what follows.

The bench's endless grid (factor 1000) puts held B 15% off; the control uses 100000.

## C1 / C2 at S t = 2, S = 0.5 (asked 0.44 to 0.76 / 0.12 to 0.28)
T: as the tests define it (with exact linear motion in the triad correlation). OWN: without that term, which none of these equations contains.

| Rule | T held | T changed | OWN held | OWN changed |
|---|---|---|---|---|
| Kaneda, factor 2 | 0.285 / 0.128 | 0.377 / 0.054 | 0.185 / 0.216 | 0.269 / 0.147 |
| Kaneda, as printed | 0.285 / 0.128 | 0.375 / 0.065 | 0.185 / 0.216 | 0.270 / 0.155 |
| seventh form | 0.285 / 0.128 | 0.287 / 0.114 | 0.185 / 0.216 | 0.178 / 0.206 |
| form W | 0.234 / 0.092 | 0.248 / 0.078 | 0.132 / 0.184 | 0.151 / 0.165 |

**C1 fails in every cell. C2, memory changed: fails for all under T, holds for all under OWN.** Grids agree within 2%; twice the time steps and 12 angles move values under 0.001.

## What each rule contains
All have lopsided stirrers. Kaneda and the seventh form make the memory a matrix; in W it stays scalar in the plane across k. Only Kaneda has the shear's own linear action on the memory (-PSP).

## Predictions (written before the runs, read as T)
Kaneda 0.35 / 0.15: C1 0.38, C2 0.05, so C2 was wrong. Seventh 0.3 / 0.13: 0.29 / 0.11. W within 0.03 and 0.02 of held: yes.

## Skewness
Form W's excess over Kaneda (0.668 - 0.609 = 0.059) all comes from the smallest swirls, k eta > 0.4 (0.028 from 0.4 to 0.8, 0.035 above 0.8; larger sizes give -0.004).

## Limits
First order; the present lopsided state is used at every lag, although S t = 2 is not long for the larger swirls; round state held steady.

Files: derivation_shear.md, prediction_shear.md, shear.py, indep.py, wide.py, diag.py, diag2.py, skew.py, conv.py, logs.
