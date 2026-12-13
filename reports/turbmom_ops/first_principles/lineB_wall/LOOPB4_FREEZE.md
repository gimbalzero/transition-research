# LOOPB4: the foot of a height-localised eddy in the real mean shear (derivation and freeze)

Owner sandbox, line B (wall), 2026-12-13. Screen-grade. Committed and pushed before `fpB4_localised_foot.py`
exists. NOT BLIND: the measured slopes (-0.907, -0.422, ratio 0.465) were seen in LOOPB2.

## What changes from LOOPB2
LOOPB2 failed on V2: the eddy was an inviscid plane wave in the uniform shear of its home, and its foot was too
strong and had `ww = uu`. Here the plane wave is replaced by a mode localised in height, evolved by the linearised
Navier-Stokes operator about the **measured mean profile** of the channel at `Re_tau = 5200`, with its viscosity.

## Derivation

Exact: per wall-parallel Fourier mode `(kx, kz)` the linearised equations about `U(y)` reduce to the
Orr-Sommerfeld and Squire equations for `(v, eta)` with `v = dv/dy = eta = 0` at both walls (as fp2; the scheme is
re-coded here because fp2 runs on import, and is checked on Orszag's eigenvalue). Wall blocking, the image pressure
and the mean-profile curvature are all inside this operator; no tangent-shear approximation (W1) is left.

Exact correspondence used: for the **uniform-rate** hand-over (replacement at rate `sigma`, age weight
`exp(-lambda t)`), the age-weighted renewal average of a linear evolution equals the steady covariance of the same
linear system with momentum damping `(sigma + lambda)/2` and delta-in-time forcing with the covariance of the
births: `integral exp(-(sigma+lambda) t) e^{Lt} Q e^{L^H t} dt` solves `(L - d) X + X (L - d)^H + Q = 0`,
`d = (sigma + lambda)/2`.

Closure assumptions:
- Y1. Uniform-rate form, since the coupling rate has no linear-operator form: `s = 0.32`, `lambda = 0.228` (LOOP2
  values, wall-free). The rate belongs to the eddies and scales with the local shear (LOOPB1 W4):
  `d(y) = (s + lambda)/2 * |dU/dy|`, entered as a momentum damping `-d(y) u` (in the `v` equation
  `-[D(d Dv) - K^2 d v]`, in the `eta` equation `-d eta`).
- Y2. Birth of an eddy of wavenumber `k0` at home height `y_h` (from the lower wall), `k0 y_h = c*`: velocity forcing
  `a exp(-(y - y_h)^2/(2 w^2)) exp(i ky (y - y_h))`, `a` perpendicular to `k = (kx, ky, kz)`, `|k| = k0`, directions
  isotropic over the sphere, both polarisations. Width `w = y_h/2` (the eddy fits between the wall and twice its
  home height). The `(v, eta)` projection makes the birth solenoidal.
- Y3. Scale-free family as LOOPB2 (V3). Then `d(uu+)/d ln y = -rho_uu(y)/Z` with `rho` the response of the
  **largest** eddies and `Z = integral rho_uv d ln y` of one eddy over the lower half-channel (exact only for a pure
  log layer). Largest eddies: `y_h = 0.5 delta`.
- `c* = 1.648` as in LOOPB2 (from the failed LOOPB1 chain; `c* = 3` reported).

## Numerics and self-checks (frozen)
Chebyshev collocation, `N = 200` (refined 300); 10 x 12 directions (refined 14 x 16); lengths in `delta`, velocities
in `u_tau`, `Re = Re_tau = 5186`; mean `U+` and `dU+/dy+` from the Lee-Moser mean file, spline-interpolated,
symmetric about the centreline.
- S1. Orszag: Poiseuille, `Re = 10000`, `kx = 1`, `kz = 0`, no damping: `c = 0.23752649 + 0.00373967i` to 1e-6.
- S2. Wall-free limit: Couette profile `U = y` (unit shear), `Re = 2e5`, `k0 = 12`, home at the centre, `w = 3/k0`,
  `d = 0.274`: stresses integrated over the gap give the LOOP2 ratios (0.520, 0.156, 0.324, 0.114) within 8%.
- S3. Refinement changes the scored ratio by less than 2%.

## Scored
Window `0.042 <= y/delta <= 0.15` from the lower wall; means over the window in `ln y`.
- **B4-a:** `mean rho_ww / mean rho_uu` within 30% of the measured slope ratio 0.465.
- **B4-b (separately):** `-mean rho_uu / Z` and `-mean rho_ww / Z` within 40% of -0.907 and -0.422.
- PASS of either only with S1-S3. Reported: `y_h = 0.3 delta`; `w = y_h/4`; `c* = 3`; the profile `rho(y)`.

## Rivals and weak points stated in advance
- The window (`y/y_h` 0.08 to 0.3) is inside the birth envelope (`w = y_h/2`), so the "foot" is partly the birth
  itself, which is isotropic: this pulls the ratio toward 1 whatever the dynamics do. `w = y_h/4` shows how much.
- Strong shear near the wall turns any `v` into streaks; a ratio below 1 may be plain lift-up (any linear model,
  e.g. resolvent analysis with an eddy viscosity, gives streaks), not the hand-over.
- The home height of the largest eddies and the width are choices of order one; a pass that does not survive the
  reported variants is not a pass in substance and will be said so.
