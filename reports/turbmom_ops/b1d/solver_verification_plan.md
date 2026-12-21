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
