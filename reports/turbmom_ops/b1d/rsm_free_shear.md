# SSG/LRR-omega free shear: cause of the manufactured-solution failure

Off the rows: no row solved, no S of the model computed. Script and log: `validation/turbmom_b1d_ssglrr_free_cause.py`,
`.log`. Solver `src/turbmom/b1d_ssglrr_layers.py` unchanged. This updates the free-shear table of `baseline_rsm.md`
section 12; nothing there about the rows changes: free shear stays "not run" for this column.

## Cause

**The damped iteration, not the equations, the boundary treatment or the axis terms.** Started at the exact made fields,
the solver's damped iteration does not converge for the round jet and both wakes, while undamped Newton does, at second
order. The coloured finite-difference Jacobian agrees with a dense central one (mismatch at most 6e-7). At the made
fields of the jets and the mixing layer the Jacobian has eigenvalues of positive real part (up to 1.3), so damping by
1/dt on every equation is not a stable march there and passes near a singular matrix when dt is near the inverse of such
an eigenvalue. That this is the whole path of failure is an inference from those two facts, not traced step by step (the
plane jet has such eigenvalues too and converges). A time derivative on the transport equations only would not cure it:
a trial found unstable eigenvalues in that form as well (not in the log).

## Manufactured solutions (n = 100, 200, 400, 800; pass line of `solver_verification_plan.md`)

| flow | from two starts 2 % off the made fields |
|---|---|
| plane jet, round jet, plane wake, mixing layer r = 0.3 | pass: errors 1e-4 or less on 800, order 1.9 to 2.0, two starts agree to 5e-14 |
| round wake | **the two starts do not give the made solution**: they differ on 100 cells and reach another solution on 200 to 800. From the made fields, or 0.2 % off: second order, 3.9e-4 on 800 |

So the discretisation is second order for all five, and the round-wake form of the made problem has more than one
discrete solution. Largest node residuals at the solutions are 3e-11 or less.

## Laminar and free stream

- Constant eddy viscosity, momentum only, against the exact similarity solution: all five within 1e-4 (plane jet and
  wakes on 800 cells; round jet and mixing layer on 1600: 9.3e-5 and 4.0e-5).
- A uniform free stream with omega_e > 0 is not an exact solution of these similarity equations (dissipation remains),
  so no free-stream preservation check is possible; SPEC section 4's ambient sequence is what handles it.

## Not done

- **The flows themselves.** Plane jet, round jet, plane wake and round wake are frozen inputs. The earlier grid
  differences of the jets (400/800: 4.9e-4, 3.6e-4) are unexplained and the plane wake did not solve; they can be
  studied with the altered model of `rsm_free_altered.md` only.
- **A second code**: a layer 3 session is writing it (mixing layer r = 0.3; the altered model for jets and plane wake).

## Cold starts: a march on the transport equations only (mixing layer r = 0.3)

`src/turbmom/b1d_ssglrr_free.py` (new; the layer module unchanged) puts the time derivative on the omega, normal-stress
and shear-stress equations, the last paired with r12, and solves momentum and F in every step. It refuses the frozen
inputs. Log: `validation/turbmom_b1d_ssglrr_free_march.log`; no S or width printed. From both of SPEC's starts every
stage converges, in seconds, to the same answer; **the grid does not settle**, so it is "unconverged": see below.

## Grid convergence (mixing layer r = 0.3)

`validation/turbmom_b1d_ssglrr_free_grid.py`, `_grid.log`, 200 to 25600 cells. The observed order of S is about 0.4 on
the fine grids, not 2; the largest changes of f and k sit at one place, about 0.67 of the 1 % edge distance; omega and
every normal stress stay positive. An order below one at a fixed place points to a front there (not yet shown).

## Disclosure: the round wake is a frozen input, and was solved

`frozen_inputs.json` lists `round_wake` (reported, not scored). I read only the first six entries of its list and called
the round wake off the rows. With the published model it was solved several times on this branch (the march and grid
studies). **No S, width or profile was printed or stored** (logs hold statuses and relative differences); the values
existed only in memory. It is stopped, the module now refuses it, and the round-wake parts of the march and grid logs are
withdrawn (they remain in the history at ab99e97c). The second-code session noticed the conflict before solving it. The
manufactured-solution and constant-viscosity checks of the round-wake form use made sources or no turbulence model.

## The altered model on jets and wakes (`turbmom_b1d_ssglrr_free_altered.log`)

Says nothing about a row. 100-cell procedure, then 200 to 3200 cells, both starts:

| flow | starts | grid, against 2e-4 |
|---|---|---|
| plane jet | both, agree to 1e-15 | settled from 800 cells |
| round jet | the tenfold start only; **the first start fails at level 0** | settled at 1600 (change 6.7e-6 at 3200) |
| plane wake | both, agree to 4e-15 | not settled: 3.7e-3 at 3200, falling by 0.71 per doubling |
| round wake | both, agree to 1e-15 | not settled: 1.5e-2 at 3200, falling by 0.75 per doubling |

omega and the normal stresses stay positive; node residuals 2e-10 or less. So the march does the cold starts except one
(round jet, weaker start), and the open problem is the wakes' (and the mixing layer's) grid convergence.

## Closing status: not run, not verified

The time for this work ended with the publication of the wall rows. Free shear rows stay "not run: not verified" for this
column. Found: the manufactured failures were the damped iteration; a march on the transport equations does the cold
starts (except the round jet's first start, altered model); the jets' grids settle, the wakes' and the mixing layer's
converge at order 0.4 to 0.5. **The one test asked for, whether clustering the cells at the solution's front (or making
the front's position an unknown) restores regular second-order convergence, was not carried out**: the layer code assumes
uniform cells and was not rewritten. The front explanation is therefore a hypothesis.
