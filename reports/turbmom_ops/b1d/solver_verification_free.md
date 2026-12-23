# B1D 1-D solver: free-shear verification (for the judge)

No model is scored here and our rules are not run. No S, width or length of a row flow is in any script output.

**Third round, after the judge's audit of d1855ca3** (S-A and SST upheld with limits; k-omega not upheld on any
free-shear flow). The first code could accept a state that was no root (section 0). k-omega results of the earlier
rounds are withdrawn until the SPEC run and the comparison are redone with the new criterion. Plan:
`solver_verification_plan.md`, "Free shear" sections. Equations: `solver_equations_free.md`.

Codes: first `src/turbmom/b1d_free.py`; second `src/turbmom/b1d_second_free.py`, written and revised by a separate agent
from the two equation sheets only.

## 0. The judge's fault, and the fix

`Layer.newton` clipped a falling `k`, `w`, `n~` to 0.2 of its old value and measured the change after the clip against
the field maximum; the residual was stored and never tested. A front node driven to zero looked converged. Now a state
is accepted only if, at every node, the full unclipped Newton step is below 1e-6 of the value's scale and the scaled
residual below 1e-8 (plan, "third round"; written before it was run). Off the rows, at the rows' limit, all 11 k-omega
cases are turbulent with scaled residual at most 6e-9, and a further march from the accepted state moves S by less than
3e-11 (`..._offrow.py`). S-A and SST values on the rows are unchanged to the last bit. The earlier remark in the plan
that the fronts' residuals were "small" was wrong: they were not roots.

`FreeRun.raw()` (and `two_starts(...)["raw"]`) gives each start's accepted pair, ambient and domain sequences, the
tighter-tolerance value, the finer grids and every solve with its Newton step and scaled residual, so that a caller does
not have to match history strings.

**What "unconverged" means after the repeats.** A start is "unconverged" only after every grid up to 25600 was tried,
and passes repeated on finer grids use a smaller march budget (path only). It does not show that no solution exists.

## 1. Table

exact = constant-eddy-viscosity solution (momentum only, 1e-4). MMS A = smooth fields (`..._mms.py`). MMS B = limiters
on over nearly all or none of the domain (`..._mms_limiters.py`); partial = stress limiter on over part of it
(`..._mms2.py`, k-omega only). Two codes = sweep at fixed ambient level, both starts. SPEC = SPEC section 4 with the
first code at 2e-4 (`..._spec.py`), rows only. Old = status with the first round's warm-up: history, seen at commit
`f5bc6f0c`, not repeated with the present code.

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
| mixing | S-A | pass | pass (r=0.3) | pass | | 32/32 | turbulent, r = 0, 0.6, 0.9 | same |
| mixing | k-omega | pass | pass (r=0.3) | pass (r=0.3, 0; `mms3`) | pass (r=0.3, 0) | 16/32 (section 1a) | turbulent r = 0, 0.9; r = 0.6: see 1c | unconverged, all r |
| mixing | SST | pass | pass (r=0.3) | pass | | 32/32 | turbulent, all r | unconverged at r = 0 |

The sweep ratios are none of them a row. The row ratios are not compared.

### 1a. The 20 combinations not compared (all k-omega; 124 pass, none fails, worst 0.036 %)

Sweep: r = 0.05, 0.15, 0.3, 0.45, 0.55, 0.65, 0.75, 0.85, levels j = 3 and 4, both starts.

| k-omega | first code | second code |
|---|---|---|
| round wake, j = 3, 4, both starts (4) | unconverged at level 0 | unconverged: level-0 domain iteration at its step limit |
| mixing r = 0.05, 0.15, 0.45, 0.55, start 2 (8) | turbulent | the same step limit |
| mixing r = 0.65, both starts (4) | turbulent | the same step limit |
| mixing r = 0.85, both starts (4) | turbulent | **laminar** (eddy viscosity below the laminar limit) |

