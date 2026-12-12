# torque_score: an a-priori cell-torque score for 2-D closures

Line `cleanslate`, 2026-12-12. **A tool, not a claim.** Every number it produces is screen-grade until a claim-lane
result uses it.
- It rests on rows A36 and A37 of [ASSUMPTIONS.md](../ASSUMPTIONS.md) and on
  [A37_two_dimensional_freedom.md](../A37_two_dimensional_freedom.md).
- Prior art is rated N1; the scoring use of the torque was not found ([report](../../../prior_art_reports/cleanslate_torque_target.md)).
- Cite `PerotMoin1996` for the torque.
- An independent adversarial review of the first version (cdc8d9a, [review](../../../reviews/torque_score_cdc8d9a.md))
  found it **fit with named changes**. This version makes those changes; see "Changes after the review".

## What it measures

In a steady 2-D mean flow, the in-plane Reynolds stress enters the mean vorticity equation only through one scalar,
the torque

    T = (R11 − R22),12 + R12,22 − R12,11        (= ∇²ψ₃ of Perot & Moin 1996, eq. 7; R_ij = ⟨u'_i u'_j⟩)

Over the whole domain, a closure's stress affects the 2-D mean velocity only through T. The tool checks T in a
sub-region, at about 0.2 H resolution, and against screen lines. A good score there is therefore necessary for a
correct mean flow in that region, but not sufficient for it.

The tool compares the cell-integrated T of any closure, evaluated on a **fixed DNS mean field**, with the DNS's own T.
No solver is run. Separately it compares the closure's normal-stress part of T with the DNS's. It also reports how the
DNS's T splits into its normal-stress and shear-stress parts. That split matters because no parallel-flow row can test
the normal-stress part (A36), and thin-layer rows see it only at O(δ/L) (A37).

## Inputs

- `cases`: an iterable of `(name, columns)`. `columns` is the list of 21 vertical columns that
  `data/periodic_hills_parameterized_xiao2020/read_phx.py` returns. Each column has x, y, U, V, uu, vv and uv in units
  of H and U_b.
- `closure(ctx) -> {"N": array, "R12": array}`, evaluated on each column's y points, with NaN where the closure is
  undefined. It may also be a dict mapping case name to closure.
  - `ctx` holds x, y, U, V, U_x, U_y, V_x and V_y from the DNS mean field (three-point x-derivatives).
  - The **DNS stresses are not passed** unless `allow_dns_stresses=True`. That setting is for oracle closures only,
    and their results must be labelled as oracle results.
- `torque_score.boussinesq_oracle` (needs `allow_dns_stresses=True`) is a scalar eddy viscosity with ν_t taken from the
  DNS's own R12 and strain. Its mask fraction is fixed at 0.1. `oracle_mask_sensitivity()` reports the verdicts for
  fractions 0.1, 0.2, 0.3 and 0.5, and that table must be quoted with any oracle verdict.

## Method

- **Cells:** x-edges at columns j and j+2 (j = 2…16); 0.2 H tall.
- **Cell integral of T**, first derivatives only:
  - I_N: corner sum of N;
  - I_yy: Simpson's rule in x on the jump in R12,y;
  - I_xx: the jump in R12,x integrated in y over the full cell, using `linspace`;
  - x-derivatives: three-point non-uniform.
- **Region:** from the mean velocity and geometry only. The lower layer of column j+1 runs from its first fluid point
  + 0.05 H up to the maximum of U over the lower half of the column. Cells are split at U = 0 into `shear` (U ≥ 0)
  and `recirc` (U < 0).
- **Outputs per case and region** (each needs at least 5 cells):
  - F_N = rms I_N / rms I_yy and F_x = rms I_xx / rms I_yy, which describe the DNS;
  - **E** = rms(I_T,c − I_T,d) / rms I_T,d;
  - **E_N** = rms(I_N,c − I_N,d) / rms I_N,d;
  - ratio and corr of I_T,c against I_T,d.

  Medians are taken over cases. **Coverage** is the fraction of data cells the closure scores, pooled over cases.
- **`graded()`.** Two grades per region: the **T-grade** on E and the **N-grade** on E_N.
  - Each grade is computed on the base score and on two resolution variants: x-derivatives from columns j ± 2, and
    every other y point.
  - It is PASS (E ≤ 0.30), PARTIAL or FAIL (E ≥ 0.70) when all three agree. E within 8% of a line counts as NEAR.
  - If the three disagree, the grade is INCONCLUSIVE.
  - The screen lines are not physical constants.
- **Overall verdict:**
  - FAIL if either grade is FAIL.
  - PASS only if both grades PASS **and coverage ≥ 0.80**.
  - LOW COVERAGE if both grades pass but coverage is below 0.80.
  - NOT EVALUATED if fewer than 5 cases are scored. With fewer cases, the per-case numbers are still returned.
  - Otherwise the weaker grade.
- **Why the N-grade exists.** Where F_N is small, an O(1) error in N moves E by only about F_N. The shear region has
  F_N ≈ 0.2, so there **the T-grade alone cannot see the N-R12 relation**. The review showed that N = 0 and N = 2 N_DNS
  both gave a shear T-grade PASS.

## Validation

`validate.py` was committed before each run. All logs are kept.
- **Manufactured fields** on the 29 cases' real column layouts: the mean flow comes from a stream function, so
  continuity is exact. Two shear-layer sharpnesses: a = 3, and a = 8 (|U_y| up to about 8).
- **Accuracy checks**, against exact analytic cell integrals:
  - V1, exact ν_t scored by the oracle: E 0.012-0.038.
  - V2, a 20% R12 error: E within 1.1% of reference.
  - V3, imposed N with an exact closure: within 0.4%.
  - V4, imposed N scored by the oracle: within 8%.
