# LOOPB2: the wall-blocked eddies of every size superposed (derivation and freeze)

Owner sandbox, line B (wall), 2026-12-13. Screen-grade. Written, committed and pushed before `fpB2_superposition.py`
exists. Follows the LOOPB1 failure: the assumption named there as broken is W3 (one eddy size per height). This
test removes W3 in the smallest way and asks for quantities LOOPB1 could not give: how `uu` and `ww` vary with
height in the log layer.

## Derivation

Exact (LOOPB1, section 1): a mode of wavenumber `k` in uniform shear above the wall has stresses at height `y` that
depend on `c = k y`. As `c -> 0` (far below the eddy's own size) its `v` and `-uv` vanish and its `u` and `w` do not:
seen from below, an eddy is wall-parallel sloshing that carries no stress. This is Townsend's inactive motion,
here as a property of the exact blocked solution, not as a hypothesis.

Closure assumptions:
- V1. Home height: an eddy of wavenumber `k` lives at the height `y_h = c*/k`, where its population is the LOOPB1
  fixed point (coupling rate, `s = 0.45`, hazard from the stresses at home, growth rate `lambda*`). `c* = 1.648`,
  the LOOPB1 value, **although the chain that produced it failed its own `kappa` test**; the dependence on `c*` is
  reported (`c* = 1.18` and `3.0`).
- V2. Below home the eddy is its exact blocked field in the uniform shear of its home (`rho(c)`, the same population
  evaluated at `c < c*`). The true shear rises toward the wall as `1/y`; ignored. Above home it contributes nothing
  (sharp envelope; a plane wave has no top, a real eddy does).
- V3. Scale-free population (the only velocity scale is `u_tau`): equal weight per unit `ln k`, home heights from
  the viscous scale up to `delta` (sharp).
- V4. Inconsistency accepted and stated: the home population is solved with its own stresses only, although the
  eddies from above add `uu` and `ww` at home; and its `c*` came from an energy balance with local eddies only.

Consequences (lower limit `c_d = c* y/delta`; the viscous limit is taken to zero):

    R_ij(y) / u_tau^2 = [ integral_{c_d}^{c*} rho_ij(c) dc/c ] / [ integral_0^{c*} rho_uv(c) dc/c ]

- `-uv` and `vv` tend to constants as `y/delta -> 0` (their `rho` vanish at small `c`).
- `uu+` and `ww+` are logarithmic: `d(uu+)/d ln y = -rho_uu(c_d)/Z`, `Z` the denominator. Asymptotically the slope
  is `-rho_uu(0)/Z` (the Townsend-Perry constant of the model) and likewise for `ww`.
- The **ratio of the two slopes**, `rho_ww(c_d)/rho_uu(c_d)`, does not depend on the envelope of V2 or on `Z`.

## What is computed and scored

Model profiles `uu+`, `vv+`, `ww+`, `-uv+` on the points of the measured window. Measured: Lee & Moser channel,
`Re_tau = 5200`, `3 sqrt(Re_tau) < y+ < 0.15 Re_tau` (`y/delta` from 0.042 to 0.15). Slopes are least-squares fits
against `ln y` over that window, the same fit for model and data.

- **B2-a (scored): slope ratio** `[d(ww+)/d ln y] / [d(uu+)/d ln y]`, model within 30% of measured, and both model
  slopes negative. This is the envelope-free prediction.
- **B2-b (scored separately): the two slopes themselves**, each within 40% of measured. Depends on V2's sharp top:
  the same numbers with the envelope extended to `2 c*` (population unchanged) are reported as sensitivity.
- Reported, not scored: the asymptotic slopes; `vv+` and `-uv/vv` in the window against measured; the four ratios
  over `q^2` at the window medians against the seen channel values (0.604, 0.151, 0.245, 0.111); the `c*` variants.
- Self-checks: `rho(c*)` reproduces the LOOPB1 ratios at `c*` within 1e-3; `rho_vv` and `rho_uv` at `c = 1e-3` are
  below 1e-4 of `rho_uu`; 1.5 times the directions, steps and `c` points changes the scored numbers by less than 2%.
- PASS of B2-a or B2-b only with the self-checks. A pass of B2-a alone would support "inactive motion is the
  blocked foot of larger eddies"; it would not rescue LOOPB1's `kappa`.

## Seen and remembered

- Not computed or seen from the committed data: any slope of `uu+` or `ww+` against `ln y`, or `vv+` profiles.
  Seen: the window medians of the four ratios for channel 5200 and 1000 (LOOPB1).
- Literature memory, declared: Townsend-Perry constant about 1.26 at very high Reynolds number; a `ww+` log slope of
  about 0.39 reported for this DNS; this DNS is known not to show a clean `uu+` log slope in this window (smaller
  than 1.26). So I expect the measured ratio between roughly 0.3 and 0.6. I have no expectation for the model's
  value: `rho_ww(0)/rho_uu(0)` has not been computed in any form; the only hint is the LOOPB1 table, where the
  separately solved small-`c` states have `ww > uu`, which, if it carried over, would fail B2-a.

## Rivals stated in advance

- Any superposition of wall-attached structures gives logarithmic `uu` and `ww` (Townsend 1976, Perry & Chong 1982);
  a log law alone is no evidence for this model. Only the numbers (ratio and slopes) are.
- A correct ratio could come from the streak-heavy population of straight shear (`uu > ww` at birth-averaged level)
  rather than from the blocking; the wall-free ratio `ww/uu = 0.60` of LOOP4 is printed for comparison.
- The measured slopes at this Reynolds number contain a finite-Reynolds-number bias (near-wall cycle and outer
  region both leak into the window).
