# Line D notes (one entry per frozen test)

## LOOPD1: factor of two in the LRA response equation. PASS as frozen (screen-grade)
Freeze 6c345f9, run 862bb24 (`fpD1_lra_factor.log`). Self-checks S1-S5 pass. `K_o(c=2) = 1.722`, `K_o(c=1) = 1.367`,
published 1.72. `Ihat = 2.2023`, so `I = 1.187` at `K_o = 1.72`. Not blind on the figure match; blind on `K_o`.
After the verdict: Gotoh & Kaneda (2023) kernel is exactly twice the reduced one (`fpD1b_kernel_check.log`).
Assumption that broke: none of mine; LOOP9's untraced factor was a missing 2 in the printed equation.

## LOOPD2: invasion test of maximum growth (coupling form). FAIL as frozen (self-check C1); s_E = 0.499
Freeze c764efd; rerun in full in the resumed session (`fpD2_invasion.log`). C1 FAIL: `lambda(s|s)` vs `2(-uv/q^2)`
21% at s = 4 (<= 0.25% for s <= 1). C2 PASS (0.45, 0.2531). C3 PASS (0.4991 / 0.4986). One crossing. `s_E = 0.499`,
`|s_E - 0.45| = 0.049` (tolerance 0.05: met by 0.001). State at s_E 0.497 0.194 0.309 0.126: RM and TC pass.
Selection times 167/S (uniform), 163/S (diagonal), 340/S (invader at s_E). Assumptions that broke: the numerical
resolution of the renewal at large `s` (the exact identity of step 2 is not reproduced); and the premise that the
diagonal maximum is the long-time state: it is not exactly (11% off), only within one grid step.

## LOOPD3: LRA-derived direction factor. FAIL as frozen (self-checks K3, K4); scored criteria all pass; not separated
Freeze c764efd; rerun in full in the resumed session (`fpD3_factor.log`, `fpD3_table.json`). K1 PASS (5.5e-12), K2 PASS
(4.3e-3), K3 FAIL (2.3% vs 2%), K4 FAIL (bins 16 -> 24: 2.4%; straight state 12x24 -> 17x34: 2.7%; half step 0.8%).
`s_D = 0.45`. Straight shear 0.521 0.178 0.301 0.127: RM -6 +11 +7 -19% (pass), TC -1 -5 +5 -6% (pass). S-bend MAE
5.5 13.1 2.5 13.0% (all <= 15%), bend changes +0.035 / -0.073 against +0.043 / -0.074 (pass). LOOP12: 3.0 10.1 3.0 13.7;
binned w = const: 3.8 11.2 2.7 14.0; uniform: 4.8 22.6 7.7 22.3. Not every error lower: not separated from LOOP12.
Assumption that broke: the binned-direction machinery converges to about 2.5%, not 2% (a resolution assumption, not
physics); and the hope that the LRA geometric weight would discriminate: these flows cannot tell the weights apart.
