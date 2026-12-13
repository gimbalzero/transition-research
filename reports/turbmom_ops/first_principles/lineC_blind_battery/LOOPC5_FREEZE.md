# LOOPC5 freeze: flow 4, axisymmetric contraction without and with rotation (HOM12)

Line C sandbox, 2026-12-13. Screen-grade. Model, rate rules, numerics, scoring and what has been seen: sections 0 to
5 of `LOOPC2_FREEZE.md`, unchanged. Written and pushed before any solver exists and before the stresses are opened.

Leuchter & Dupeuble (1993): grid turbulence, with or without solid-body rotation about the axis, through an
axisymmetric contraction of constant strain rate. `A = diag(D, -D/2, -D/2)` plus rotation about `x1`:
`dU2/dx3 = -Omega`, `dU3/dx2 = +Omega`, `Omega = Omega0 U/U0`. Four configurations (files a to d): duct 1,
`D = 24 /s`, `Omega0/D = 0` and 2; duct 2, `D = 48 /s`, `Omega0/D = 0` and 1; `U0 = 8 m/s`.
`D(x)`, `Omega(x)` and `U(x)` are taken from the file's own columns (mean-flow inputs), linear between stations;
`t` is the integral of `dx/U`. The sense of rotation does not matter (the flow is axisymmetric).

- Initial state at the first station of each file: I1 with the nominal `(u^2 - v^2)/q^2 = 0.12`, the same for the
  rotating cases. Printed, not scored: isotropic start.
- Rate: Rule E, `sigma0 = 2.540 x 2 eps/q^2` from the file's `eps` and `q^2` columns (nominal `q^2/2 = 0.16`,
  `eps = 8.2`: `sigma0 = 130 /s`, three to five times `D`). `sigma0 = 0` where the file's `eps <= 0`.
  Rule S: not defined.
- Scored, per configuration, all stations after the first: `u^2/q^2` (the file gives `u^2`, `v^2` and
  `q^2 = u^2 + 2 v^2`, so there is one independent ratio).
- K2, per configuration: the change of `u^2/q^2` from the first to the last station.
- K2r, rotation effect, per duct: the difference of `u^2/q^2` at the last station between the rotating and the
  non-rotating configuration, in sign and within a factor between 0.5 and 2 (if the measured difference is below
  0.01, the model's must be below 0.02).
- Verdict: PASS only if K1, K2, K3 hold for all four configurations, K2r for both ducts, and K4. The four
  configurations are also listed one by one, and the two without rotation (irrotational axisymmetric strain)
  separately from the two with rotation.