For r = 0.05, 0.15, 0.45 and 0.55, start 1 is turbulent in both codes and they agree; the first code's start 2 equals its
start 1. **For these the check of two starts rests on the first code alone.** At r = 0.05 and 0.55 start 2 was traced:
the second code reaches its 3000-step limit in the first level-0 domain pass, on all four paths, while still moving, and
has not fallen to the laminar state. r = 0.65 was not traced. **At r = 0.85 the two codes disagree on the state itself,
and r = 0.65 has no second-code value.** Neither ratio is a row. The cause is not established.

**One more attempt, second code only** (level-0 march limit 3000 to 60000; `..._second_high_r.py` and its log; off the rows): at
r = 0.65 it then converges from both starts at j = 3 and 4 and agrees with the first code within 0.005 %. At r = 0.85 it
again leaves by its laminar threshold after a few steps (j = 3 and 4, both starts) on a state that does not satisfy its own
equations (max residual about 0.1, Newton step above 1 on one machine; the log no longer prints them), while the first code's turbulent state passes its test. So the
second code's "laminar" at 0.85 is not a solution; it gives no second value there. The table above is the committed
`compare` run, without this change.

### 1b. Manufactured k-omega, solver or check

See section 4; the earlier verdict table (with "diverges" and "not settled" entries) is superseded.

### 1c. Mixing r = 0.6, k-omega: 1600 intervals do not converge

Grid pairs: 400 and 800 both solve but S moves 4.2e-4, above the run limit of 2e-4 (within the rows' 0.1 %; the band part
of the limit is not read here). The solves at 1600, 6400, 12800 and 25600 are "failed", so no later pair exists. **Start 1
at 1600, traced:** the test on the full system is reached; the scaled residual passes (2e-10 to 2e-9) and the Newton step
does not (3e-6 to 3e-5, limit 1e-6), also when Newton starts from the 3200 solution. 6400 to 25600 were not traced.

**On neighbouring ratios (not rows; start 1, k-omega, same frozen procedure):** r = 0.5 and 0.55 fail at 1600 in the same
way and solve at 800 and 3200; r = 0.65 and 0.7 solve at 800, 1600 and 3200. At 0.5 and 0.55:

- The largest step is in `k` at one node, at the upper turbulent edge (k 27 and 6 times ambient), about 300 nodes from
  the dividing streamline. The stress-limiter switch changes state at nodes beside it from one iterate to the next; the
  cross-diffusion and upwind switches mostly do not.
- **The iteration stalls.** Over 25 undamped full Newton steps from the best refused state the residual does not fall
  (7e-10 up to 4e-6 at 0.5, 6e-4 at 0.55) and the step stays above 1e-6; no iterate passes. At 0.55 no fraction of the
  first Newton step, down to 1e-6, lowers the scaled residual norm. It is not a clean two-cycle and not round-off.
- One full step from there moves S by at most 1.4e-8 in the first 20 iterates, against a run limit of 2e-4.
- **No converged state was shown to be refused:** no state meeting both tests was found. Whether a root of the discrete
  equations exists at 1600 is not established. The likely mechanism, a root at or near a kink of the limiter that Newton
  with a difference Jacobian cannot settle on, is a hypothesis that was not tested.

**1600 does not converge from start 1; the finer grids decide in the scored run.** (In this verification run, at its
limit of 2e-4, no accepted pair formed up to 25600.) No change to the stop test is proposed. Nothing was changed. Where 400 and 800 agree and only the finer 1600 fails, the
label is "finer grid failed", the score is the 800 value and the status turbulent.

**At the rows' limit of 1e-3** (`..._rowlimit.py` and log), r = 0.5 and 0.55 end turbulent from both starts with the
pair 400/800; 1600 fails and is labelled "finer grid failed", 3200 solves; the status is unchanged by the label.

r = 0.5, 0.55, 0.65 and 0.7 are **off the rows**. r = 0.6 **is a row**, and was solved in development.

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

**The warm-up did change statuses** (history, seen at commit `f5bc6f0c`, not repeated with the present code): 8 of 21
flow-model pairs were unconverged with it and turbulent with the march.

**A departure from the committed plan:** the extra local-value measure of Newton's change was removed (plan, "Departure").

## 3. Round-wake k-omega

