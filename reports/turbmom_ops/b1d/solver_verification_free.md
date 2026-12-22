# B1D 1-D solver: free-shear verification (for the judge)

No model is scored here and our rules are not run. No S, width or length of a row flow is in any script output.

**Outcome (second round).** The first code now converges from both SPEC starts on every row flow and model except
**round-wake k-omega, which neither code solves**. Where both codes give an answer they agree: 88 of 88 combinations,
largest difference 0.035 %; 8 could not be compared. **The manufactured solutions of the coupled k-omega equations do
not all meet the committed criteria** (section 4); whether that bars the k-omega rows is the judge's call. Plan:
`solver_verification_plan.md`, "Free shear" sections. Equations: `solver_equations_free.md`.

Codes: first `src/turbmom/b1d_free.py`; second `src/turbmom/b1d_second_free.py`, written and revised by a separate agent
from the two equation sheets only.

## 1. Table

exact = constant-eddy-viscosity solution (momentum only, 1e-4). MMS A = smooth fields (`..._mms.py`). MMS B = limiters
on over nearly all or none of the domain (`..._mms_limiters.py`); partial = stress limiter on over part of it
(`..._mms2.py`, k-omega only). Two codes = sweep at fixed ambient level, both starts. SPEC = SPEC section 4 with the
first code at 2e-4 (`..._spec.py`), rows only. Old = status with the first round's warm-up (`..._warm.py`).

| flow | model | exact | MMS A | MMS B | partial | two codes | SPEC run | old |
|---|---|---|---|---|---|---|---|---|
| plane jet | S-A | pass | pass | pass | | 4/4 agree | turbulent | same |
| plane jet | k-omega | pass | pass | pass | **fail** (f, F, w) | 4/4 | turbulent | unconverged |
| plane jet | SST | pass | pass | pass | | 4/4 | turbulent | unconverged |
| round jet | S-A | pass | pass | pass | | 4/4 | turbulent | same |
| round jet | k-omega | pass | **fail** (kap, w) | **fail** (f; kap order) | **fail** (all) | 4/4 | turbulent | unconverged |
| round jet | SST | pass | pass | pass | | 4/4 | turbulent | unconverged |
| plane wake | S-A | pass | pass | pass | | 4/4 | turbulent | same |
| plane wake | k-omega | pass | pass | **fail** (high) | **fail** (S order) | 4/4 | turbulent | same |
| plane wake | SST | pass | pass | **fail** (f, S order) | | 4/4 | turbulent | same |
| round wake | S-A | pass | pass | pass | | 4/4 | turbulent | same |
| round wake | k-omega | pass | pass | **fail** (high) | pass | **0/4, both unconverged** | unconverged | same |
| round wake | SST | pass | pass | pass | | 4/4 | turbulent | same |
| mixing | S-A | pass | pass (r=0.3) | pass | | 16/16 | turbulent, r = 0, 0.6, 0.9 | same |
| mixing | k-omega | pass | pass (r=0.3) | **fail** (high) | pass (r=0.3, 0) | 12/16 (second fails start 2 at r=0.15, 0.45) | turbulent, all r | unconverged, all r |
| mixing | SST | pass | pass (r=0.3) | pass | | 16/16 | turbulent, all r | unconverged at r = 0 |

The sweep has r = 0.15, 0.3, 0.45, 0.75, none a row. The row ratios are not compared.

### 1a. The 8 combinations not compared

| flow, model | level, start | first code | second code |
|---|---|---|---|
| round wake, k-omega | j = 3 and 4, both starts (4) | unconverged at level 0 | unconverged: its level-0 domain iteration reaches the step limit |
| mixing r = 0.15, k-omega | j = 3, start 2 | unconverged: tighter tolerance (step 3) | same level-0 step limit |
| mixing r = 0.15, k-omega | j = 4, start 2 | turbulent | same level-0 step limit |
| mixing r = 0.45, k-omega | j = 3 and 4, start 2 (2) | turbulent | same level-0 step limit |

