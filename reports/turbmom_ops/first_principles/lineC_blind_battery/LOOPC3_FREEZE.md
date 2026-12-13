# LOOPC3 freeze: flow 2, transverse shear made from rotation plus plane strain (HOM20)

Line C sandbox, 2026-12-13. Screen-grade. Model, rate rules, numerics, scoring and what has been seen: sections 0 to
5 of `LOOPC2_FREEZE.md`, unchanged. Written and pushed before any solver exists and before the stresses are opened.

Leuchter et al. (1989-1991): a flow in solid-body rotation `Omega = 17 /s` passes through a duct that adds plane
strain `D = 17 /s`; the sum is a uniform shear in the transverse plane, `dU3/dx2 = S = 34 /s`, all other gradients
zero (laboratory axes). `U = 10 m/s`, 13 stations to `St = 2.25`, `t = x/U`. In the laboratory frame this is plain
shear acting on grid turbulence: velocity along `x3`, gradient along `x2`, the duct axis `x1` is the spanwise
direction of the shear.

- Initial state: I1 with the nominal `(u^2 - (v^2 + w^2)/2)/q^2 = 0.159`. (The upstream solid-body rotation is
  assumed to have left the grid turbulence axisymmetric about the axis.) Printed, not scored: isotropic start.
- **Rule E (primary):** `sigma0 = 2.540 x 2 eps/q^2` from the file's `eps` and `q^2`. Nominal sheet values
  `q^2/2 = 0.262`, `eps = 16.2` give `sigma0 = 157 /s = 4.6 S`: ten times the Rule S rate.
- **Rule S (second verdict):** `sigma0 = 0.45 S = 15.3 /s`.
  The two rules differ by a factor of ten here, so this flow separates them.
- Scored (stations 2 to 13): `u^2/q^2`, `v^2/q^2`, `w^2/q^2`, `vw/q^2`.
- Response quantities (K2): `vw/q^2` and `(w^2 - v^2)/q^2`.
- Sign check on paper: `P_23 = -v^2 S < 0`, so `vw < 0`, consistent with the sheet's `eps = -S vw - ...`.
