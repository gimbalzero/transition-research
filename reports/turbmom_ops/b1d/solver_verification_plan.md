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
