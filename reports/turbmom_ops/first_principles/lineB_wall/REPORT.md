# Line B (wall): the hand-over model above a solid wall. Report (owner sandbox, 2026-12-13)

Screen-grade. Nothing here is a law, a result or scoreboard evidence. Details: `NOTES_B.md`, `LOOPB1_FREEZE.md`,
`LOOPB2_FREEZE.md`, scripts `fpB1_wall_modes.py`, `fpB1b_selfcheck_diag.py`, `fpB2_superposition.py` with their logs.

## Outcome in one paragraph

Two frozen tests, **both FAIL**. The linear problem above a wall was solved exactly and is sound. The hand-over
model built on it does not reproduce the log layer: with one eddy size per height it puts too much energy in the
spanwise component and gives a Karman constant of 0.23; with eddies of every size superposed it gives the right kind
of behaviour (logarithmic `uu` and `ww`, flat `vv` and `-uv`) with numbers wrong by a factor of five. The Karman
constant was not derived. No number was fitted and no criterion was changed after the fact.

## What was derived

1. **Exact (inviscid, uniform shear above an impermeable wall).** A Kelvin mode gets an image term
   `-vhat(t) exp(-K y)` in the wall-normal velocity (`K` the wall-parallel wavenumber). That term forces wall-normal
   vorticity, in closed form as a time integral. Coded, and checked against the equations by finite differences
   (residual 6.5e-6) and against an independent evaluation (error falls as the step squared). Known in parts from
   Hunt & Graham (1978) and later work; not new.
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

- Converged (1.5 times the resolution changes nothing above 1.3e-4). Two self-checks failed as written (one 2.6e-5
  against a 1e-5 limit, one called the solver where it has no solution); a diagnostic afterwards shows the fields are
  right. The verdict does not depend on them.
- Blocking only moves energy from `v` to `w`; `uu/q^2` barely changes. The measurement moves the other way (less
  `ww`, more `uu` than homogeneous shear). No eddy size in the table fixes this. I named this weak point in the freeze.
- Declared fork (discrete cascade): `kappa` = 0.31, ratios worse. So `kappa` from this chain is an order-one estimate.
- **Broke:** one size per height of order the wall distance; and the size chain (rate matching plus sharp spectrum).

## LOOPB2 (frozen d5202ae): all sizes superposed. FAIL

Each eddy has a home height and is seen below it as its exact blocked field. Predicted: the slopes of `uu+` and
`ww+` against `ln y`. **The measured slopes had not been computed or seen**; literature values were declared.

| | Model | Measured | Limit |
|---|---|---|---|
| `d(uu+)/d ln y` | -4.60 | -0.907 | 40% |
| `d(ww+)/d ln y` | -4.74 | -0.422 | 40% |
| slope ratio `ww/uu` | 1.03 | 0.465 | 30% |

- Self-checks pass. Variants (wider envelope, other `c*`) halve the slopes at best; the ratio stays near 1.
- **Broke:** the foot of an eddy taken as an inviscid plane wave blocked in the shear of its home. Such a foot does
  not decay toward the wall and turns the blocked `v` into `u` and `w` equally. Not separated: the stronger shear
  near the wall (ignored), isotropic births, no decay of the foot.

## What agreed, and what else could produce it

- `-uv/vv` = 0.68 to 0.70 in both tests against 0.73 measured. The wall-free LOOP4 state gives the same, so this is
  not evidence for the wall treatment.
- `-uv/q^2` within 15% in LOOPB1 is mostly set by the borrowed dissipation relation, as stated in the freeze.
- Logarithmic `uu`, `ww` in LOOPB2: any attached-eddy superposition gives it.
- Seen for the first time in the LOOPB1 run, not scored: the channel at `Re_tau` = 1000 has log-layer ratios 0.560,
  0.172, 0.268, 0.128; the **wall-free** LOOP4 state (0.511, 0.182, 0.306, 0.127) is within 14% of all four. A
  reading, not a test: the local eddies of the log layer look like homogeneous shear, and the difference at 5200 is
  the logarithmic addition from larger eddies. The window at 1000 is short (`y+` 95 to 150).

## Limits

- Inviscid, local uniform shear (the log profile's curvature dropped), no viscous sublayer, plane-wave modes.
- One DNS (channel 5200) scored; pipe, Couette and boundary-layer files were not opened.
- Borrowed constants `s`, `I`, `K_o` carry their earlier caveats (`I` has an untraced factor of two, LOOP9).
- No subagent was used: no independent replay, no prior-art check, no separate rival review. Hunt & Graham (1978),
  Lee & Hunt (1989), Mann (1994), Townsend (1976), Perry & Chong (1982) are cited from memory and were not read.

## What I would do next

1. Freeze the reading above as a blind test: wall-free LOOP4 ratios for the active part, on unopened pipe, Couette
   and boundary-layer DNS, using `vv` and `-uv` (free of the logarithmic addition) and the Reynolds-number trend.
2. Replace the plane wave by a mode localised in height, solved in the real `1/y` shear (the Orr-Sommerfeld/Squire
   operator of `fp2` on a log profile gives this without a new assumption), and redo LOOPB2's slope ratio.
3. Do not quote a Karman constant from this model until eddy size is carried (LOOP13) and its spectrum is computed
   rather than assumed.
