# Reset: what the equations themselves say, and exactly where they stop

Owner sandbox, 2026-12-13. Paper only; no model, no computation. Written after the owner's remark that the work had
left first principles. It had, at one step, named below.

## 1. Where the work left the equations
`fp1` to `fp3` are exact. They end with: the second moments of the fluctuations obey one linear equation driven by
the statistics of the nonlinear term `N_i = -d_j (u_i u_j - <u_i u_j>)`; everything unknown is in those statistics.
LOOP2 then replaced `N` by an invented picture (modes "replaced" at a rate and reborn with random direction). Every
loop from LOOP2 to LOOP14, and lines A to C, tested that picture or patches to it. None of it follows from the
equations. Their verdicts stand as records of a model; they are not steps of a derivation.

## 2. Exact statements about the nonlinear term (no assumption)
- E1. It is the divergence of a tensor, so it exerts no net force on the fluctuations as a whole.
- E2. Its work on the fluctuations is the divergence of a flux, `<u_i N_i> = -d_j <u_i u_i u_j>/2`: it moves energy in
  space and between sizes and directions and creates none.
- E3. With the pressure, it keeps the velocity divergence-free; the pressure it induces (the "slow" pressure) obeys a
  Poisson equation with source `-d_i d_j (u_i u_j - <u_i u_j>)`.
- E4. It has the symmetries of the equations: translations, Galilean boosts, rotations, reflections, and for
  negligible viscosity the two scalings of length and time.
- E5. Whatever it does, the resulting covariance must be realisable (positive semi-definite, Schwarz inequalities).
- E6. Its covariance is a fourth moment of the velocity. The equation for third moments brings in fourth moments, and
  so on: the chain never closes by itself. This is exact, and it is the closure problem.

## 3. What these force in the logarithmic layer
Take the layer where viscosity and the outer size are both out of reach, the stress is `u_tau^2`, and the only length
is the wall distance `y`. Then, with no model:
- F1 (scaling, E4). `dU/dy = u_tau/(kappa y)`, with `kappa` a pure number the symmetry does not give. Every one-point
  moment in units of `u_tau` is a pure number; every two-point function depends on separations over `y` only; the
  dissipation is `eps = u_tau^3/(kappa y)` when transport is negligible.
- F2 (budgets, E2, with locally isotropic dissipation and negligible transport, both leading-order statements that
  can be checked against simulation data). The pressure-strain terms are fixed exactly:
  `phi_11 = -(4/3) eps`, `phi_22 = phi_33 = +(2/3) eps`, `phi_12 = <v^2> dU/dy`.
  Pressure takes two thirds of what the shear puts into the streamwise motion and gives one third to each of the
  other two; and the pressure term in the shear-stress budget exactly cancels its production.
- F3 (identity, this session). `kappa^2 = eps/(S^3 y^2)`.

## 4. The gap, counted
At one point the logarithmic layer is described by four pure numbers: `kappa` and the three normal stresses over
`u_tau^2`. F2 gives four balance equations, but each brings its own unknown (three pressure-strain terms and the
dissipation), and F2 only says what values those unknowns must take once the four numbers are known. **Net: four
numbers, zero equations left.** To close, one needs the pressure-strain terms and the dissipation as functionals of
the state. By E3 the pressure-strain is an integral over the two-point field (the rapid part over the second
moments, the slow part over third moments), and by E6 the two-point equations contain the third moments. So the
undetermined object is not four numbers but **one function: the third-moment transfer in the two-point equations**,
universal in the scaled variables of F1. The exact constraints E1 to E5 restrict it (it conserves, it is
realisable, it is self-similar) and do not determine it. This agrees with the scout's reading: a further principle
is needed, and the equations alone do not supply one.

## 5. What can honestly be done from here, in order of how little is added
1. **Nothing added: rigorous bounds.** Upper bounds on dissipation (hence on friction) follow from the equations
   alone (Busse; Doering and Constantin). They are inequalities, and the known ones do not reproduce the logarithmic
   fall of friction with Reynolds number. Value: a floor of certainty, not a predictive rule.
2. **Nothing added: compute.** Direct simulation is the equations. It gives the four numbers and no rule.
3. **One principle added, stated as such.** Candidates that are principles and not pictures: a systematic,
   parameter-free renormalised expansion of the third moments (Kraichnan's DIA, Kaneda's LRA) applied in full to the
   self-similar two-point problem of F1, not through a cartoon of it; or an extremum principle with a derivation of
   why the flow should obey it. Each must be labelled an assumption, and tested blind.
4. **Checkable now, with no model:** F2. Committed channel and pipe simulations contain the pressure-strain and
   dissipation budgets; whether `phi_22 = phi_33 = (2/3) eps` and `phi_11 = -(4/3) eps` hold in the logarithmic
   layer, and how the departures fall with Reynolds number, tests the two leading-order statements F2 rests on. This
   is an assumption test, not evidence for any law.

## 6. What must not be said
That the hand-over model is derived. That any constant in it follows from the equations. That the Karman constant
has been explained: F3 restates it; it does not predict it.