### 1b. Manufactured k-omega on each F7 flow, and SST on the plane wake: solver or check?

Finer grids are in `..._mmsfine.py` (to n = 12800) and `..._mms2.py` (A). "Solver" means the discretisation does not
deliver the committed order; no case points to a wrongly coded equation (with `f` held exact, both turbulence equations
with both limiters are second order on all six forms).

| flow | failing sets | verdict | evidence, n = 800 to the finest grid solved |
|---|---|---|---|
| plane jet | partial (f, F, w) | **solver**: order lost at the limiter switch | errors 1.5e-5 to 3.5e-5 falling to 1e-7 to 7e-7 at 12800; mean order 1.1 to 1.6 |
| round jet | A (kap, w) | **check**: grid too coarse for the limit | order 2.01; passes 1e-3 from n = 3200 |
| round jet | partial (all four) | **solver**: as plane jet | errors 1e-5 to 2.5e-4 falling to 3e-7 to 5e-6; mean order 1.4 |
| round jet | high (f, kap order) | **not settled** | f 6e-4 to 6e-5 at 6400, irregular; Newton diverges at 12800 |
| plane wake | partial (S) | **solver**, at error 1e-7 to 2e-6 | S mean order 1.1 |
| plane wake | high (all) | **not settled** | errors 1.2e-3 to 2e-5 at 6400, irregular; diverges at 12800 |
| round wake | high (all) | **solver**: converges, not at the order | errors 9e-4 falling to 8e-5 (f) at 12800, irregular, mean order 0.9 to 1.2; no divergence |
| mixing r = 0.3 | high (all) | **not settled** | second order between 800 and 1600, then diverges from 3200 |
| mixing r = 0 | high (F order 1.80) | **not settled** | errors 1e-5 falling to 5e-7 to 5e-6 at 3200; diverges from 6400 |
| mixing r = 0.6, 0.9 | no manufactured set | not tested | |
| SST, plane wake | high (f, S order) | **check**: a two-grid order at these errors is noise | errors 1e-6 (S 1e-5) falling to 1e-8; mean order 1.6 to 2.1, single pairs 0.3 to 3 |

**The 8 failing partial-limiter lines:** plane jet `f`, `F`, `w`; round jet `f`, `F`, `kap`, `w`; plane wake `S`.

## 2. Faults found in the first code, all numerical (no equation, limiter, start or tolerance changed)

1. **A momentum source on the axis (round flows).** `f(0) = 1` stood in place of the momentum balance at the axis: the
   round wake carried a first-integral constant of 29 % of the peak flux, the round jet 3 %. Constant viscosity and
   manufactured solutions could not see it. Now control-volume balances including the axis cell, no condition at `eta_e`.
2. **Its path to the solution.** The segregated warm-up and bare Newton are replaced by Newton, then a time march with
   step halving, under-relaxation and a step cap in later stages (none moves the fixed point), then Newton. The march
   sets the new edge values first, and every cold start marches first: from the 10x start, Newton could fall onto zero
   turbulence (S-A mixing layer at r = 0.75), after which the domain rule collapsed.
3. A failed grid ended the refinement. SPEC section 4 step 2 now holds: the sequence goes on to 25600, the pair is two
   solved grids, and every solve (failed ones too) is in `FreeRun.record`: stage, grid, status, value, residual, start.
   Test: `tests/test_turbmom_b1d_free.py`. Failures of the level-0, ambient or domain solves on the base grid still end
   the run: SPEC says the ambient sequence is on one grid and does not say what a failure there does.

4. After an accepted pair every solve now goes on to at least 3200 intervals (SPEC section 4 on main). The value and the
   status stay those of the pair; `finer_grids` (per start: start, grids, values, `None` where a grid failed, labels
   "finer grid failed" / "finer grid moved more than the limit") is in `two_starts` and the run object. The limit used
   here is 2e-4 (band not read). The labels are in the SPEC log: no converged solve of a row flow has one.

**The warm-up did change statuses:** 8 of 21 flow-model pairs were unconverged with it and are turbulent now.

