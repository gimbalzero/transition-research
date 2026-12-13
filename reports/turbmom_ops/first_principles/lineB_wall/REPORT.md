# Line B (wall): the hand-over model above a solid wall. Report (owner sandbox, 2026-12-13)

Screen-grade; not a law, a result or scoreboard evidence. Details: `NOTES_B.md`, the two freezes, `fpB*.py/.log`.

Two frozen tests, **both FAIL**. The linear problem above a wall was solved exactly and is sound. The hand-over
model built on it does not reproduce the log layer: with one eddy size per height it puts too much energy in the
spanwise component and gives a Karman constant of 0.23; with all sizes superposed the behaviour is right in kind
and wrong by factors of 5 (`uu` slope) and 11 (`ww` slope). The Karman constant was not derived. Nothing was fitted or changed after the fact.

## What was derived

1. **Exact (inviscid, uniform shear above an impermeable wall).** A Kelvin mode gets an image term
   `-vhat(t) exp(-K y)` in the wall-normal velocity (`K` the wall-parallel wavenumber). That term forces wall-normal
   vorticity, in closed form. Checked against the equations by finite differences (residual 6.5e-6). Known in
   parts from Hunt & Graham (1978) and later work; not new.
2. **What the wall forces on the model.** The blocked stresses of a mode depend on `c` = eddy wavenumber times wall
   distance. The model of LOOP2 to LOOP12 carries directions only, no size. So the wall-blocked problem **cannot be
   closed without one new statement: the size of the eddies at each height.** This is the assumption asked for.
3. **Replacement rate against wall distance.** With the rate belonging to the eddies (`s = sigma/S = 0.45`), the
   rate is `s u_tau/(kappa y)`: inversely proportional to wall distance, no new number. The size-dependent rate of
   LOOP13 with size proportional to wall distance gives the same scaling; equating the two fixes the size in units of
   `kappa y`, and a sharp Kolmogorov spectrum then closes the chain for `kappa`. That last step is crude.

## LOOPB1 (frozen 5f4d22a): one eddy size per height. FAIL

Size fixed where the model's energy gain equals the dissipation from the borrowed relations (`c* = 1.648`).
Compared with the Lee-Moser channel at `Re_tau` = 5200, log layer; **these four numbers had been seen**.

| | Model | Measured | Error (limit 20%) |
|---|---|---|---|
| `uu/q^2` | 0.523 | 0.604 | -13% |
| `vv/q^2` | 0.135 | 0.151 | -10% |
| `ww/q^2` | 0.342 | 0.245 | **+40%** |
| `-uv/q^2` | 0.094 | 0.111 | -15% |
| Karman constant | 0.226 | 0.38-0.42 | outside 0.30-0.50 |

- Converged (1.3e-4 on refinement). Two self-checks failed as written; a later diagnostic shows the fields are right.
- Blocking only moves energy from `v` to `w`; the measurement has less `ww` and more `uu` than homogeneous shear.
  No eddy size fixes this. The weak point was named in the freeze.
- Declared fork (discrete cascade): `kappa` = 0.31, ratios worse; `kappa` here is an order-one estimate. **Broke:**
  one size per height of order the wall distance; and the size chain (rate matching plus sharp spectrum).

## LOOPB2 (frozen d5202ae): all sizes superposed. FAIL

Each eddy has a home height and is seen below it as its exact blocked field. Predicted: the slopes of `uu+` and
`ww+` against `ln y`. **The measured slopes had not been computed or seen**; literature values were declared.

| | Model | Measured | Limit |
|---|---|---|---|
| `d(uu+)/d ln y` | -4.60 | -0.907 | 40% |
| `d(ww+)/d ln y` | -4.74 | -0.422 | 40% |
| slope ratio `ww/uu` | 1.03 | 0.465 | 30% |

- Self-checks pass. Variants (wider envelope, other `c*`) halve the slopes at best; the ratio stays near 1.
- **Broke:** the foot of an eddy taken as an inviscid plane wave blocked in the shear of its home: it does not decay
  toward the wall. Not separated: the stronger shear near the wall (ignored), isotropic births, no decay of the foot.

## What agreed, and what else could produce it

- `-uv/vv` = 0.68 to 0.70 in both tests against 0.73 measured. The wall-free LOOP4 state gives the same, so this is
  not evidence for the wall treatment.
- `-uv/q^2` within 15% in LOOPB1 is mostly set by the borrowed dissipation relation (stated in the freeze).
  Logarithmic `uu`, `ww` in LOOPB2: any attached-eddy superposition gives it.
