# B1D 1-D solver: verification plan (committed before the first solver run)

SPEC section 8. Tolerances are fixed here and are not changed to get a check through. Cases:
[`solver_cases.json`](solver_cases.json) (none is a row). Equations: [`solver_equations.md`](solver_equations.md).

## (a) Laminar exact solutions
Turbulence off, one resolution `n = 400`, every output of the flow: `|computed/exact - 1| <= 1e-4` (for `dUplus`,
which is zero in laminar flow, `|computed| <= 1e-4`). Exact solutions: parabola (channel, open channel, rotating
channel), Hagen-Poiseuille (pipe, rotating pipe, rough pipe), logarithmic annulus, linear and quadratic profiles
(Couette, Couette-Poiseuille), Dean's solution (curved channel), exponential solution (injection/suction),
compressible flow with constant viscosity (polynomial u and theta, bulk integrals by Gauss quadrature),
`f = 3 tanh^2(eta/sqrt(2K) + atanh(sqrt(2/3))) - 2` (sink).

## (b) Manufactured solutions
Smooth fields, source terms computed by the validation script's own statement of the equations (not by calling the
solver's residual). `n = 100, 200, 400, 800`. Pass: for every unknown, max-norm error relative to the field's maximum
at `n = 800` is below `1e-3`, and the observed order `log2(e_400/e_800) >= 1.8`. Every model planar and cylindrical;
also the azimuthal-momentum, transpiration, compressible and similarity (sink) terms.

## (c) Independent second code
`src/turbmom/b1d_second.py` (first planned under `validation/`), a different discretisation, written from `solver_equations.md` by a separate agent
that does not read the first code. Every verification case, all three models where the second code gets an answer.
Pass: every output agrees within `1e-3` relative (0.1%). Each code's own value must change by less than `2e-4` under
refinement; if not, the comparison is "not settled" and is not a pass.

## Free shear, check (a) (added before its first run)
Constant eddy viscosity `g`, momentum only: `S` against the exact similarity solution (jets `sech^2` and
`(1 + (eta/b)^2)^-2`, wakes Gaussian; mixing layers, which have no closed form, against a `scipy.integrate.solve_bvp`
solution at tolerance 1e-10). Pass: `|S / S_exact - 1| <= 1e-4`.

## Free shear: plan of checks (b), (c) and the SPEC run (committed before the first turbulence-model run)

Equations: [`solver_equations_free.md`](solver_equations_free.md). No model S of a row case is printed or logged: only
statuses, relative changes and relative differences (no domain width, length scale or eddy viscosity either).

**(b) Manufactured solutions.** `src/turbmom/b1d_free.py` with source terms from the validation script's own statement of
the equations. Forms: plane and round jet (`eta_e = 1`), plane and round wake (`eta_e = 2`, `S = 0.1`), mixing layers at
`r = 0.3` and `r = 0` (`eta_e = 1`). Models: S-A; k-omega and SST each with two field sets, "low" (large `w`, the two
limiters inactive, `kap' w' >= 0`) and "high" (small `w`, limiters active over part of the domain, `kap' w'` of the
other sign). `n = 100, 200, 400, 800` intervals. Pass, for `f`, `F`, `kap`, `w`, `n` and the wake `S`: max error
relative to the field's maximum below `1e-3` at `n = 800`, observed order `log2(e_400/e_800) >= 1.8`.

**(c) Second code.** `src/turbmom/b1d_second_free.py`, written by a separate agent from the two equation sheets only, with
a different discretisation. First: the constant-eddy-viscosity exact solutions of check (a), `1e-4`. Then, per model:
plane jet, round jet, plane wake, round wake and the mixing layer at `r = 0.3` (not a row), at **one fixed ambient
level `j = 3`** and the domain of SPEC section 4 (3 times the 1 % distance of level 0), from the first start. The level
is fixed so that the two codes solve the same boundary-value problem; the SPEC sequence may stop one code a level earlier
than the other. Pass: `S` agrees within `1e-3` relative, and each code's own `S` changes by less than `2e-4` under grid
doubling (else "not settled", not a pass).

**(d) SPEC section 4 run.** Every row flow (four jets and wakes, `r = 0, 0.6, 0.9`) and model, two starts, the full
ambient sequence, domain doubling, grid doubling and tolerance check. The limit is `1e-3` relative: the row's band is not
read, so `min(0.1 %, w/5)` is taken as `0.1 %` (a limit tighter than that would need `w < 0.5 %`). Logged: status, the
level and number of domain doublings, the grid, and the relative changes.

