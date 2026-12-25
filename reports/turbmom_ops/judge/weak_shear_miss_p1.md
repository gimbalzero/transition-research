# P1: stirring off for t > 0 (Solvei), screen-grade. Design 9fba775, nothing changed. No cap

Controls:
- Exchange off, k^(-5/3): C1 2.8920, C2 2.3136, exact to all digits; summed over sizes 0.997 of (4/15) S K. Holds (1%).
- F kept returns C1/C2 0.2433/0.1328 (fine), 0.2444/0.1325 (coarse) at 80 steps: within 0.002 of 0.245/0.133. At 40 steps on the fine grid C1 is 0.2429, outside by 0.0001.

| At S t = 2 | C1 | C2 | Sigma |
|---|---|---|---|
| Stirring kept | 0.245 | 0.133 | 0.378 |
| **P1, stirring off** | **0.385** | **0.052** | **0.437** |

Two grids and two step sizes agree within 1.2%. By then K is 0.50 and epsilon 0.65 of the start.

Sigma moves by +0.06, **less than 0.15**. C1 and C2 move far more, in opposite directions, and both lines then fail their marks.

"r(k,t) from the round equation" I took as the eighth form's own, with its past (source of birth time, fading of each moment). If instead the round energy follows from present values only: 0.336 / 0.077, Sigma 0.413, the same reading.

Against the page's T1 prediction (0.31 / 0.09 / 0.40, from the classical closure): C1 is higher and C2 lower than its ranges; Sigma stays low, as it said.

Program: p1.py; logs p1_off.log, p1_controls.log, p1_main.log, p1_steps.log, p1_keep_fine.log, p1_keep80.log.
