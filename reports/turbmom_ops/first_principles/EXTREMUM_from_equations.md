# What extremum principle the equations give, derived (and what they do not give)

Owner sandbox, 2026-12-13. Paper derivation with one numerical check (`fp21_bound_check.py`). No model. Citations are
from memory and marked so in the paper register; none of this is claimed as new.

## Result in one paragraph
The Navier-Stokes equations do yield an extremum principle, and it can be derived in a page: the dissipation (hence
the wall friction) of any flow between moving plates is **at most** a number fixed by the plate speed and gap alone.
It is an inequality. The equations do not yield the statement that turbulence *attains* an extremum, and the data
say it does not: the measured friction is some hundreds of times below this bound and falls with Reynolds number,
while the bound does not. The reason is exact and is given in section 3. The one extremum principle that does select
the turbulent state is of a different kind (section 4) and needs a hypothesis about chaos, not about fluids.

## 1. Derivation of the bound (plane Couette flow; every step exact)
Plates at `y = 0` (at rest) and `y = H` (speed `dU` along `x`), viscosity `nu`, incompressible, periodic in `x`, `z`.
Write the velocity as `u = phi(y) x^ + v`, with any profile `phi(0) = 0`, `phi(H) = dU`; then `v` vanishes on both
plates and is divergence-free. Averages below are over the volume, per unit plate area where integrated in `y`.

1. Momentum equation for `v`, multiplied by `v` and integrated (pressure and advection terms integrate to zero by
   incompressibility and the boundary conditions):
   `(1/2) d|v|^2/dt = -nu |grad v|^2 - int phi' v1 v2 - nu int phi' d_y v1`.
2. Identity: `|grad u|^2 = |grad v|^2 + 2 int phi' d_y v1 + int phi'^2`.
3. Eliminate the cross term between 1 and 2:
   `nu |grad u|^2 = nu int phi'^2 - { nu |grad v|^2 + 2 int phi' v1 v2 } - d|v|^2/dt`.
4. Long-time average (the last term vanishes for bounded energy). With `eps` the mean dissipation per unit mass,
   `eps H = nu int phi'^2 dy - <Q_phi[v]>`, `Q_phi[v] = nu |grad v|^2 + 2 int phi' v1 v2`.
   This is exact for every admissible `phi`.
5. If `phi` is such that `Q_phi[v] >= 0` for **every** divergence-free `v` vanishing on the plates, then
   `eps H <= nu int phi'^2 dy`. The best such `phi` gives the extremum principle:
   **`eps <= min over phi with Q_phi >= 0 of (nu/H) int phi'^2 dy`.**
6. An explicit admissible `phi`: `phi' = dU/(2 delta)` in a layer of thickness `delta` at each plate, zero between.
   In the lower layer `|v_i(y)| <= sqrt(y) (int_0^delta |d_y v_i|^2)^(1/2)` (the plate condition and Schwarz), so
   `int_0^delta |v1 v2| dy <= (delta^2/4)(|d_y v1|^2 + |d_y v2|^2)` and
   `|2 int phi' v1 v2| <= (dU delta/4) |grad v|^2`. Hence `Q_phi >= 0` when `delta = 4 nu/dU` (possible when
   `dU H/nu >= 8`). Then `int phi'^2 = dU^2/(2 delta)` and

       eps <= dU^3 / (8 H),      equivalently      (u_tau/dU)^2 <= 1/8.

   (Published refinements using incompressibility lower the constant by about a factor of ten; the form, a constant
   independent of Reynolds number, does not change.)

Check: `fp21_bound_check.py` evaluates `(u_tau/dU)^2` in six committed Couette simulations.

## 2. The general form
The same argument with a general auxiliary functional in place of `|v|^2/2` gives: for any quantity `Phi`, the
long-time average over any solution is at most `inf over V of sup over states of (Phi + dV/dt along the equations)`.
For finite-dimensional systems this bound is known to be sharp: it equals the largest average over all invariant
states of the equations.

## 3. Why the equations cannot turn the inequality into an equality for turbulence
- In step 5 the only property of `v` that is used is that it is divergence-free and vanishes on the plates. The
  field that makes the bound tight satisfies the one integral balance of step 4 and none of the rest of the
  equations. The gap between bound and flow is exactly the information in the equations that the bound discards,
  which is the hierarchy of section 2, statement E6, of `RESET_first_principles.md`.
- Where the bound is sharp (section 2), the state that attains it is an invariant state of the equations with the
  largest average. The equations have many invariant states (laminar flow, unstable steady and periodic solutions,
  the turbulent state). An extremum over all of them picks the most extreme one, not the one that is observed. So
  "turbulence maximises dissipation" (Malkus) is not a consequence of the equations; it is a hypothesis, and the
  check shows it is false as an exact statement for this flow.
- Its companion, "the mean profile is marginally stable", is also a hypothesis; the measured turbulent mean profile
  of a channel is linearly stable.

## 4. The extremum principle that does select the observed state
For a chaotic system with uniformly hyperbolic dynamics, the observed (time-average) statistics are those of the
invariant measure that maximises `entropy rate minus the sum of the positive Lyapunov exponents` (the variational
principle for the Sinai-Ruelle-Bowen measure). Carrying it to turbulence requires the hypothesis that the flow
behaves as such a system (the chaotic hypothesis). It is exact under that hypothesis and involves no fitted
number, but its ingredients (entropy rate, Lyapunov spectrum of the full flow) are as hard to obtain as the
solution itself. It is the honest form of "the fourth principle": typicality, not optimality.

## 5. What this means for the project

*Correction (27 December 2026, `reports/turbmom_ops/judge/push_exact_laws_pairs_derivation.md`): adding component budgets doesn't tighten the bound; their trio terms are free.*
- An extremum principle cannot be derived as the missing closure. Any use of one (maximum growth in LOOP2 to
  LOOP12 included) is a hypothesis and must be labelled so.
- What can be derived are **inequalities with more of the equations kept**: each exact constraint added to step 5
  (the mean momentum balance, the component budgets of F2, realisability) tightens the bound. That is a program
  with a guaranteed direction and no guessed physics: bounds on the four log-layer numbers from the exact
  constraints. Whether such bounds can ever be tight enough to be useful is not known; the published ones for
  friction are not.