## Free shear, checks (b), (c) and the run procedure (committed before any further free-shear run)

**Disclosure.** Draft code had already printed S for some free-shear flows (listed in `solver_verification.md`). Nothing
below is taken from those values. The physics is SPEC section 4 ("Free shear") and `rows_f7_f5t.md` sections 2 to 4; the
numbers marked "chosen" are numerical choices of this solver, written into the draft before any S was printed.

**Output rule** (coordinator): no script or debugging run prints or logs S, a width, or any value S can be read from, for
either code at any grid. Printed: statuses, ambient level, residuals, observed orders and relative differences.

**Cases and models.** Plane jet, round jet, plane wake, round wake: the flows themselves (no parameter gives a non-row
case). Mixing layer: r = 0.3 (not a row). S-A, k-omega, SST.

**Run procedure** (both codes).
- Jets and wakes on the half domain with symmetry; mixing layer on the whole domain with F(0) = 0.
- Starts: SPEC's two (rows_f7_f5t.md section 3 item 5).
- Domain at level 0: 3 times the largest distance at which |U - U_edge| is 1 % of U_s. First guess 6 L0 and settled to
  2 % (chosen).
- Ambient sequence j = 0..8, edge values reset at each level from the current solution, on one grid, until S changes by
  less than the step-2 limit; else "cannot run". Then the domain doubled at the last level (at most three times).
- Grid: base n = 400 intervals, uniform (chosen), doubled up to 25600 until S changes by less than the step-2 limit;
  iteration tolerance tightened tenfold must change S by less than a tenth of it. Step-2 limit here: 2e-4 relative (this
  plan's refinement tolerance; the rows use SPEC's 0.1 %).
- Laminar: max nu_t / (U_s L) < 1e-4.
- A solve that still cycles after a sound fix is "unconverged". No limiter is smoothed and no stopping rule loosened.

**(b) Manufactured solutions** of the similarity equations of each model: plane and round jet form, plane and round
wake form, mixing form. n = 100, 200, 400, 800. Pass as above: max error / max field < 1e-3 at n = 800 and observed
order >= 1.8 for every unknown.

**(c) Second code**: the cases above, S agreement |S1 / S2 - 1| <= 1e-3, each code settled by its own refinement to 2e-4.

## Free shear: the two plans reconciled (at the merge; written after both MMS sets and a first SPEC run)

The two sections above were committed separately by two sessions. Where they differ:

| Item | Kept | Why |
|---|---|---|
| step-2 limit of the run procedure (1e-3 against 2e-4) | **2e-4** relative; tolerance check 2e-5 | the stricter one |
| codes compared (fixed level `j = 3` against each code's full procedure) | fixed level `j = 3` | both codes then solve one boundary-value problem. Not a tolerance; the full procedure is run by the first code under (d) |
| manufactured solutions | **both sets**, with one criterion | `turbmom_b1d_solver_free_mms.py`: smooth fields, `r = 0.3`. `..._mms_limiters.py`: limiters switched on and off, `r = 0.3` and 0. A failure in either stays a failure |

The first SPEC run of this branch used 1e-3 and is replaced.

### Disclosure: a numerics change after the first runs (criteria unchanged)
The first version of `b1d_free.py` set `f(0) = 1` in place of the momentum balance at the axis and `f(eta_e) = 0`. In
`r` that leaves a momentum source on the axis free: the round wake carried a first-integral constant of 29 % of the peak
flux and the round jet 3 % (plane flows: none). Constant eddy viscosity and both manufactured sets could not show it,
their exact solutions having no such source. Now: control-volume balances including the axis cell, `f(0) = 1`, no
condition at `eta_e`. Model equations and pass criteria are unchanged; all checks were re-run.

### The comparison of the two codes is a sweep (added before its first run)
Flows: the four jets and wakes; mixing layers at `r = 0.15, 0.3, 0.45, 0.75` (none is a row). Each with S-A, k-omega and
SST, ambient levels `j = 3` and `j = 4`, both starts. Pass per combination: both codes turbulent, each with grid change
below `2e-4` on at most 25600 intervals, `|S1/S2 - 1| <= 1e-3`. Logged: statuses and relative differences only.

## Free shear, second round (coordinator's six points; committed before any further solver change)

Unchanged: equations, limiters, SPEC section 4 starts, procedure, tolerances and stopping rules; every limit above; the
failing lines stay in the table. No S, width or length of a row case is printed, nor any ratio from which one follows
(the starting S is known, so no `S(t)/S(start)` either).

1. **First code's path to the solution** (only this may change): a time march (linearised implicit Euler, real time
   derivative, momentum with the eddy viscosity held, then the turbulence unknowns; positive source diagonal left out;
   step halved when a turbulence field changes by more than half), then the existing Newton. The change of each positive
   unknown is also measured against its local value (stricter than the present measure, never looser).
   **Goal:** every row flow and model that the second code solves, the first solves from both SPEC starts.