**The cause is not the stress limiter** (judge): it also fails with the limiter off, and converges with the
cross-diffusion coefficient set to 0.3. The judge's estimate is that the decay, x^-1.27, is too slow for similarity. I
have not checked either. My earlier reading below, a two-step cycle in the limited region, is one symptom and not the
cause.

Sweep of the geometry index m from 0 (plane) to 1 (round), second code (`..._roundwake.py`): **k-omega converges for
m = 0, 0.25, 0.5 and fails for m = 0.75, 0.9, 1; SST converges at every m.** Both codes fail at m = 1. The first code's
entries at non-integer m are not probe results (its cell integrals are exact for m = 0 and 1 only).
The second code's author reports, at m = 1: the march on the resized domain fails; with one step control `f` falls into
a two-step cycle in which about 30 nodes change the sign of `f'` inside the stress-limited region (there the shear stress
is +-0.3 kap whatever the size of `f'`), with the other it diverges. **Whether a steady solution exists is not
established.** Failure of two codes over the same range is consistent with the model having none near m = 1; it is not
proof.

**The first code's SPEC run at m = 1 (both starts, grids 400 to 25600; solved on a second machine with the same solver
file).** Every grid fails at its first level-0 solve, so no domain resize is reached: the step limit and the two-step
cycle above are the second code's. The cached records of these failures carry a Newton step and scaled residual at
round-off. **Those two numbers do not belong to the failed state.** Traced on the 400 grid from start 1: all 348 calls
of the acceptance test inside that solve come from the march's momentum sub-step with the turbulence variables held
(it tests momentum alone), and the test on the full system is never reached; `FreeRun.record` keeps the last call's
numbers. No full solution is refused. The other six grids and start 2 were not traced. The SPEC log prints no numbers
for a failed solve.

## 4. Manufactured-solution failures: solver or check?

The judge found that the check was partly at fault: with 64 points per control volume the source average is itself
first order at a limiter switch. Re-run with 4096 points and nine grids from 400 to 1600 (`..._mms3.py`; the earlier
logs and their failing lines stay). **Every grid of every set now converges**, so the divergences reported before were
the check's. 19 lines still miss the committed limits (error at 800 below 1e-3, order 400 to 800 at least 1.8):

| sets | failing lines | what the finer evidence says |
|---|---|---|
| k-omega high: plane jet, round jet, plane wake | `f` | **solver**: `f` is first order (fitted 1.06 to 1.24) where the limiter dominates |
| k-omega high: round wake | `f`, `kap`, `w`, `S` | **solver**: fitted 1.0 to 1.6, errors falling steadily |
| k-omega partial: round jet (all four) | `f`, `F`, `kap`, `w` | **solver**: order 0.2 to 0.8 from 400 to 800, fitted 0.8 to 1.6 |
| k-omega partial: plane jet `f`, `w`; plane wake `f`, `S`; round wake `S` | | close to the limit: fitted 1.6 to 1.9 except plane wake `S` (0.5, at errors below 1e-6) |
| k-omega low: round jet `kap` | | order 1.4, fitted 1.65, error 7e-7 |
| SST high: plane wake `f`, `S` | | **check**: fitted 2.3 and 2.1; only the single pair misses |

Mixing layers (r = 0.3 and 0) pass every k-omega high and partial line. So: the k-omega free-shear discretisation is
**not second order where the stress limiter switches or dominates** in jets and wakes; it is a property of the first
code, not of the equations (with `f` held exact both turbulence equations are second order). No manufactured set exists at
r = 0.6 or 0.9. The judge's sets and counts may differ from mine.

## 5. One code only, or none

Round-wake k-omega: none. Mixing k-omega: section 1a says which ratios and starts have the first code only, and r = 0.85
has a disagreement. All row mixing ratios: first code only, by design of the sweep.

## 6. Not done, and limits

- The second code does not run the SPEC ambient sequence, domain doubling or tolerance check; the procedure has one code.
- Its k-omega successes use more than one path (two pseudo-time controls, and a Jacobian that holds `|f'|` inside the
  limiter); the compare log names the path of each. SST seeding is off.
- Uniqueness is tested only by the two starts. There is no local guard against a turbulence field decaying to zero
  (plan, "Departure"): the laminar test, the two starts and the second code stand in for it.
