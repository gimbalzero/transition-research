# Line D notes (one entry per frozen test)

## LOOPD1: factor of two in the LRA response equation. PASS as frozen (screen-grade)
Freeze 6c345f9, run 862bb24 (`fpD1_lra_factor.log`). Self-checks S1-S5 pass. `K_o(c=2) = 1.722`, `K_o(c=1) = 1.367`,
published 1.72. `Ihat = 2.2023`, so `I = 1.187` at `K_o = 1.72`. Not blind on the figure match; blind on `K_o`.
After the verdict: Gotoh & Kaneda (2023) kernel is exactly twice the reduced one (`fpD1b_kernel_check.log`).
Assumption that broke: none of mine; LOOP9's untraced factor was a missing 2 in the printed equation.

## LOOPD2: invasion test of maximum growth (coupling form). NOT FINISHED at hand-over
Freeze c764efd. Run in progress; no number seen.

## LOOPD3: LRA-derived direction factor. NOT FINISHED at hand-over; a self-check has already failed
Freeze c764efd. Partial log: `s_D = 0.45`; straight shear with the LRA weight at s = 0.4, 0.5: `-uv/q^2` 0.127, 0.127
(12 x 24 directions). K3 (machinery reproduces LOOP4 with w = const) gave 2.3% against the frozen 2%: FAIL of the
self-check, so the frozen verdict will be FAIL. S-bend numbers not yet seen.
