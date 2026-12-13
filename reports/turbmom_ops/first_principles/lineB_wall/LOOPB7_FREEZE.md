# LOOPB7: one rate per eddy over its whole height (the home rate), in the LOOPB4 operator (derivation and freeze)

Owner sandbox, line B (wall), 2026-12-13. Screen-grade. Committed and pushed before `fpB7_home_rate.py` exists.
Parts B7-a and B7-b are NOT BLIND (the Lee-Moser 5200 slopes -0.907, -0.422, ratio 0.465 were seen in LOOPB2).
Part B7-c is blind: the slopes of `uu+` and `ww+` against `ln y` in the four sets named there have never been
computed or seen (LOOPB3 and LOOPB6 printed only window medians of ratios).

## Where LOOPB4 left it
LOOPB4 damped every point of an eddy at the rate of the *local* shear, `d(y) = 0.274 |dU/dy|(y)`. Its foot decayed
toward the wall roughly as `y` (no logarithmic footprint, `uu` slope -0.286) and had `ww = uu` (ratio 1.07). LOOPB2
(home rate, plane wave) had the opposite fault. The hand-over names the rate as the fault common to both.

## Derivation

1. Exact (LOOPB4, the correspondence it used): for replacement of whole eddies at a rate `sigma` with age weight
   `exp(-lambda t)`, the age-weighted average `integral exp(-(sigma+lambda) t) e^{Lt} Q e^{L^H t} dt` solves
   `(L - d) X + X (L - d)^H + Q = 0` with `d = (sigma+lambda)/2` a **scalar**. The identity needs `sigma` to
   multiply the whole state: a replacement event removes the whole eddy, its foot included, at one instant.
2. Consequence: a damping that varies with `y` inside one eddy is not a replacement of eddies; it is a local decay
   that the hand-over model does not contain. LOOPB4's `d(y)` broke step 1. The model's own statement is one number
   per eddy. With "the rate belongs to the eddy and scales with the shear where it lives" (LOOPB1 W4, LOOP11/12),
   that number is the shear at the eddy's home: `d_h = 0.274 |dU/dy|(y_h)`, uniform over the eddy.
3. Paper consequence (inviscid, `K y << 1`, `y << y_h`, read before any computation): below a localised eddy the
   wall-normal velocity is the irrotational field blocked at the wall, `v(y) ~ v_h K y`. The local shear
   `S(y) = u_tau/(kappa y)` lifts it up into streamwise velocity at the rate `S(y) v(y) ~ v_h K u_tau/kappa`,
   **independent of `y`**. With the home damping, `u_lift ~ S v / d_h` is then flat in `y`: a logarithmic
   footprint. With the local damping of LOOPB4, `u_lift ~ S v / d(y) ~ v`, which falls as `y`: what LOOPB4 found.
   Lift-up feeds `u` only (through the Squire equation, for `kz != 0`); `w` below the eddy comes from the pressure
   (irrotational) part alone. So the home rate predicts a foot with `uu > ww`, a ratio below 1, and a `uu` slope
   larger in magnitude than LOOPB4's. Estimate of the lift-up share: `u_lift / u_irrot ~ K y_h / 0.274 ~ 6`, which
   would put the ratio far below 1, possibly below the measured 0.465. I do not know the number.

Closure assumptions (unchanged from LOOPB4 except Y1'):
- Y1'. One damping per eddy: `d_h = (s+lambda)/2 * |dU/dy|(y_h)`, `s = 0.32`, `lambda = 0.228` (LOOP2, as LOOPB4),
  uniform in `y` for that eddy. No new number.
- Y2. Isotropic births at home (as LOOPB4): Gaussian envelope of width `w = y_h/2`, `|k| = k0 = c*/y_h`, both
  polarisations. Kept on purpose, so that this test isolates the rate. (LOOPB5's derived births are not used: they
  failed straight shear.)
- Y3. Scale-free family; slopes `d(R_ii+)/d ln y = -rho_ii(y)/Z` from the largest eddies, `y_h = 0.5 delta`,
  `c* = 1.648` (both choices of order one, as LOOPB4).
- Operator: Orr-Sommerfeld/Squire about the Lee-Moser 5200 mean profile with viscosity, exactly LOOPB4's code with
  `d(y)` replaced by the constant `d_h` (and `d'(y) = 0`).

## Numerics and self-checks (frozen)
As LOOPB4: Chebyshev `N = 200` (refined 300); 10 x 12 directions (refined 14 x 16).
- S1. Orszag's eigenvalue `0.23752649 + 0.00373967i` to 1e-6.
- S2. Wall-free limit (Couette `U = y`, `Re = 2e5`, packet at the centre): LOOP2 ratios within 8% (uniform shear, so
  home rate = local rate there; this is LOOPB4's S2 unchanged).
- S3. Refinement changes the scored ratio and each slope by less than 2%.
- S4. The steady covariance is finite: `L - d_h` stable for every direction (largest real part of an eigenvalue
  negative), reported.

## Scored
Window `3 sqrt(Re_tau) < y+ < 0.15 Re_tau` (for the model, `0.042 <= y/delta <= 0.15`, means in `ln y` as LOOPB4).
- **B7-a:** model `mean rho_ww / mean rho_uu` within 30% of 0.465.
- **B7-b:** `-mean rho_uu / Z` and `-mean rho_ww / Z` each within 40% of -0.907 and -0.422.
- **B7-c (blind):** the model slope ratio of B7-a against the measured slope ratio
  `[d(ww+)/d ln y] / [d(uu+)/d ln y]` (least squares over the window above, `Re_tau` from the largest `y+`) in pipe
  `Pipe_profiles_Retau6000.dat`, `Pipe_profiles_Retau12000.dat` (`data/pipe_dns`), channel
  `lozano_jimenez_Re4200.prof` (`data/channel_dns`), open channel `oc_Retau6000_profiles.dat`
  (`data/open_channel_dns`): every set within 30% of the model value. The model is computed on the 5200 channel
  profile only; the claim tested is that the ratio is a log-layer property, the same in every high-`Re` wall flow.
- Each PASS only with S1-S3. Reported: variants `y_h = 0.3 delta`, `w = y_h/4`, `c* = 3`; `rho(y)`; the measured
  slopes of each B7-c set; LOOPB4's numbers for comparison.

## Seen, rivals, weak points stated in advance
- Seen: the 5200 slopes. Not seen: any slope in the B7-c sets. Memory: Townsend-Perry constant about 1.26 at very
  high `Re`; a `ww+` slope of about 0.4; I expect the measured B7-c ratios between 0.3 and 0.6, as in LOOPB2.
- Rival (stated in LOOPB4): any linear model with strong shear near the wall makes streaks; a ratio below 1 may be
  plain lift-up (resolvent analysis with an eddy viscosity does it), not the hand-over. A pass supports "one rate
  per eddy" only against the local-rate alternative, not against all linear models.
- Weak point: with a small damping near the wall the foot's lift-up is limited only by viscosity, so the buffer
  layer may hold a large `uu` that enters `Z` through `-uv`; the slopes then depend on `Z` more than the ratio does.
- Isotropic births are kept; if the ratio is still near 1, the births (not the rate) carry the fault.
