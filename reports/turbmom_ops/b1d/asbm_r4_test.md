# ASBM: test of reading R4 (the factor F), written before it is run

For the judge's finding on `baseline_asbm.md` at fe19988 and the coordinator's ruling: settle R4 by the report's own
figures only, Fig. 5.1 first, then the fixed-channel figures, with the tolerance written first; if it can't be settled,
stop: "can't be stated from public text".

## Candidates
`Ce = 0.3`, `fd` as in the page. "Constant" means `C_T = 2.56 Ce`, `C_P = 1.73 Ce`; "with F" means `C_T = 2.56 F`,
`C_P = 1.73 F`.

| Form | F | C_T, C_P |
|---|---|---|
| A | `Ce` | constant (= with F) |
| B1 | `Ce (3 fd)^(1/6)` | with F |
| B2 | `Ce (3 fd)` | with F |
| C (the page now) | `Ce (3 fd)^(1/6)` | constant |
| D (eqs. 4.77 and 5.3 literally, p. 73 ratios) | `Ce (3 fd)` | constant |

## Readings and tolerances
1. Fig. 5.1 (p. 87), homogeneous shear in a rotating frame, eqs. 5.1-5.5 at equilibrium (no walls, `tau = k/eps`),
   `P/eps` at `eta_f` = 0.3, 0.6, 0.8, 1.0: **3.11, 3.27, 3.61, 4.14**. Read by pixel position at 300 dpi.
   Tolerance **0.06** at every station.
2. Fixed channel, only for forms that pass 1: the stations of `validation/turbmom_b1d_asbm_published.py` for
   fig. 5.3 (`Re_tau` 590, tolerance **0.03**), fig. 5.4(a) (385, **0.015**) and fig. 5.2 at `Re_tau` 590, `y+` 30 and 100
   (13.2, 16.5; **0.25**). Fig. 5.2 at 3000 is not used (the page records it as not reproduced).

A form is **taken** if it alone passes 1 and 2. If none passes, or more than one, R4 is not settled and the model is
reported as not stateable from public text.

## Seen before this was written (not blind)
- The judge's values for Fig. 5.1: A 3.11 and 4.16 at `eta_f` 0.3 and 1.0; C 3.40 and 5.81; D 6.3 at 0.3.
- My own channel solves of C (within the tolerances above at most stations) and of D (`U+` at `y+` 100: 16.58; centre
  20.17). A, B1 and B2 have not been solved on any flow.

## Result (run after the commit above; `validation/turbmom_b1d_asbm_r4.log`)

| Form | Fig. 5.1 | Fixed channel |
|---|---|---|
| A, `F = Ce` | passes (3.11, 3.26, 3.59, 4.16) | 30 of 30 |
| B1, `(3 fd)^(1/6)`, `C_T, C_P` with F | passes (same values: F cancels) | 30 of 30 |
| B2, `3 fd`, `C_T, C_P` with F | passes | 28 of 30 (`U+` 16.0 at `y+` 100) |
| C, the page's form | **fails** (5.81 at `eta_f` = 1) | not run here |
| D, literal | **fails** | not run here |

**Two forms pass both, so R4 is not settled. By the stop rule the model can't be stated from public text, and it is
dropped as a yardstick.** A and B1 differ by 0.08 in `U+` at `y+` 100 of the channel, inside the reading error.

What this overturns: reading R4 as the page states it (form C) is contradicted by the report's own fig. 5.1. The
channel and rotating-channel reproductions in the other logs were made with form C; they did not separate the forms.
No score of this column exists, and none is to be made.

## Cross-check with the second code (after the stop; both on the rejected form C, so no value is a result)

Second code: branch `claude/b1d-baseline-asbm-second`, commit a5c95ff. Compared with
`validation/turbmom_b1d_asbm_cases.log` (finest grid of each).

- **A fault in the first code, found by this comparison: `cp_cpqs` is wrong.** `solver_equations.md` section 6 has the
  walls at `u = -1` and `+1`; `b1d_asbm.py` sets 0 and 1, half the relative wall speed (`Retau` 656.2 against the second
  code's 744.3). Its laminar check used the same wrong setup, so it passed. The code and its logs are left as they were;
  **no `cp_cpqs` number of the first code is usable**, and "all flow types pass" in the page's table 6.1 does not hold
  for it.
- Ten other cases agree within 0.05% (channel, open channel, pipe, annulus, Couette, KKH, Corenflos, Cheng, curved,
  injection).
- Rotating channel: unstable wall 905.04 against 904.63 (0.05%); stable wall 481.64 against 482.53 (0.18%, not settled
  in either code).
- Not compared: the channel at `Re_tau` 3000 (the gap to fig. 5.2 stays unexplained).
- The second code reports, at a frozen state on the rotating channel's stable side, a total stress that is not monotone in
  the shear, so its solution depends on grid and start; and that the page gives no closure order for `eps` and `F`
  (both codes solve them together at each point). Neither was checked here.