- The row's `w/5` part of the step-2 limit was not applied (bands not read).
- The warm-up comparison (`..._warm.py` and its log) was removed: it compares an old path, is not a gate and would take
  about 10 h. No limit, start or stop test was chosen from it. Script and log can be read at commit `f5bc6f0c`.
- **Replay:** the exact, MMS, limiter, MMS-second-round and fine-grid logs are replayed by `verify_logs.py`. The SPEC,
  compare and round-wake logs: see `solver_free_STATE.md`.

## 7. What was seen

No S of a row flow was printed or logged by any script. Indirect exposures in scratch diagnostics on 2026-12-21/22,
nothing chosen from any: the profile shape and domain width of the spurious round-wake S-A solutions of the first round;
an earlier session printed S of row flows at n = 200 (its record is in `solver_verification.md`; not opened here);
positions of the largest Newton updates or limiter flips, in stated or solver-set domains, for unconverged iterates (plane
jet SST, round jet k-omega, mixing r = 0.6 k-omega), from which a layer's edge could be roughly estimated; the change of
S between grids, levels and domains, which is logged by design.

**Rows solved in development:** mixing r = 0.6 k-omega was solved again on 2026-12-22 to trace its failed grids (both the
full sequence of start 1 up to 3200). No S was printed or compared with any target.

**Seen by accident, 2026-12-22 about 18:46:** while reading SPEC section 8 on main to write section 8 below, my command
printed on into section 9, which holds the table of older in-house free-shear results for the five scored rows (k-omega
2006, S-A and `principle-c1`, relative to the targets). No value is repeated here. The solver file was final before this
and nothing in it, the grids, the tolerances or a script was changed after it.

## 8. Free-shear launch gate: what is missing

Scored rows (SPEC section 3): plane jet, round jet, plane wake, mixing r = 0 and 0.6. SPEC section 8 asks, per flow and
model: exact solution within 0.01 %, manufactured solution with observed order, second code off the rows within 0.1 %.

| check | S-A | k-omega | SST |
|---|---|---|---|
| exact (momentum) | pass, 5 rows | pass, 5 rows | pass, 5 rows |
| manufactured | pass (mixing at r = 0.3) | jets and plane wake: **lines below the committed order** (section 4); mixing pass at r = 0.3, 0 | pass except plane wake high `f`, `S` (section 4: the check) |
| second code | all pass | jets and plane wake pass; mixing: see 1a, r = 0.65 agrees only with a raised march limit (1a), 0.55 start 1 only | all pass |

- **For the judge to decide:** the jets and the plane wake are compared on the row flows themselves at fixed ambient
  levels 3 and 4, not at other parameters. No manufactured set exists at r = 0.6. Two-start uniqueness at r = 0.05 to
  0.55 rests on the first code. At r = 0.85 the two codes disagree on the state (1a). Judge condition D asks for r on
  both sides of each scored row: for k-omega at r = 0.6 that is 0.55 (start 1) and 0.75.
- **Replays:** done, section 12.
- **Waits on the final wall commit:** merging it (free-shear files kept, its `b1d.py`); checking that the seven constants
  read from `b1d.py` are unchanged (if so the free-shear log tags and caches stay valid); the free-shear tests and
  `check_repo.py` on the merged tree; the replays above, run on the merged commit.

## 9. Direct residual of accepted solves

Criteria written before the runs (plan, last section). (1), (2): residual, no Jacobian, over the node's largest term and
over the equation's largest term anywhere, at most 1e-4. (3): one full correction from a central-difference Jacobian with
a node-relative step, at most 1e-5. All stages and grids, both starts. Off the rows: mixing r = 0.3, and jets and plane
wake with one constant changed. **Not the round wake:** its S-A and SST lines were run with the published constants, so
they are solves of a flow that is reported, not scored (section 10).

**The script's self-check, and why the first run stopped.** It compares the sum of the terms written out in the script
with the solver's own residual at every node, to catch a slip in the copy; it is not a criterion on the solution. In the
jet and wake momentum balance the solver differences the summed face flux once, while the copy differences the diffusive
and convective fluxes separately, so they differ by the rounding of the face fluxes. The first comparison scale held the
terms but not those fluxes and stopped at 1.5e-7 against 1e-9. The scale now includes them, as the planned form does.
The limit 1e-9 and the criteria are unchanged.

