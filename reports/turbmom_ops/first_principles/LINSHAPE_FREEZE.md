# Freeze: the shape of the stress carriers from the linearised equations (owner sandbox, screen-grade)

Written and pushed before any code for it exists and before the blind spectra are downloaded.

## Question
`SHAPE_FREEZE.md` measured the wall-parallel shape of the eddies that carry `-uv` in the channel: shape factor
`a_uv` about 0.14 and size `m_uv` about 2 for y+ 100 to 600 at Re_tau 2003. Can these be computed from the
Navier-Stokes equations, given only the measured mean flow, without solving the turbulence?

## The calculation (a hypothesis, stated as such)
Linearised Navier-Stokes about the measured mean `U(y)` of each simulation, for each wall-parallel wavenumber
`(kx, kz)`, in the Orr-Sommerfeld/Squire form, with three labelled assumptions:
- H1 (the nonlinear term as damping): the fluctuation is damped by the total viscosity `nu + nu_t(y)`, with
  `nu_t` taken from the same simulation's mean balance, `(nu + nu_t) dU/dy = u_tau^2 (1 - y/h) `, using the committed
  vorticity column `-Om_z+` as `dU+/dy+` (no constant, no fit).
- H2 (the nonlinear term as forcing): the rest of the nonlinear term is a body force, white in time and in `y`, of
  equal strength in the three directions and the same at every wavenumber.
- H3: the spectrum at height `y` is the stationary variance of this forced linear system (Lyapunov equation).
Nothing is tuned. The overall forcing strength cancels in `a` and `m`. H1 and H2 are the content being tested; both
are known modelling choices (prior art: Reynolds & Hussain 1972; del Álamo & Jiménez 2006; Hwang & Cossu 2010;
Jovanović & Bamieh 2005), so the novelty is at most N1.

## Measures (as in `SHAPE_FREEZE.md`)
`a_q` = spectrum-weighted mean of `kx^2/(kx^2+kz^2)`; `m_q` = `y` times the median wall-parallel wavenumber, on the
same discrete wavenumber set as each simulation (`kx = alp ix`, `kz = bet iz`, mean mode excluded), sampled exactly for
the lowest 24 indices in each direction and on a geometric set with integer-count weights above.

## Predictions scored (blind)
Spectra not yet downloaded or opened: Re_tau 180 all stored planes; Re_tau 2003 planes 1 to 7 (y+ below 100).
Scored planes: those with y+ >= 10 and y/h <= 0.6. For each, the prediction passes if both `a_uv` and `m_uv` are
within 20% of the measured value. **Pass: at least 80% of the scored planes pass.** Otherwise FAIL.

## Reported, not scored (already seen)
The eleven planes measured in `SHAPE_FREEZE.md` (Re 547, 934, 2003); `a` and `m` for `vv`, `uu`, `ww`; the model's
`-uv/vv` at each plane against the profile; the model's pressure give-back fraction `g` (rapid part, three-dimensional).

## Self-checks (all must pass, else FAIL)
1. Laminar Orr-Sommerfeld eigenvalue (Orszag 1971: Re 10000, kx 1, c = 0.23752649 + 0.00373967 i) to 1e-6.
2. Two wall-normal resolutions (N and about 1.5 N) and a doubled geometric wavenumber set agree within 2% on `a_uv`
   and `m_uv` at every scored plane.
3. Lyapunov residual below 1e-8 relative at the checked wavenumbers.

## What has been seen
The eleven planes above (measured values in `NOTES.md`). Not seen: any spectrum at Re 180 or below y+ 100.
