# B1D 1-D solver: free-shear verification (for the judge)

No model is scored here and our rules are not run. No model S, width or length of a row flow is in any script output.

**Outcome.** **k-omega is not verified** (manufactured-solution failures, and on most flows no comparison). For S-A and SST
the checks mostly pass, with the exceptions in the table: round-wake SST has no second code, several starts of the first
code do not converge, and two manufactured lines of plane-wake SST miss the order. Where both codes give an answer they
agree (62 of 62 combinations, largest difference 0.035 %); 34 combinations could not be compared.
Plan and criteria: `solver_verification_plan.md`, "Free shear"
sections. Equations: `solver_equations_free.md`.

Codes: first `src/turbmom/b1d_free.py`; second `src/turbmom/b1d_second_free.py`, written by a separate agent from the two
equation sheets only.

## 1. Table

Columns: exact = constant-eddy-viscosity solution (momentum only, 1e-4). MMS A = smooth fields
(`..._free_mms.py`); MMS B = limiters switched on and off (`..._free_mms_limiters.py`). Two codes = sweep at fixed
ambient level. SPEC = the SPEC section 4 procedure with the first code at 2e-4 (`..._free_spec.py`), rows only.

| flow | model | exact | MMS A | MMS B | two codes | SPEC run |
|---|---|---|---|---|---|---|
| plane jet | S-A | pass | pass | pass | agree (4/4) | turbulent |
| plane jet | k-omega | pass | pass | pass | agree (2/4; first fails start 1) | unconverged |
| plane jet | SST | pass | pass | pass | agree (2/4; first fails start 2) | unconverged |
| round jet | S-A | pass | pass | pass | agree (4/4) | turbulent |
| round jet | k-omega | pass | **fail** (kap, w) | **fail** (f; kap order) | **none** (first fails) | unconverged |
| round jet | SST | pass | pass | pass | agree (2/4; first fails start 2) | unconverged |
| plane wake | S-A | pass | pass | pass | agree (4/4) | turbulent |
| plane wake | k-omega | pass | pass | **fail** (high set) | agree (4/4) | turbulent |
| plane wake | SST | pass | pass | **fail** (f, S order) | agree (4/4) | turbulent |
| round wake | S-A | pass | pass | pass | agree (4/4) | turbulent |
| round wake | k-omega | pass | pass | **fail** (high set) | **none** (both unconverged) | unconverged |
| round wake | SST | pass | pass | pass | **none** (second not settled) | turbulent |
| mixing | S-A | pass | pass (r=0.3) | pass | agree (14/16; first fails r=0.75 start 2) | turbulent at r = 0, 0.6, 0.9 |
| mixing | k-omega | pass | pass (r=0.3) | **fail** (high set) | agree **only at r=0.3, j=3** (2 of 16) | unconverged at all three r |
| mixing | SST | pass | pass (r=0.3) | pass | agree (16/16) | turbulent at r = 0.6, 0.9; unconverged at r = 0 |

The two-code sweep has r = 0.15, 0.3, 0.45, 0.75, none a row. The row ratios 0, 0.6, 0.9 are not compared.

## 2. What was wrong in the first code, and fixed

1. **A momentum source on the axis (round flows).** `f(0) = 1` replaced the momentum balance at the axis and
   `f(eta_e) = 0` was imposed. In `r` a point value is no boundary condition: the solution kept a non-zero first-integral
   constant (round wake 29 % of the peak flux, round jet 3 %; plane flows none). It also let the round-wake S-A domain
   iteration run away (156 half-widths on 400 cells). Now: control-volume balances with the axis cell, `f(0) = 1`, no
   condition at `eta_e`. **Neither the constant-viscosity check nor either manufactured set could see it**, since their
   exact solutions carry no such source. After the fix the round-jet manufactured errors that both sessions had at order
   1.79 to 1.80 are of order 2.00.
2. A retry of Newton started from the wreck of the failed attempt.
3. A third Newton attempt with step damping (iteration only; the first two are unchanged).

## 3. SST on the two jets and on mixing r = 0: numerics, not the model

The march that cycled with omega spikes is the first code's iteration. The second code converges on all three (mixing
r = 0 in its author's test run, not in a committed log). With damping the first code converges on both jets from the first
start (matching the second within 0.032 %), and on r = 0 from the second start. From the other start it still fails, so
SPEC's status for the first code remains "unconverged". No limiter was smoothed and no stopping rule loosened.

**k-omega.** Most of the first code's k-omega failures are also its iteration: the second code converges on the same
cases. **Round wake k-omega is unconverged in both codes** (second: its level-0 domain iteration reaches its step limit).
The cause is **not established**.

## 4. What failed

- **MMS A**, round jet k-omega: `kap` 8e-3 and `w` 2e-3 at n = 800 (limit 1e-3), both of order 2.
- **MMS B** (17 lines). Nearly all are the "high" k-omega sets, where the stress limiter is active over more than 90 % of
  the domain. There `g = kap/(c |f'|)`, the momentum flux `g f'` no longer depends on `f'`, and the momentum equation
  degenerates. Plane and round wake k-omega converge at order 0.15 to 1.1 (the axis fix made these worse), and the mixing
  r = 0.3 case does not converge at n = 100. With `f` held exact the `kap` and `w` equations with both limiters converge
  at second order (supplement A of the log, added after the first run, not a pass). The other lines miss only the order
  1.8 with errors below 2e-5.
- **SPEC run:** "unconverged" for k-omega on the two jets, round wake and r = 0, 0.6, 0.9; for SST on the two jets and
  r = 0. Plane jet k-omega start 1 fails step 3 (tenfold tighter tolerance not reached).
- **Round wake SST:** the second code does not settle within 25600 intervals.

## 5. One code only

Round jet k-omega (second code only), round wake SST (first code only), mixing layers k-omega except r = 0.3 at j = 3.
Mixing-layer rows (r = 0, 0.6, 0.9) are never compared, by design of the sweep.

## 6. Not done, and limits

- The second code does not run the SPEC ambient sequence, domain doubling or tolerance check. The sweep therefore
  verifies the boundary-value problem at fixed ambient level, not the procedure; the procedure has one code.
- The second code may use a fallback path for k-omega (other pseudo-time control, or a march seeded from SST). The sweep
  does not log which. "Start 1 / start 2" for k-omega may then not be two independent starts. It refines to 102400 per
  half if asked; the compare script rejects anything above 25600. Its domain-consistency tolerance is 2e-3.
- Neither code's uniqueness is tested beyond the two starts.
- The judge's warm-up finding on `b1d.py`: `b1d_free.py` does not call it, but has its own segregated warm-up of the same
  kind. No free-shear status is "laminar"; whether the warm-up causes any "unconverged" was not tested.
- The row's `w/5` part of the step-2 limit was not applied (bands not read).
- Sheet wording: `f(eta_e) = 0` in `solver_equations_free.md` section 2 is redundant with symmetry and neither code now
  imposes it.
- The second code's status depends on a 600 s time limit per attempt, so a slower machine can report "unconverged".

## 7. What was seen

No S of a row flow was printed or logged by any script of this session. Two indirect exposures in scratch diagnostics, on
2026-12-21/22, nothing chosen from either:
- round wake S-A: profile shape and domain width of the **spurious** solutions of section 2;
- plane jet SST: positions, in a stated domain, of the largest Newton updates of an unconverged iterate, from which the
  jet's edge could be roughly estimated.