2. **Warm-up test:** the same jobs with the old warm-up and with the new path; report every status that differs.
   (History: seen at commit `f5bc6f0c`, not repeated with the present code; script and log since removed, see the page.)
3. **MMS A, round jet k-omega:** `n = 1600, 3200, 6400` as information; the limit at `n = 800` stays failed.
4. **MMS B, a "partial" set for k-omega** (stress limiter on over part of the domain): the fields of the "low" set with
   `w = a (2 - c)`, `c` the cosine shape of the set, `a = 1.5` (jets), `1.0` (wakes and mixing layers); limiter on over
   57 %, 41 % and 43 % of the domain (a property of the fields, computed before any solve). Pass as before: every unknown,
   error below `1e-3` at `n = 800` and order at least 1.8 from 400 to 800.
5. **Round-wake k-omega:** both codes over a sweep of the geometry index `m` from 0 to 1 (and of the ambient level);
   logged: which solves converge, and why the others stop. `m` between 0 and 1 is a numerical probe, never a result.
6. **Second code** (changed only by its own author agent): path used logged per k-omega case; a start seeded from SST is
   not one of SPEC's two starts and is reported apart; a step-count limit instead of the time limit; round-wake SST within
   25600 intervals, or why not.

**Departure from item 1, found while building (stated before the second-round runs).** The extra local-value measure of
Newton's change was tried and removed. At the fronts, nodes with `kap` about 4e-10 and `w` about 1e-5 of their maxima
jitter as limiter switches flip, at local changes of 1e-5 to 1e-2; with the measure, the r = 0.6 and 0.9 k-omega cases
could not converge although the global change is below 1e-8. (Third round: those states were not roots; "small residuals" was wrong.) The stopping rule is now
exactly the first round's. A guard against a turbulence field decaying to zero therefore rests on the laminar test, the
two starts and the second code.

Path as built: Newton from the present state; else a march (step capped or update under-relaxed in later stages, each
going on from the one before) followed by Newton.

## Free shear, third round (after the judge's audit of d1855ca3; committed before the changed solver is run)

**The fault.** `Layer.newton` clips a falling `k`, `w`, `n~` to 0.2 of its old value and measures the change after the
clip, relative to the field maximum; the residual is not tested. A front node driven to zero looks converged.

**Acceptance criterion** (all three models, every solve of every stage: level 0, ambient levels, domains, grids, tighter
tolerance, finer grids). Scale of an unknown at a node: `|value| + e`, with `e` the ambient value of that variable for
`k`, `w`, `n~`, 1 for `f` and `F`. A state is converged only if, in addition to the present test, at **every** node:
1. the full Newton step from the state (no pseudo-time, clip or damping) is below `100 tol` times the scale
   (`tol` = 1e-8, so 1e-6); and
2. the scaled residual `|R_i| / sum_j |J_ij| (|U_j| + e_j)` is below `tol` (1e-8).
A state that fails is not accepted: the solver goes on to the march and Newton again, and "unconverged" if that fails.
The two numbers are chosen before any run. The row's limit, the equations, limiters and starts do not change.

