# torque_score: an a-priori cell-torque score for 2-D closures

Line `cleanslate`, 2026-12-12. **A tool, not a claim.** Every number it produces is screen-grade until a claim-lane
result uses it. Built on rows A36 and A37 of
[ASSUMPTIONS.md](../ASSUMPTIONS.md) and [A37_two_dimensional_freedom.md](../A37_two_dimensional_freedom.md). Prior art
is rated N1, with the scoring use not found ([report](../../../prior_art_reports/cleanslate_torque_target.md)). Cite
`PerotMoin1996` for the torque.

## What it measures

In a steady 2-D mean flow, the in-plane Reynolds stress enters the mean vorticity equation only through one scalar,
the torque

    T = (R11 − R22),12 + R12,22 − R12,11        (= ∇²ψ₃ of Perot & Moin 1996, eq. 7; R_ij = ⟨u'_i u'_j⟩)

A closure is right for the 2-D mean flow exactly when its T is right. The tool compares the cell-integrated T of any
closure, evaluated on a **fixed DNS mean field**, with the DNS's own T. No solver is run. It also reports how the DNS's
T splits into its normal-stress part and its two shear-stress parts. That split is the part of a 2-D closure that no
parallel-flow row can test (A36) and that thin-layer rows see only at O(δ/L) (A37).

## Inputs

- `cases`: an iterable of `(name, columns)`. `columns` is the list of 21 vertical columns that
  `data/periodic_hills_parameterized_xiao2020/read_phx.py` returns. Each column is a dict with x, y, U, V, uu, vv, uv,
  in units of H and U_b.
- `closure(ctx) -> {"N": array, "R12": array}`. It is evaluated on each column's y points. `ctx` holds x, y, U, V,
  U_x, U_y, V_x, V_y, taken from the DNS mean field (three-point x-derivatives), and the DNS stresses uu, vv, uv for
  oracle-type closures. The closure returns NaN wherever it is undefined.
- `torque_score.boussinesq_oracle` is a ready-made closure: a scalar eddy viscosity with ν_t taken from the DNS's own
  R12 and strain. It isolates the N-R12 relation from the level of ν_t.

## Method

- **Cells.** x-edges at columns j and j+2 (j = 2…16); 0.2 H tall.
- **Integrals.** The cell integral of T needs only first derivatives:
  - I_N: corner sum of N;
  - I_yy: Simpson's rule in x of the jump in R12,y;
  - I_xx: integral in y of the jump in R12,x, with a three-point non-uniform x-derivative.
- **Region.** Defined from the mean velocity and geometry only. The lower layer of column j+1 runs from its first
  fluid point + 0.05 H up to the maximum of U over the lower half of the column. Cells are split at U = 0 into
  `shear` (U ≥ 0) and `recirc` (U < 0).
- **Masks.** A cell is scored for the closure only if all of the closure's integrals are finite. The oracle masks
  points where |U,y + V,x| is below 0.1 × its maximum over the column's lower half.
- **Outputs**, per case and region, with at least 5 cells:
  - `F_N = rms I_N / rms I_yy` and `F_x = rms I_xx / rms I_yy`, describing the DNS;
  - `E = rms(I_T,closure − I_T,DNS) / rms I_T,DNS`;
  - `ratio = rms I_T,closure / rms I_T,DNS`;
  - `corr`.
  The tool reports medians over cases.
- **`graded()`.**
  - It grades three versions of the score against the screen lines: the base score and two resolution variants
    (x-derivatives from columns j ± 2; every other y point). E within 8% of a line counts as "near".
  - If the three grades differ, the result is **inconclusive (resolution)**; if all three are "near", it is
    **inconclusive (near a line)**.
  - A fixed absolute tolerance is not used, because an exact closure's x-variant already reaches E ≈ 0.12
    (validation).
  - The screen lines are E ≤ 0.30 and E ≥ 0.70, taken over from T7u. They are not physical constants.

## Validation

`validate.py` was committed before each run. Version 1 (ac7bea5) passed V1-V4 (`validate_v1.log`). A smoke run then
showed that `graded()`'s max(20%, 0.02) resolution rule marks the exact V1 closure inconclusive, so `graded()` was
changed to the grade-agreement rule. Version 2 adds grade checks:
- G1: the exact eddy viscosity must grade PASS;
- G2: the imposed-N cases must not grade PASS.
The current log is `validate.log`.

- **Manufactured fields.** They sit on the 29 cases' real column layouts. The mean flow comes from a stream
  function, so continuity is exact. Shear-layer sharpness a = 3 and a = 8 (|U_y| up to about 8, like the steep
  α = 0.5 hills).
- **Checks.** Each is made against exact analytic cell integrals.
  - V1, exact eddy viscosity scored with the oracle: E 0.012-0.038, ratio 0.973-0.999.
  - V2, a closure with a 20% spatially varying error in R12: E within 1.1% of reference.
  - V3, data with an imposed normal-stress difference, scored with an exact analytic closure: within 0.4%.
  - V4, the same data scored with the oracle: within 8.0% (a = 8 recirculation, from below).
- The numerics are those validated for test T7u (`../sketches/t7u_synthetic_check.py`; its v1 and v2 failures are
  kept there).

## Limits (read before using a number)

1. **One geometry family, one code.** Periodic hills at Re_H 5600 (Xiao et al. 2020, Incompact3d with an immersed
   boundary). The step, the hump and the Coleman bubble are not wired in: their committed columns are too sparse in
   x for the cell integrals.
2. **Recovery region not covered.** The Xiao columns end at reattachment.
3. **Recirculation and eddy-viscosity inversion.** In the recirculation the strain is weak, so any closure that
   inverts ν_t = −R12/strain from data (the oracle) is ill-conditioned there. A large E then mixes misalignment with
   that ill-conditioning (T7u, amendment 12).
4. **Method error floor.** E is about 0.01-0.04 on an exact closure. F_x reads 5-14% low in sharp layers, which tilts
   toward "thin-layer". An imposed error is recovered to within 8%.
5. **Columns 0.2 H apart.** The cells are as coarse as the columns, so the tool scores the torque at about 0.2-0.4 H
   resolution, not finer.
6. **Not a scorecard row.** It scores a closure's stress on the DNS mean field, not the mean field the closure would
   produce. A good score is necessary for a correct 2-D mean flow, not sufficient: small torque errors can still give
   large velocity errors, the known failure of force-vector closures (prior-art report).

## Use

```python
import sys; sys.path.insert(0, "reports/turbmom_ops/lines/cleanslate/torque_score")
sys.path.insert(0, "data/periodic_hills_parameterized_xiao2020")
import torque_score as TS, read_phx
cases = [(n, read_phx.case(n)["columns"]) for n in read_phx.cases()]
verdict, per_case = TS.graded(cases, my_closure)   # my_closure(ctx) -> {"N": ..., "R12": ...}
```

Run with the pinned packages (numpy 2.5.3, sympy 1.14.0 for the validation).
