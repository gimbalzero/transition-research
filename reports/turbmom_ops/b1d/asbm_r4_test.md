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
