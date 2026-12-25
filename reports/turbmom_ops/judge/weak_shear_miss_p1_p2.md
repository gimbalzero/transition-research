# P1 and P2 (Solvei), screen-grade. Design 9fba775 with the change at d854079. Eighth form, no cap

## Frozen reading
Sigma = C1 + C2 moves from 0.378 by **+0.06 in P1 and +0.03 in P2**, both under 0.15. The page's words: "If neither, the cause is local: memory or return (choices 1 to 6)."

D0 had no outcome, so chance and strong-shear effects are not excluded by it. P1 and P2 were run separately, not together.

## Results at S t = 2, S = 0.5 (marks 0.44 to 0.76 / 0.12 to 0.28)
| | C1 | C2 | Sigma |
|---|---|---|---|
| As the bench has it | 0.245 | 0.133 | 0.378 |
| P1, stirring off | 0.385 | 0.052 | 0.437 |
| P2, their large swirls (k < 4) | 0.223 to 0.226 | 0.179 to 0.180 | 0.40 |

P1 lowers C2 below its mark and leaves C1 below its own. P2 holds C2 and fails C1.

## Controls
- Exchange off, k^(-5/3): exact; summed over sizes 0.997. Holds.
- P1 with F kept: 0.2433 / 0.1328 (fine grid, 80 steps). Holds; at 40 steps C1 is 0.2429, outside 0.002 by 0.0001.
- P2 fed the rule's own large swirls, at every step: returns 0.2433 / 0.1328. Holds.
- P1 grids and steps: within 1.2%. In P1, K is 0.50 and epsilon 0.65 of the start at S t = 2.

## Two things that did not go as written
1. **P2's two bench grids disagree:** C1 0.213 (44 sizes) against 0.223 (60), 4.7%, over the 2% limit. I added finer grids: 60, 80 and 104 sizes agree within 1.4%, and those are quoted. Steps 40 and 80 agree within 0.1%.
2. **The control can be read two ways.** If the rule's own large swirls are fed the way the data are (t = 0, 2, 4; k = 1 to 4; zero below k = 1), it returns 0.256 / 0.146, not 0.245 / 0.133: **it fails under that reading**. The representation alone moves Sigma by +0.024. Against that like-for-like run, their data move C1 by -0.03, C2 by +0.03 and Sigma by 0.00. The frozen reading is the same either way.

## Against the page's predictions
- P1 (T1: 0.31 / 0.09 / 0.40): C1 higher, C2 lower than the ranges; Sigma stays low, as said.
- P2 (T2: C1 up, C2 down, Sigma under 0.1): C1 and C2 moved the **opposite** way; Sigma as said.

## Choices I made
- P1's round energy follows the eighth form's own equation with its past. With present values only: 0.336 / 0.077, Sigma 0.413; same reading.
- P2 interpolates A and B, not y, linearly in ln k.

Files: p1.py, p2.py, report_p1.md, logs p1_*.log, p2_*.log.