**Off-row demonstration** (limit 0.1 % relative, the rows' own): mixing layers at `r = 0.3` from both starts, and
`r = 0.05, 0.55, 0.65`; plane jet, round jet, plane wake with the k-omega limiter constant 7/8 replaced by 0.92 and by
0.80 (a probe, never a result). Printed: statuses, grid changes, scaled residual and step, and whether a second march
from the accepted state moves the answer (relative change only). S-A and SST on the rows must keep their values.

### Manufactured sets with a better source (judge's finding; committed before it is run)
With 64 points per control volume the source average is itself first order at a limiter switch. Re-run, k-omega "low",
"high" and "partial" on all six forms, and SST "high": source averaged over 4096 points per volume;
`n = 400 * 2^(i/4)`, `i = 0..8` (four per octave, 400 to 1600). Pass limits as committed: error below 1e-3 at
`n = 800` and order `log2(e400/e800) >= 1.8`. Printed beside, as information: the least-squares order over the nine
grids. The earlier logs and their failing lines are kept.

## Free shear, final solver change and final logs (committed before the change)
SPEC section 4 step 3 on main (992d1e9): a check solve (level 0, ambient level, domain, tighter tolerance) that fails to
iterate gives that grid no accepted pair; the whole procedure for that start repeats from level 0 on the next grid, up to
a checked grid of 25600; a failed tighter solve leaves the grid's ordinary value as a possible coarse half. A start that
fails step 3 by a moved value still gets its finer grids. Only named numerical failures (non-convergence, singular
matrix, non-finite values) become a status; anything else ends the run. `newton_step`, `scaled_residual` are reset before
every solve. Path only: a repeated pass (base grid above 400) uses a march budget scaled by `400/n` per stage, at least
1000 steps; a first pass, and every solve of a case without a failed check, is unchanged bit for bit (checked against
c6b4cb21). The 1e-6 step limit stays; "finer grid failed" may be a needless refusal (judge, finding 4).

**Final logs**, each with the solver files' sha256 in line 1: spec (step and scaled residual of every accepted solve),
compare (mixing layers at r = 0.05, 0.15, 0.3, 0.45, 0.55, 0.65, 0.75, 0.85, both sides of each scored r where the range
allows), off-row, exact, the manufactured logs, and `serr`: the error in S on the manufactured k-omega jets, plane wake
and mixing r = 0 (partial, high; SST high on the plane wake), source over 4096 points, `n = 400 * 2^(k/6)`, `k = 0..18`;
printed: the worst error in each octave and the order of S.

## Free shear, direct residual of converged solves (coordinator's request; committed before the run)

The acceptance test uses a difference Jacobian, so it can pass while an equation is unsolved where a variable is smaller
than the difference step. Check without a Jacobian, on every accepted solve (all stages and grids) of a SPEC run at
2e-4, both starts, S-A, k-omega, SST, **off the rows**: mixing layer r = 0.3; plane and round jet and plane wake with one
constant changed (S-A `CB1` = 0.12, k-omega `CLIM` = 0.92, SST `BE2` = 0.09); round wake (not a row) unchanged.

At each node and differential equation, with `R` the solver's residual and `T_k` its terms (written out again in the
script, which stops unless their sum equals the solver's residual): `big = max_k |T_k|` (momentum also the flux through
either face over the volume, `F` the two sides of its difference), `excess = max(|R| - 100 eps gross, 0)` with `gross`
the sizes subtracted to make `R`.

- (1) `excess / big` at the node; (2) `excess` over the largest `big` of that equation anywhere. Prescribed rows:
  `|R|` over the prescribed value (or 1).
- **Solved means (1) and (2) at most 1e-4 at every node of every equation.** Anything else is reported as it is, with its
  place; (2) above 1e-4 is a falsely converged state. In either case nothing is changed and the work stops at the report.

**Addition, fixed before its run** (after the first run stopped: mixing k-omega fails (1); measure (1), (2) and their
1e-4 are unchanged and those failures stay failures).

- *Self-check of the script.* It compares, node by node, the sum of the terms written out again with the solver's own
  residual, to stop a slip in the copy. In jets and wakes the solver differences the summed face flux once; the copy
  differences the diffusive and convective fluxes separately, so the two differ by rounding of the face fluxes. The first
  scale of that comparison held the terms but not the face fluxes, which the planned form (the wall branch's) includes.
  The scale is now terms + face fluxes over the volume. It is the script's test of itself, not the criterion.
- **(3), a separate measure** (the judge's for the wall solver): one full Newton correction `J^-1 R`, `J` by central
  differences with step 1e-6 of each value's own magnitude (`|f|+1`, `|F|+1` for `f`, `F`), size
  `max |correction| / (|value| + ambient value or 1)` as in the acceptance test. Above 1e-5 (the wall solver's held test)
  is a failure. Also printed, for information: how far that correction moves S, in units of the 2e-4 limit.
- S-A and SST on all flows first (one log), k-omega after (a second log).

## Free shear, the k-omega mixing layer beside r = 0.6 at the rows' limit (committed before the run)

The stall at 1600 intervals was traced under the verification limit of 2e-4. A scored row uses 1e-3 (or a fifth of the
band if that is smaller). Question: at 1e-3, does the frozen procedure end with an accepted pair on the neighbouring
ratios that stall (r = 0.5 and 0.55, off the rows), and what does it say about the finer grid? Both starts, the whole
procedure; printed: status, pair grids, finer-grid labels. No S. r = 0.6 is not solved.