- **Grade checks** (v4), all through `graded()`:
  - **G1a:** the exact closure grades PASS everywhere (E = 0, coverage 1).
  - **G1b:** the oracle on an exact Boussinesq field gets T-grade PASS, and N-grade PASS or INCONCLUSIVE
    (resolution).
  - **G2:** imposed-N data never grade PASS (N-grade FAIL).
  - **G3:** a wrong closure masked to hide its error never grades PASS: N-grade FAIL, or NOT EVALUATED at coverage
    0-21%.
  - **G4:** an N-only error (N = 0 with the exact R12) never grades PASS: N-grade FAIL, even where the T-grade is
    PASS or near.
- **History:**
  - v1 (ac7bea5) PASS.
  - v2 (a90c009) PASS. It introduced the grade-agreement resolution rule; before that, the resolution rule was
    mainly relative (20%, with a 0.02 floor).
  - v3 (5c3a9df) FAILED G1b at a = 8 (`validate_v3_FAIL.log`). The oracle's N_B = −4ν_t U_x is an x-derivative, and
    in the x-variant (columns 0.4 H apart) on a sharp tilted layer E_N is 0.35-0.43 even on an exact Boussinesq field.
  - v4 (c5aaa87) relaxes only G1b, to "PASS or unresolved", and passes.

## Changes after the review (cdc8d9a → this version)

1. Coverage is reported, and a PASS needs coverage ≥ 0.80. This closes the gap that let a wrong closure mask itself
   into a PASS.
2. The oracle mask fraction is fixed at 0.1, and verdicts across 0.1, 0.2, 0.3 and 0.5 are reported with
   `oracle_mask_sensitivity()`.
3. A separate N-grade on E_N, needed for the overall PASS. The T-grade's blindness to N where F_N is small is stated
   above.
4. The I_xx y-range is no longer truncated. `arange` dropped a median 2.2% of the cell height (5.2% in the y-variant);
   `linspace` covers the whole cell.
5. All grade checks go through `graded()`. Two new gaming cases (G3, G4) must not grade PASS.
6. Closures no longer see the DNS stresses unless they are declared oracles.

## Disclosures

- **Timing.** The resolution rule was changed to grade agreement (v2, a90c009) **after** the T7u real-data run
  (3bcc918). That run had scored the same oracle idea on the same 29 cases: shear E 0.224/0.286/0.224, recirculation
  E 2.56/4.35/2.86, under T7u's own mask.
  - The review found the change did not favour a pass on those data. The shear verdict stays inconclusive and the
    recirculation verdict becomes harsher.
  - In general, though, the grade-agreement rule is more permissive inside a band. A doubling of E within the PARTIAL
    band, for example, is not flagged.
- **The smoke run** that prompted the v2 rule change had no committed log. It used manufactured fields only.

## Limits (read before using a number)

1. **One geometry family, one code, correlated cases.** Periodic hills at Re_H 5600 (Xiao et al. 2020, Incompact3d
   with an immersed boundary). The 29 cases are one correlated family. The step, the hump and the Coleman bubble are
   not wired in, because their committed columns are too sparse in x.
2. **The scored region is not the whole flow.**
   - Excluded: the 0.05 H next to the wall, everything above the velocity maximum, and the recovery region (the
     columns end at reattachment).
   - In tall domains (L_y 4.048) the "shear" region, which extends to the U maximum in the lower half of the column,
     holds 3-4 times as many cells, and is more than the separated shear layer.
   - Recirculation medians rest on cases with as few as 7-9 cells.
3. **The oracle in recirculation.** The strain is weak there, so inverting ν_t = −R12/strain is ill-conditioned. A
   large E then mixes misalignment with that ill-conditioning. The oracle's verdicts also depend on its mask, hence the
   fixed 0.1 and the sensitivity table. Its coverage is low: 22-98% on the manufactured fields.
4. **The oracle's N is resolution-limited in sharp layers.** N_B is an x-derivative. At a column spacing of 0.2 H, the
   N-grade of a correct Boussinesq field reads as unresolved in the x-variant (validation v3 and v4).
5. **Method floor.** On an exact closure E = 0. On the oracle with an exact field, E ≈ 0.01-0.04 and E_N ≈ 0.05-0.13
   (base). F_x reads 5-14% low in sharp layers. An imposed error is recovered within 8%.
6. **No estimate of DNS sampling noise.** The DNS torque is built from y-derivatives of the DNS uv and corner values of
   N. The noise floor this sets on real data is untested.
7. **The Airy gauge.** A closure that adds a large torque-free (Airy) stress shifts E by only 0.04-0.08 at a size
   about 3 times the data stress (review). The effect is not bounded in general.
8. **Not a scorecard row.** The tool scores a closure's stress on the DNS mean field, not the mean field that closure
   would produce. Small torque errors can still give large velocity errors; this is the known failure of force-vector
   closures (prior-art report).

## Use

```python
import sys; sys.path.insert(0, "reports/turbmom_ops/lines/cleanslate/torque_score")
sys.path.insert(0, "data/periodic_hills_parameterized_xiao2020")
import torque_score as TS, read_phx
cases = [(n, read_phx.case(n)["columns"]) for n in read_phx.cases()]
verdict, per_case = TS.graded(cases, my_closure)          # my_closure(ctx) -> {"N": ..., "R12": ...}
oracle, _ = TS.graded(cases, TS.boussinesq_oracle, allow_dns_stresses=True)
masks = TS.oracle_mask_sensitivity(cases)                  # quote with any oracle verdict
```

Run with the pinned packages: numpy 2.5.3, and sympy 1.14.0 for the validation.
