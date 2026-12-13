# LOOPB6: what the model says should differ between wall flows, and a blind check (derivation and freeze)

Owner sandbox, line B (wall), 2026-12-13. Screen-grade. Committed and pushed before `fpB6_flow_dependence.py`
exists. Follows LOOPB3, where `-uv/vv` was above 0.698 in 15 of 16 sets: boundary layer +1.4%, pipe +2.3%, channel
+6.9%, Couette +9.0% (window medians, all seen).

## Derivation

1. Exact: in the log layer of any parallel wall flow the linearised equations for a fluctuation of size `y` contain
   the mean flow only through `dU/dy = u_tau/(kappa y)` and its derivative. Couette, channel, pipe (for `y << R`)
   and boundary layer (for `y << delta`) have the same local operator. The total stress differs (`1 - y/delta`
   against 1) but enters only through the local stress, which is the model's velocity scale.
2. Hence the local model (wall-free LOOP4 state, or LOOPB1 with any `c`) predicts **the same** `-uv/vv` in all four
   flows. It predicts no bias and no ordering. The measured ordering is not explained by anything local.
3. The only route the model has for a difference between flows is the eddies of size comparable with `delta`, which
   do differ (rolls filling a Couette gap, a centreline with no shear, an intermittent edge). Exact (LOOPB1, small
   `c`; LOOPB2 table): at height `y` such an eddy contributes `vv` and `-uv` in proportion to `(y/delta)^2`, about
   6% of the local `vv` at `y/delta = 0.15` and nine times less at `0.05`.
4. Consequence: differences between flows in `-uv/vv` are an outer effect of at most a few percent at the top of the
   log window and must shrink toward the wall, to below about 1% at `y/delta <= 0.06`. What is left there is the
   same for all flows (the local model's own error, or the finite Reynolds number).

## Blind check

Sub-windows, medians of `|uv|/vv`: **inner** `y+ >= 100`, `y/delta <= 0.06`; **outer** `0.10 <= y/delta <= 0.15`.
Sets with `Re_tau >= 1900`. Flow value = mean over its sets.
- Not used before in any form (rows never read): open channel `data/open_channel_dns` (2000, 3000, 6000); boundary
  layer `data/bl_zpg_sillero2013` (cases with `Re_tau >= 1900`).
- Used before as full-window medians only (their variation with height never looked at): pipe 2000, 3000, 6000,
  12000; channel Hoyas-Jimenez 2000, Lozano-Duran 4200, Lee-Moser 5200; Couette Hoyas-Oberlack 2000.

Scored:
- **B6-a:** spread of the five flow values in the inner sub-window, (max - min)/mean, at most 3%.
- **B6-b:** that inner spread is at most half the spread in the outer sub-window.
- PASS only if both hold. Reported: each set's inner and outer value against 0.698; the full-window medians of the
  two unused data sets against the LOOPB3 limit of 10%; the spread without Couette.

## Expectation, declared
From the LOOPB3 medians (Couette 0.75 against pipe 0.70 to 0.72 at `Re_tau` 2000) I expect this may well fail: if
the Couette excess is still present at `y/delta <= 0.06`, then statement 3 is wrong for Couette flow (its rolls
reach the wall with more than a `(y/delta)^2` share of the stress), or the local state is not universal (X1 of
LOOPB3). Either would be named. I do not know the open-channel or the higher-Reynolds-number boundary-layer values.

## Rivals
- Agreement in the inner sub-window could be the trivial effect of `-uv+` tending to 1 in every flow; `vv+` would
  still have to agree, which is the content.
- Different codes and averaging times (finite-difference pipe and open channel, spectral channel) could produce a
  percent-level spread unrelated to physics.
