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