### 9a. S-A and SST (`..._residual.py` and log): every accepted solve on all five flows passes (1), (2) and (3)

(1) at most 2e-6, (3) at most 1.8e-9, S moved by the correction at most 2.4e-7 of the limit.

### 9b. k-omega, first run (stopped at the first finding)

Criterion written before the run (plan, last section): solved means residual over the node's largest term (1) and over
the equation's largest term anywhere (2), both at most 1e-4. Screen-grade: from a script that is not committed.

Mixing r = 0.3, both starts: **S-A and SST solved** on every accepted solve. **k-omega is not solved by (1)** on 4 of 12
accepted solves (800 to 3200 intervals): momentum only, 8 to 30 nodes; worst 4.7e-2 at one node at 1600, 1.3e-3 to 2.9e-3
on the other three. (2) is at most 2.9e-6, so none is a falsely converged state as defined. At the worst node of each
solve the two momentum terms are 1e-6 to 1e-4 of the equation's largest and k is 4e3 to 3e5 times ambient: not the case
of k below the difference step. The acceptance test stops at its tolerance (step up to 6e-7), not at round-off; that
this is the cause is not tested.

Jets and wakes were **not evaluated**: the script's own check that its terms add up to the solver's residual stopped on
the momentum balance (1.5e-7 against 1e-9; its scale leaves out the face fluxes). Nothing was changed.

### 9c. k-omega, all four flows with an accepted solve: **measure (1) fails** (`..._residual_detail.py` and its log)

The counts and maxima of (1) to (3) on the four flows are also in `validation/turbmom_b1d_solver_free_residual_kw.log`
(the round wake is left out: it has no accepted solve to evaluate).

(2) is at most 2.9e-6 and (3) at most 2.1e-6 on every accepted solve: those two pass. (1), limit 1e-4, fails as follows
(both starts run; momentum equation in every case). "Edge" is the distance at which the velocity is within 1 % of its
free value; "terms" is the size of the momentum terms at the worst node over their largest value in the layer.

| flow | failing solves per start | where the worst node sits | terms there | worst (1) on 400 / 800 / 1600 / 3200 |
|---|---|---|---|---|
| mixing r = 0.3 | 4 of 12 | 0.9 to 1.6 edges | 6e-6 to 8e-5 | pass / 2e-3 / 4.7e-2 / 2.9e-3 |
| plane jet | 4 of 11 | 2.0 to 2.9 edges | 5e-24 to 7e-7 | 1.7e-2 / 6e-4 / 2e-3 / 2.3e-4 |
| round jet | 1 of 12 (start 1), 0 (start 2) | 5.3 edges, one node | 8e-29 | pass / 1.1e-4 / pass / pass |
| plane wake | 7 and 8 of 12 | 1.5 to 2.7 edges | 2e-23 to 3e-6 | 7.9e-3 / 6.6e-3 / 5.7e-3 / 7.4e-3 |

- **It does not fall steadily with the grid.** In the plane wake it stays near 6e-3 to 7e-3 and the number of nodes
  above the limit grows from 38 (800) to 99 (3200). In the mixing layer and plane jet it goes up and down.
- A tighter tolerance on the same grid lowers it, not always below the limit (mixing 4.7e-2 to 1.3e-3, plane wake 5.7e-3
  to 1.1e-3, plane jet at 800 6e-4 to 9e-6).
- The failing solves include grids of accepted pairs.
- **The criterion written beforehand failed.** The judge's reading of the failures (`judge/b1d_free_kw_gate.md` on the
  session branch; its further corrections, not repeated here): neither round-off nor an unsolved equation, Newton stops at
  its tolerance, and further corrections move S by at most 2e-8 of the limit.
- **Round wake** (unscored): no accepted k-omega solve, so nothing to evaluate.

## 9d. Are k, omega and nu_t positive before any clip? (line numbers of `b1d_free.py`, `f6d1676b...`)