**A departure from the committed plan:** the extra local-value measure of Newton's change was removed (plan, "Departure").

## 3. Round-wake k-omega

Sweep of the geometry index m from 0 (plane) to 1 (round), second code (`..._roundwake.py`): **k-omega converges for
m = 0, 0.25, 0.5 and fails for m = 0.75, 0.9, 1; SST converges at every m.** Both codes fail at m = 1. The first code's
entries at non-integer m are not probe results (its cell integrals are exact for m = 0 and 1 only).
The second code's author reports, at m = 1: the march on the resized domain fails; with one step control `f` falls into
a two-step cycle in which about 30 nodes change the sign of `f'` inside the stress-limited region (there the shear stress
is +-0.3 kap whatever the size of `f'`), with the other it diverges. **Whether a steady solution exists is not
established.** Failure of two codes over the same range is consistent with the model having none near m = 1; it is not
proof.

## 4. Manufactured-solution failures: solver faults or test design?

- **MMS A, round jet k-omega: resolution.** `kap` 8.5e-3, 2.1e-3, 5.1e-4, 1.3e-4 at n = 800 to 6400, order 2.01. It
  passes the limit from n = 3200. The committed line at n = 800 stays failed.
- **SST plane wake: test design, in my reading.** Errors 1e-6 (S 1e-5) at n = 800 falling to 1e-8 by n = 12800, mean
  order 1.6 to 2.1; a single pair of grids gives 0.3 to 3, as the switch point of the production limiter falls
  differently between nodes (`..._mmsfine.py`).
- **k-omega with the stress limiter switching: a limit of this discretisation, not an equation error**, for the partial
  sets: errors keep falling (from at most 2.5e-4 to below 5e-6, no plateau) at mean order 0.6 to 1.6, irregularly. The scheme samples
  the limiter at nodes and does not follow the switch, so it is not second order there. **The committed order 1.8 is not
  met and I cannot claim second order.**
- **k-omega "high" sets (limiter on over more than 90 %): not settled.** There the momentum flux does not depend on `f'`.
  Errors fall irregularly, and on fine grids Newton **diverges from the exact fields** (round jet and plane wake at 12800,
  mixing from 3200 or 6400). I cannot say whether that is the solver or the degenerate test problem.
- The turbulence equations with both limiters, `f` held exact, are second order on all six forms (supplement A of the
  limiter log): the coded `kap` and `w` equations are right.

## 5. One code only, or none

Round-wake k-omega: none. Mixing k-omega at r = 0.15 and 0.45 from start 2: first code only. All row mixing ratios:
first code only, by design of the sweep.

## 6. Not done, and limits

- The second code does not run the SPEC ambient sequence, domain doubling or tolerance check; the procedure has one code.
- Its k-omega successes use more than one path (two pseudo-time controls, and a Jacobian that holds `|f'|` inside the
  limiter); the compare log names the path of each. SST seeding is off.
- Uniqueness is tested only by the two starts. There is no local guard against a turbulence field decaying to zero
  (plan, "Departure"): the laminar test, the two starts and the second code stand in for it.
- The row's `w/5` part of the step-2 limit was not applied (bands not read).
- The old-warm-up run refines to 12800 only.
- **Replay:** the exact, MMS, limiter, MMS-second-round and fine-grid logs are replayed by `verify_logs.py`. The SPEC,
  compare, round-wake and warm-up logs were being replayed when this page was written: see `solver_free_STATE.md`.

## 7. What was seen

No S of a row flow was printed or logged by any script. Indirect exposures in scratch diagnostics on 2026-12-21/22,
nothing chosen from any: the profile shape and domain width of the spurious round-wake S-A solutions of the first round;
positions of the largest Newton updates or limiter flips, in stated or solver-set domains, for unconverged iterates (plane
jet SST, round jet k-omega, mixing r = 0.6 k-omega), from which a layer's edge could be roughly estimated; the change of
S between grids, levels and domains, which is logged by design.
