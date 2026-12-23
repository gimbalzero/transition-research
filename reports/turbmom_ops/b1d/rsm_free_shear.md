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

- **The flows themselves.** Plane jet, round jet and plane wake have no parameter, so any solve of them is a row's. Their
  earlier grid differences (400/800: 4.9e-4, 3.6e-4 for the jets) are unexplained and the plane wake did not solve.
- **A second code** for free shear (to be asked for). Off the rows it can cover only those two cases.

## Cold starts: a march on the transport equations only (round wake, mixing layer r = 0.3)

`src/turbmom/b1d_ssglrr_free.py` (new; the layer module unchanged) puts the time derivative on the omega, normal-stress
and shear-stress equations, the last paired with r12, and solves momentum, F and the wake's constraint in every step. It
refuses the frozen inputs. Log: `validation/turbmom_b1d_ssglrr_free_march.log`; no S or width printed.

- **The iteration is solved for these two:** from both of SPEC's starts, every stage of the procedure converges, in
  seconds; the round wake, which did not solve before, included. Both starts give the same answer (difference 1e-14 or less).
- **The grid does not settle, so both are "unconverged".** From 1600 to 3200 cells S still changes by 1.1e-2 (round
  wake) and 8.1e-4 (mixing layer), against 2e-4 in the plan and 0.1 % for a row. The round wake's changes fall slowly
  (4.7, 3.0, 2.0, 1.4, 1.1 %). Node residuals are 1e-9 or less, so this is discretisation, not iteration. The likely
  cause, not tested, is the sharp outer edge of the layer at small ambient values, which the smooth manufactured fields
  do not exercise.

So the jets and the plane wake would likely converge in iteration with this march, but whether their grids settle is not
known and cannot be studied off the rows.
