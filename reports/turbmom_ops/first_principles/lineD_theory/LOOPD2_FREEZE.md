# LOOPD2 freeze: is the maximum-growth rate the long-time state of the coupling form? (invasion test)

Line D (theory), owner sandbox, 2026-12-13. Screen-grade. Written and pushed before `fpD2_invasion.py` exists.
Not blind: the LOOP2 and LOOP4 tables of `lambda(s)` and the Rogers-Moin and Tavoularis-Corrsin numbers have been seen.

## Derivation
Units: `S = 1`. Lumped, inviscid model (LOOP2, LOOP4): exact Kelvin modes; a mode with direction `n` is replaced by an
isotropic one at hazard `h(n)`; energy conserved in the event.

Exact within the model.
1. With the hazard fixed, the energy density over (direction, polarisation, age) evolves by a positive linear semigroup
   whose rebirth operator has rank one (all births come from one fixed isotropic distribution). The death flux then
   obeys a scalar renewal equation `D(t) = D0(t) + int_0^t K(b) D(t-b) db`, `K(b) = <h G surv>(b)`, and the long-time
   state is the renewal eigenstate with the growth rate `lambda` the unique real root of `int K e^(-lambda b) db = 1`
   (the Malthusian root; it dominates every complex root because `K >= 0`). These are the equations LOOP2 and LOOP4 solve.
2. The energy equation `d q^2/dt = -2 uv S` holds for every member (no dissipation, replacement conserves energy), so
   in any exponentially growing state **`lambda = 2 (-uv/q^2)`**. Maximising the growth rate over `s` is the same as
   maximising the shear-stress fraction. Consequence: `max_s lambda(s)/2` is a ceiling of the family (0.114 uniform,
   0.127 coupling); no selection rule for `s` can give more.
3. Selection as a long-time statement. Suppose every eddy lineage carries its own `s'` for ever (LOOP11's reading:
   `s` is a property of eddy size) and classes do not interconvert. Uniform form: each class grows at its own
   `lambda(s')`; the class distribution after time `t` is `w0(s') e^(lambda(s') t)`, which concentrates on
   `argmax lambda` with width `(|lambda''| t)^(-1/2)` (Laplace). So LOOP2's rule is the long-time state under these
   conditions, slowly. Coupling form: the hazard of a class-`s'` mode is `3 s' n.Rhat.n` with `Rhat` the stress of the
   **whole** population, which at long time is that of the dominant (resident) class `s`. A rare class `s'` then grows
   at `lambda(s'|s)`, the Malthusian root of step 1 with hazard `3 s' n.Rhat(s).n`. The long-time state must be
   uninvadable: **`s_E = argmax_{s'} lambda(s'|s_E)`**. LOOP4's rule instead maximises the diagonal
   `lambda(s|s)`. Since `d lambda(s|s)/ds = d1 lambda + d2 lambda`, the two coincide only if `d2 lambda = 0` at the
   point, which nothing guarantees.

Closure assumptions (not derived): the replacement form itself; that `s'` is inherited without change (no cascade
between classes); that the long-time state is reached (see the selection time below).

## What is computed
With the functions of `fp7_handover_selfconsistent.py` (loaded from its source up to the line `ok = True`, unchanged):
resident fixed points `Rhat(s)` on the LOOP4 grid; `lambda(s'|s)` for `s'` on 0.05 to 4.0 in steps of 0.01; the best
response `b(s) = argmax_{s'} lambda(s'|s)` (parabolic refinement); `s_E` from `b(s_E) = s_E` (linear interpolation in
`s`); the resident state at `s_E` (fixed point solved at `s_E` itself). Grids: 30 x 60 directions with 1500 steps,
and 45 x 90 with 2250.

Derived, reported with the verdict (not tests): `lambda''` at the maximum of each form and the time for the class
distribution to narrow to a standard deviation of 0.1 in `s`, `t = 100/|lambda''|`, against the total shear of the
data (Rogers-Moin `St` up to about 16, Tavoularis-Corrsin about 12, S-bend 1.6 per unit `s/h`).

## Self-checks frozen in advance
- C1. `lambda(s|s)` equals `2 (-uv/q^2)` of the fixed point within 1% at every converged `s` (step 2).
- C2. The diagonal maximum reproduces LOOP4: `s* = 0.45`, `lambda = 0.2531` within 1%.
- C3. `s_E` changes by less than 2% between the two grids.

## Frozen statement and criterion
Statement T: "LOOP4's maximum-growth rate is the uninvadable long-time state", i.e. `|s_E - 0.45| <= 0.05` (one step
of the LOOP4 grid).
- T PASS: C1-C3 hold, `b(s)` crosses the diagonal exactly once inside the grid, and `|s_E - 0.45| <= 0.05`.
- T FAIL: C1-C3 hold and `s_E` exists but differs by more than 0.05, or `b(s)` has no crossing or several (then
  the long-time state of the coupling form is not a single-rate state at all and this is reported).
Scored secondary comparison, whatever T: the resident state at `s_E` against the Rogers-Moin medians (0.552, 0.160,
0.280, 0.156; all four within 25%) and against Tavoularis-Corrsin (0.526, 0.188, 0.287, correlation coefficient
0.444; all four within 15%), the criteria of LOOP4 and LOOP10. No number is fitted. Whatever comes out is recorded in
`NOTES_D.md` with the assumption that broke.