Unknowns: k, omega, or nu~ (S-A). The residual and the residual test (line 438) use k and nu~ as they are, and omega as
`max(omega, 1e-30)` (line 187; the eddy viscosity, line 134, the same). If omega >= 1e-30 everywhere, nothing is clipped.

| path to an accepted or check solve | what it does to k, omega, nu~ | sign |
|---|---|---|
| start profiles (line 550) | a positive core value inside, the positive ambient value outside | positive |
| ambient values (line 721) | omega = 1e-(2+j)/L, nu = 1e-(3+j) max nu_t, k = nu omega | positive while max nu_t > 0 |
| new grid or domain (line 609) | linear interpolation, end values held | positive from positive |
| Newton, plain, damped and tenfold tighter (lines 331, 332, 863) | new >= 0.2 old, at most 5 old + 0.2 max | keeps the sign |
| march (lines 473, 543) | ends set to ambient; result floored at half the ambient value | positive |
| failed march step, singular step (lines 536, 699) | the state before is put back | unchanged |
| warm-up (lines 426, 427; not on the scored path) | floored at half the ambient value | positive |

So in exact arithmetic no path gives a negative or zero value. **Not excluded by construction:**

- exact 0 by floating-point underflow (several hundred Newton steps in a row that each hit the 0.2 floor at one node);
- 0 < omega < 1e-30, where the residual would be that of 1e-30 and not of the state.

**Would the residual test pass such a node?** Reasoning, not tested. A single node with k or nu~ at zero between positive
neighbours takes a diffusive flux from them and no sink, so its scaled residual is of order one and the solve is not
accepted. A **patch** of neighbouring zeros is different: k = 0 (nu~ = 0) solves its own discrete equation there (no
diffusivity, no production, no advection), so the residual test can pass it. Only a look at the signs excludes that.

**Measured.** `validation/turbmom_b1d_solver_free_positivity.py` and its log: accepted states off the rows (mixing r = 0.3; jets and
plane wake with one constant changed), 24 runs: **no** node value of k, omega or nu_t at or below zero, none under the
floor; smallest ratios to ambient k 0.60, omega 0.67, nu_t 0.07. A sign-only
replay of the scored solves is prepared (`tools/b1d_free_signs.py`, counts only) and **has not been run on a row**.

## 10. Disclosures on rows seen in development

**The r = 0.6 k-omega change of 4.2e-4 (400 to 800 intervals).**
- Source: this branch's SPEC verification run (`..._spec.py`), launched 2026-12-22 14:21 UTC at commit `4d49a150`, solver
  file `f6d1676b...`; log committed 18:20 UTC at `2c586d6a`. Both starts print the same change.
- No spreading rate of r = 0.6 k-omega was printed or seen: the log holds relative changes, and the cache entry of an
  unconverged start holds no value. The row was also solved by the trace of section 1c (start 1, to 3200; no S printed).
  To answer this I printed the r = 0.6 block of the committed log again (changes, steps and residuals only).
- **Earlier logs already showed it** (reported by the coordinator; not opened here): logs committed from 2026-12-21
  23:29 UTC on (`45a94948`, `5a9207c7`, `10c43a69`) show r = 0.6 k-omega solves with about the same change.
- The rows' limit is SPEC section 4's (`min(0.1 %, a fifth of the band)`), not chosen from this number; the run limit
  2e-4 was in the plan before the run. **But** the r = 0.5 and 0.55 check at 1e-3 was set up knowing that 4.2e-4 lies
  inside it. It used 1e-3; I have not read the band file, so whether the row's own limit is smaller was not checked. The
  second code's raised march limit (r = 0.65 and 0.85) has no connection with it.

**Seen by accident, 2026-12-22 about 16:25 UTC, noticed only now:** while looking at the format of the compare cache, my
command printed its first entry: the **S-A spreading rate of the plane jet (a scored row)** at fixed ambient level j = 3,
start 2, from both codes. It is not repeated here. The solver file was final before it; no solver, start, limit or stop
test was changed after it.

**Manufactured orders** (section 4): judged (`judge/b1d_solver_free_diffcheck.md`); no further work on them.