- First seen in the LOOPB1 run, not scored: the channel at `Re_tau` = 1000 has log-layer ratios 0.560, 0.172, 0.268,
  0.128; the **wall-free** LOOP4 state (0.511, 0.182, 0.306, 0.127) is within 14% of all four. A reading, not a
  test: local log-layer eddies look like homogeneous shear. The window at 1000 is short (`y+` 95 to 150).

## Limits

- Inviscid, local uniform shear (log-profile curvature dropped), no viscous sublayer, plane-wave modes. One DNS
  (channel 5200) scored; pipe, Couette and boundary-layer files were not opened.
- `I` carries an untraced factor of two (LOOP9). No subagent used: no replay, prior-art check or rival review.

## Continuation (2026-12-13, at the coordinator's request): LOOPB3 PASS, LOOPB4 FAIL

**LOOPB3 (frozen 98d5768): blind test of the wall-free state on unopened DNS. PASS, at the edge.** Exact: eddies
larger than the wall distance add `uu`, `ww` and no `vv`, `-uv`; so `-uv/vv` belongs to the local eddies. Frozen
prediction from the committed LOOP4 state, nothing rerun: `-uv/vv` = 0.698 in every log layer at every `Re_tau`.

| Flow, `Re_tau` >= 900 | Sets | Mean | Error |
|---|---|---|---|
| Pipe, `Re_tau` 1117 to 12031 | 5 | 0.714 | +2.3% |
| Boundary layer, 974 to 1272 | 5 | 0.708 | +1.4% |
| Channel, 934 to 4179 | 3 | 0.746 | +6.9% |
| Couette, 989 to 1975 | 3 | 0.761 | +9.0% |

- Worst set 9.9% against a 10% limit; trend -0.021 per decade of `Re_tau` against a limit of 0.07. Meanwhile
  `uu/q^2` rises by 0.053 per decade, as the reading expects (reported, not scored).
- Limits: 15 of 16 values lie above the prediction (one-sided bias); Couette passes by 0.1 point; 0.70 is close to
  the classical value, so this shows the wall-free state is not contradicted, not that it is needed.

**LOOPB4 (frozen 98d5768): eddy localised in height, Orr-Sommerfeld/Squire operator on the measured mean profile of
the 5200 channel, hand-over as a damping at the local rate. FAIL, not blind.** Self-checks pass (Orszag eigenvalue;
wall-free limit within 1.8% of LOOP2; refinement 4e-4).

| | Model | Measured | Limit |
|---|---|---|---|
| slope ratio `ww/uu` | 1.07 | 0.465 | 30% |
| `d(uu+)/d ln y` | -0.286 | -0.907 | 40% |
| `d(ww+)/d ln y` | -0.306 | -0.422 | 40% |

- The foot now decays toward the wall, but roughly as `y`: too fast for a logarithmic `uu`. With the rate tied to
  the local shear the lower part of a large eddy is destroyed at the rate of the small eddies there. LOOPB2 (home
  rate everywhere) erred the other way. **Broke:** the rate of an eddy's foot; neither choice works.
- The ratio is 1.0 to 1.07 in LOOPB2, LOOPB4 and every variant. Common cause, the better-supported one: **isotropic
  births**. Where `v` is blocked the foot is the image field, which has `u = w` for births isotropic in direction.

**Independent replay (one subagent, report stored verbatim in `REPLAY_REPORT.md`):** all three logs reproduce byte for byte; freezes precede the scripts and were not edited; coded criteria match the freezes; formulas match E1-E8. Corrections it asked for are made here and in the notes (the `ww` slope is off by 11, not 5; the LOOPB1 field check holds to second order in the step, 4e-5 at the production step, not exactly). LOOPB3 and LOOPB4 were not replayed.

## What I would do next

1. Births that are not isotropic: derive the shape of a new eddy near a wall (the stress-projected births of LOOP8,
   or birth vorticity aligned by the local shear) and re-test the slope ratio; this is the one fault common to
   LOOPB2 and LOOPB4.
2. Give each eddy one rate over its whole height (its home rate) inside the LOOPB4 operator, in place of the local
   rate: a non-local damping, still linear, no new number.
3. Explain the one-sided bias of LOOPB3 (+1 to +10%, largest in Couette flow) before using 0.698 for anything.
4. Quote no Karman constant until eddy size is carried (LOOP13) and its spectrum is computed, not assumed.