**Round wake (reported, not scored; SPEC section 1) solved outside the SPEC run.** The five scored free-shear rows are the
plane jet, round jet, plane wake and mixing r = 0 and 0.6; the round wake and r = 0.9 are reported only. The residual check (section 9a, `..._residual.log`, committed) ran
round-wake S-A and SST with the published constants; its own heading said "off the rows". Seen from it, by this session
and, as the summary "all five flows pass", by the coordinator: the run status, the number of accepted solves, counts
above each limit, the largest residual and correction ratios with node and grid, and the correction's shift of S as a
fraction of the run limit. No S, width or length. The round-wake sweep (section 3) at m = 0 and 1 is the plane wake (a scored row) and
the round wake with published constants: its statuses were seen (k-omega and SST), no S. The positivity check of 9d had not
reached the round wake when it was stopped and the flow taken out; its printed ratios are all from mixing r = 0.3 and
from altered-constant cases.

## 11. Replays: crashes in the sparse solver

During the replays at `6b64fb3e` (2026-12-22/23, AVX-512 container, numpy 2.5.3, scipy 1.18.1) Python died three times
with a segmentation fault inside scipy's `_superlu` (dmesg: `python3[PID]: segfault at ... in _superlu.cpython-313-
x86_64-linux-gnu.so`, PIDs 2948, 2946, 9409). `multiprocessing.Pool` replaces a dead worker but loses its case and then
waits for ever.

| case | where it died | run alone |
|---|---|---|
| spec, plane jet k-omega start 1 | in the pool | died once more (PID 9409), then three runs finished; identical to the log |
| compare, plane jet k-omega j = 3 start 1 (by the order of the queue) | in the pool | finished, identical to the log |

So the crash comes and goes on the same input: it is **not** tied to a case. Two runs that finished gave identical entries.
Its cause is not known (library or machine). A crash ends a solve loudly; it has not been seen to change a number.

**What the three crashes have in common.** All three fault on the same instruction: file offset `0x4a199` of
`_superlu.cpython-313-x86_64-linux-gnu.so`, inside `dcolumn_bmod` (SuperLU's supernodal column update), reading from an
address computed from index arrays (three different wild addresses; kernel error 4, 5, 4). No out-of-memory line in the
kernel log; free memory was about 13 to 14 GB when looked at (not recorded at the crash instants); stack limit 8192 kB.
All three happened with four to six solving processes on four cores; a process alone on the machine has not been tried,
so load is neither shown nor excluded. Reported by the coordinator, not checked here: the rotation-corrected column had
"failed to factorize matrix" from the same library, repeated once under the rule. The cause is not known.

**Could the same fault give a wrong finished answer instead of a crash?** Two things speak against it; neither is a
proof about SuperLU. (1) Acceptance does not rest on the factorisation: the scaled residual is evaluated from the
discrete equations and the Jacobian entries, not from the LU factors (`b1d_free.py` lines 438 to 458), so a state that a
corrupted solve produced is accepted only if it satisfies the equations to 1e-8. (The step half of the test and the
Newton path do use the factors.) (2) Repeats are bit-identical: of the entries finished in both these replays and the
earlier runs from the same source files on 2026-12-22 (same machine class), 35 of 35 (spec), 125 of 125 (compare) and
4 of 4 (round-wake sweep) are exactly equal, values, histories and step and residual numbers included; two further runs
of the plane-jet k-omega case that had crashed agree exactly with each other. Counted by script, no value displayed.

**Later (2026-12-23):** a matrix with a column that has no pivot reproduces both the abort and segfaults in SuperLU,
and the solves do produce such matrices: `splu_breakdown.md` (guard ruled go with conditions,
`judge/b1d_splu_guard_gate.md`; C5 there binds any later scored run).
**The scripts that install it** (directly or by importing one that does): `offrow`, `positivity`, `residual`,
`rowlimit`, `exact`, `serr`, `mms`, `mms_limiters`, `mms2`, `mms3`, `mmsfine`, `residual_detail`, `residual_kw`,
`second_high_r`. The log tag does not name it. The logs are identical with and without it wherever SuperLU did not abort
or crash. `spec`, `compare` and `roundwake` install it too and have not been replayed with it, so that is not shown for
their logs.
C5 as a rule: a later free-shear scored run names the guard in its reservation, installs it for every model alike, and
records its sha256 and how often each step fired.

## 12. Full replays at `6b64fb3e` (2026-12-22/23)

- Replayed OK by `tools/verify_logs.py`: exact, serr, mms, mms_limiters, mms2, mms3, mmsfine, offrow, second_high_r,
  residual, residual_detail, rowlimit; and residual_kw at `b4681024`.
- **spec:** every solve was made afresh. Its pool was stopped when only round-wake k-omega was left (section 11: it had
  lost a case and would have waited for ever), and the blocks were then compared one by one with the committed log
  (`tools/b1d_free_case.py`): **20 of 21 identical**, the header's solver tag the same. The lost case (plane jet k-omega,
  start 1) was run alone. The round-wake k-omega block was run on a second machine of the same class: identical. **So spec: 21 of 21
  identical.**
- **compare:** every solve afresh, the pool stopped before round-wake k-omega, lines compared one by one: **140 of 140
  identical** (139 from the pool, and the lost case run alone), the header's solver tag the same. The four round-wake
  k-omega lines were run on a second machine of the same class: identical. **So compare: 144 of 144 identical.**
- **round-wake sweep:** the old log came from an earlier solver file (`96f4a62e...`; header without a tag). Remade from
  the current one: **statuses 24 of 24 the same, 19 lines identical, 5 reason texts** (k-omega, first code, m = 0.25, 0.5,
  0.75, 0.9, 1). The new text was added in `2ffc6a8b`: after a failed check the run starts again from level 0 on a finer
  grid and the message gives the **last** failure. The solver also changed numerically in between (`7cef3b20`, the
  stricter acceptance test); on the first grid alone the current solver gives each old reason, so the five lines differ
  by what comes after it. No other log came from an old solver file. The new log was **assembled** from one process per
  case on two machines of the same class (`--case`; m = 0.75 from the second machine's reported lines), not written by
  one run of the plain command and not replayed by it.
- **Second machine class** (AVX2, emulated; `solver_free_avx2.md`): k-omega measure (1), which had already failed on
  AVX-512 (section 9c), changes its verdict in **4 of 94** accepted solves between the classes (1 fail to pass, 3 pass to
  fail; altered-constant jets and plane wake). No run or solve status changes and no limit is changed.
- **The residual logs' print was changed after CI** (AVX-512 AMD EPYC 9V45, run 51247375118: two largest values of order
  1e-11 sat at another node and grid than in the committed log). `..._residual.py` now prints a largest value under 1e-7
  as "below 1e-07", without digits or place; the limits (1e-4, 1e-4, 1e-5), the counts above them and the statuses are
  untouched. 1e-7 is 100 times under the tightest limit, and places move at values up to 4e-8 between classes. Both logs
  that use this print (`..._residual`, `..._residual_kw`) were remade; numbers quoted in 9a to 9c are from the first
  print. The CI runner on real AVX2 (AMD EPYC 7763) printed the same ten differing lines of `..._residual_detail` as the
  emulation, so the class logs rest on more than the emulation there.

## 13. Two findings of the audit of the scored rows (`judge/b1d_run4_audit.md`; not re-checked here)

- **SST's outer edge is not resolved on any grid.** Omega falls there over about 8 cells however fine the grid; the SST
  omega balance is off by 1 to 3.5 % on every grid, in the plane jet all of it at the edge (inside the layer it closes to
  1e-6). In the jets, S from the audit's resolved-edge run differs by 0.05 % or less. Section 9a's residual test does not
  see this: it shows that the discrete equations hold, not that the grid resolves the edge.
- **k-omega at r = 0 on 800 intervals** (the coarse half of the accepted pair) has a k-equation residual of up to 7.4e-3
  of the node's own largest term; S is not affected. Section 9c reports failures of measure (1) in momentum only: it
  covers the cases off the rows, and this is not one of them.


**Curved channels (wall solver).** SST's finer-grid solves and label there depend on the processor class (800 intervals
and finer); the accepted pair does not. See `nightly_drift.md` and the class log of `turbmom_b1d_solver_curved`.
