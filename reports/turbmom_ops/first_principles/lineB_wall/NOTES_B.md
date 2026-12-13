# Line B (wall) notes: the hand-over model above a solid wall (owner sandbox, 2026-12-13)

Screen-grade throughout. Nothing here is a law, a result or scoreboard evidence. Each entry: freeze commit, script,
verdict as frozen, the assumption that broke.

## LOOPB1: wall-blocked modes, one eddy size per height (frozen 5f4d22a; `fpB1_wall_modes.py/.log`)

**Verdict as frozen: FAIL** (ratios FAIL, Karman constant FAIL). Not blind for the channel numbers.

Derived (exact, inviscid, uniform shear above an impermeable wall): each Kelvin mode gets an image term
`-vhat(t) exp(-K y)` in `v`, which in turn forces wall-normal vorticity; closed form, coded and checked against an
independent quadrature. The blocked stresses of a mode depend on `c = k0 y` (eddy wavenumber times wall distance).
**The direction-only model cannot be taken to a wall without a statement about eddy size**; that is the new assumption
the wall forces, and it is where this test broke.

| Quantity | Model at `c* = 1.648` | Channel 5200 log layer (seen) | Error | Limit |
|---|---|---|---|---|
| `uu/q^2` | 0.523 | 0.604 | -13% | 20% |
| `vv/q^2` | 0.135 | 0.151 | -10% | 20% |
| `ww/q^2` | 0.342 | 0.245 | **+40%** | 20% |
| `-uv/q^2` | 0.094 | 0.111 | -15% | 20% |
| Karman constant | **0.226** | 0.38 to 0.42 | -43% | 0.30 to 0.50 |

- `c*` is where the model's net energy gain equals the dissipation given by the borrowed size relations
  (`lambda/2 = s I/(3 K_o) = 0.1035`). Convergence: 1.5 times the directions and steps changes nothing above 1.3e-4.
- Self-checks: C3 (far from the wall the LOOP4 state is recovered) and C4 pass. **C1 fails on its link clause**
  (production fields against the independent evaluation 2.6e-5, limit 1e-5; the equation residuals themselves, 6.5e-6,
  pass). **C2 fails as coded**: it asked the renewal solver for the birth state at `c = 1e-3`, where there is no growing
  state, so nothing was printed. After-verdict diagnostic (`fpB1b_selfcheck_diag.py/.log`): the birth state computed
  directly is 0.5000, 0.0000, 0.5000 (exact), and the link error falls as the square of the step (4.0e-5, 2.6e-5,
  6.4e-6, 1.6e-6 at 1600, 2000, 4000, 8000 steps). C2's failure is in how the check was written; C1's is the second-order step error of the integrator (4e-5 at
  the production step). Neither is an error in the formulas (replay, `REPLAY_REPORT.md`); the verdict stays FAIL either way because `ww` and `kappa` are far outside.
- Model's own pressure transport by the image term: 10% of production (inside the 20% stated).
- Reported forks: discrete cascade `c* = 1.18`, ratios 0.517, 0.099, 0.383, 0.071, `kappa = 0.307`; uniform-rate
  form `c* = 0.95`, ratios 0.528, 0.084, 0.389, 0.068, `kappa = 0.237`. Both are worse on the ratios.

What the table against `c` shows (diagnostic, read after the numbers):
- Blocking acts in one direction only: as `c` falls, `vv` and `-uv` fall and the energy goes to `ww` (0.306 wall-free,
  0.324 at `c = 2`, 0.407 at `c = 1`). `uu/q^2` hardly moves for `c >= 0.7` (0.50 to 0.53; it falls below that). The measured log layer has **less** `ww`
  and **more** `uu` than homogeneous shear. No value of `c` gives that: the best worst-error over the whole table is 24 to 25% on `ww`,
  at `c` = 3 to 8 (toward the wall-free state). The weak point named in the freeze is what happened.
- Channel at `Re_tau = 1000` (first seen in this run, not scored): 0.560, 0.172, 0.268, 0.128. The **wall-free**
  LOOP4 state (0.511, 0.182, 0.306, 0.127) is within 14% of all four. So the measured log layer at moderate Reynolds
  number looks like homogeneous shear, and its departure from it grows with Reynolds number (`uu` up, the rest down).
  That is the signature of large eddies from above adding `uu` (Townsend's inactive motion), the rival named in the
  freeze, not of local blocking.

**Assumptions that broke.** (i) W3, one eddy size per height with that size of order the wall distance: the data show
no local blocking of the size the model needs for equilibrium. (ii) The chain W5-W6 for the size (rate matching plus
a sharp Kolmogorov spectrum): it puts `c*` at 1.6 and `kappa` at 0.23; with the declared fork 0.31. The Karman
constant from this chain is not a prediction, it is an order-one estimate. (iii) Not separated by this test: W2
(new eddies born with isotropic vorticity and blocked at once), which is what sends energy to `ww`.

Rivals for the partial agreement: `-uv/q^2` within 15% is mostly W6 (it sets `lambda/2`); `vv` within 10% follows
from `-uv/vv` being about 0.70 at every `c` above 1.4, wall or no wall.

## LOOPB2: blocked eddies of every size superposed (frozen d5202ae; `fpB2_superposition.py/.log`)

**Verdict as frozen: FAIL** (B2-a slope ratio FAIL, B2-b slopes FAIL). The measured slopes had not been computed or
seen before the freeze; literature values were remembered and declared.

Each eddy is given a home height (`c* = 1.648`, LOOPB1) and is seen below home as its exact blocked field; sizes are
scale-free up to the channel half-width. All three self-checks pass (refinement changes the slopes by 9e-5).

| Quantity (channel 5200, `y/delta` 0.042 to 0.15) | Model | Measured | Error | Limit |
|---|---|---|---|---|
| `d(uu+)/d ln y` | -4.60 | -0.907 | +407% | 40% |
| `d(ww+)/d ln y` | -4.74 | -0.422 | +1024% | 40% |
| slope ratio `ww/uu` | 1.03 | 0.465 | +121% | 30% |
| `-uv/vv` (reported) | 0.680 | 0.731 | -7% | - |
| `vv+` (reported) | 1.45 | 1.24 | +17% | - |

- What is right in kind: `uu+` and `ww+` come out logarithmic and falling with height, `vv+` and `-uv+` flat, from the
  exact blocked solution alone. Any attached-eddy superposition does this (rival stated in the freeze), so it counts
  for nothing by itself.
- What is wrong in number: the foot of the model eddy is far too strong (slopes 5 times too large for `uu`, 11 times for `ww`) and has no preference for the stream
  direction. At `c -> 0` the foot keeps 68% of the eddy's home `uu` and **more** `ww` than at home (0.704 against
  0.654 in the same units). Extending the envelope to `2 c*` or taking `c* = 3` halves the slopes (-2.1 to -2.2), still
  more than twice the measured `uu` slope and five times the `ww` slope; the ratio stays 0.99 to 1.06 in every variant.
- The model's ratios over `q^2` in the window become 0.502, 0.059, 0.439, 0.040: worse than LOOPB1 and worse than
  the wall-free state.

**Assumption that broke: V2**, the foot of an eddy as an inviscid plane-wave mode blocked in the uniform shear of its
home. A plane wave does not decay toward the wall; only its `v` is removed, and the removed `v` reappears as `u` and
`w` in equal measure. The slope ratio near 1 is the envelope-free part of the failure, so it cannot be blamed on the
sharp top or on `c*`. Not separated: (i) the true shear grows as `1/y` below home and would turn the foot toward `u`;
(ii) isotropic births (W2); (iii) no viscous or nonlinear decay of the foot. The one robust number across LOOPB1 and
LOOPB2 is `-uv/vv` = 0.68 to 0.70 against 0.73 measured, which is already the wall-free value: it is not evidence
for the wall model.

## Standing after two frozen wall tests

- Exact and usable: the blocked mode (image term plus the vorticity it forces), checked numerically.
- Negative, twice: plane-wave Kelvin modes with an image term do not describe log-layer eddies, either as one local
  size (too much `ww`, `kappa` = 0.23) or as a scale-free family (foot five times too strong and isotropic in the plane).
- The measured log layer at `Re_tau` = 1000 is within 14% of the **wall-free** LOOP4 state on all four ratios; what
  separates the 5200 channel from it is the logarithmic growth of `uu` (and less of `ww`) from larger eddies.
- The Karman constant was not obtained: the only route found needs a spectrum-shape choice of order one.

## LOOPB3: wall-free LOOP4 state as the active part of the log layer (frozen 98d5768; `fpB3_active_ratio.py/.log`)

**Verdict as frozen: PASS**, at the edge. Blind to every scored file (READMEs and column headers only were read
before the freeze); no model was run, so there is no convergence check to make. The Lee-Moser channel values (5 to
6% above the prediction) had been seen and set the 10% limit.

Prediction: `-uv/vv = 0.127/0.182 = 0.698` in every log layer, at every Reynolds number.

| Flow (scored sets, `Re_tau` >= 900) | Sets | `Re_tau` | Mean `-uv/vv` | Error |
|---|---|---|---|---|
| Pipe (Pirozzoli) | 5 | 1117 to 12031 | 0.714 | +2.3% |
| Boundary layer (Schlatter & Orlu) | 5 | 974 to 1272 | 0.708 | +1.4% |
| Channel (Hoyas-Jimenez, Lozano-Duran) | 3 | 934 to 4179 | 0.746 | +6.9% |
| Couette (Pirozzoli; Hoyas-Oberlack) | 3 | 989 to 1975 | 0.761 | +9.0% |

- B3-a: worst single set 9.9% (Couette 986) against a 10% limit. B3-b: -0.021 per decade of `Re_tau` against 0.07.
- Every one of the 16 values is at or above the prediction except one pipe (-0.4%): a one-sided bias of 1 to 10%.
- Reported: across the scored sets `uu/q^2` rises by 0.053 per decade of `Re_tau`, `vv/q^2`, `ww/q^2`, `-uv/q^2`
  fall; the boundary layer at `Re_tau` 974 has ratios 0.529, 0.186, 0.285, 0.132 against LOOP4's 0.511, 0.182,
  0.306, 0.127. Couette flow has `vv/q^2` = 0.117, far from 0.182, yet `-uv/vv` within 10%: the ratio does separate
  the local eddies from whatever adds `uu` there.

Limits and rivals: 0.70 is close to the classical value of this ratio, so any model with it would pass; the test
shows the wall-free state is not contradicted by wall flows on the one quantity that large eddies cannot touch, and
no more. Couette passes by 0.1 percentage point; a 9% limit would have failed. Low-Reynolds-number sets (not
scored) are further off (Couette 507: +15%, channel 550: +12%). No assumption broke; X1 stands at this tolerance.

## LOOPB4: foot of a height-localised eddy in the measured shear (frozen 98d5768; `fpB4_localised_foot.py/.log`)

**Verdict as frozen: FAIL** (B4-a FAIL, B4-b FAIL). Not blind. Self-checks S1 (Orszag eigenvalue to 8 digits), S2
(wall-free limit reproduces LOOP2 within 1.8%) and S3 (refinement 4e-4) pass.

| | Model | Measured | Error | Limit |
|---|---|---|---|---|
| slope ratio `ww/uu` | 1.07 | 0.465 | +130% | 30% |
| `d(uu+)/d ln y` | -0.286 | -0.907 | -68% | 40% |
| `d(ww+)/d ln y` | -0.306 | -0.422 | -27% | 40% |

Variants: ratio 1.00 to 1.04 for a lower home, a narrower birth and `c* = 3`; the slopes move between -0.14 and -0.65.
- The plane wave's defect is gone in one sense: the foot now decays toward the wall (`rho_uu` falls from 0.62 at
  `y/delta` = 0.15 to 0.12 at 0.042 and 0.03 at 0.01). But it decays too fast: a logarithmic `uu` needs a foot that
  is flat in `y`, and this one falls roughly as `y`. So the model eddy has no logarithmic footprint at all.
- The ratio is again 1. Three treatments of the foot (LOOPB2 plane wave at the home rate, 1.03; this one at the
  local rate, 1.07; all variants) give `ww = uu` below the eddy.

**Assumptions that broke.** (i) Y1 as applied to the foot: a rate proportional to the *local* shear damps the lower
part of a large eddy at the rate of the small eddies living there (`d` grows as `1/y`), which contradicts "the rate
belongs to the eddy". LOOPB2 used the home rate everywhere and had the opposite fault. (ii) Common to LOOPB2 and
LOOPB4, and therefore the better-supported culprit for the ratio: **isotropic births** (W2/Y2). Where `v` is blocked
there is no lift-up, the foot is the pressure-driven image field, and for births isotropic in direction that field
has equal `u` and `w`. The measured factor of two in favour of `u` cannot come out of this model without births
that prefer streamwise-elongated shapes, or a nonlinear term that is not a replacement by isotropic modes.
The weak point named in the freeze (the window lies inside the birth envelope) is not the cause: the narrower
birth gives 1.04.

## LOOPB6: what should differ between wall flows (frozen d4f4285; `fpB6_flow_dependence.py/.log`)

**Verdict as frozen: PASS.** Blind to the open-channel and Sillero boundary-layer rows, and to the variation with
height in every set (only full-window medians had been seen). No model run, so no convergence check applies.

Derived: the local operator in the log layer is the same in Couette, channel, pipe and boundary-layer flow, so the
local model predicts the same `-uv/vv` in all of them (no bias, no ordering). Flows can differ only through eddies of
size `delta`, whose `vv` and `-uv` at height `y` fall as `(y/delta)^2`; so differences must vanish toward the wall.

| Flow (`Re_tau` >= 1900) | inner (`y+` >= 100, `y/delta` <= 0.06) | outer (`y/delta` 0.10 to 0.15) |
|---|---|---|
| Pipe (4 sets) | 0.735 | 0.699 |
| Channel (3) | 0.749 | 0.734 |
| Couette (1) | 0.752 | 0.751 |
| Open channel (3, unused before) | 0.749 | 0.734 |
| Boundary layer (1, unused before) | 0.733 | 0.703 |

- B6-a: inner spread 2.5% (limit 3%). B6-b: inner spread 2.5% against outer 7.1% (limit: at most half).
- So the flow dependence seen in LOOPB3 is an outer effect, as derived. But the common inner value is 0.744, which
  is **6.6% above** the wall-free LOOP4 value 0.698. The "one-sided bias" of LOOPB3 is therefore mostly the local
  state's own error (about +7%, the same in every flow), partly hidden in pipes and boundary layers by an outer
  effect that lowers the ratio there. LOOP4's `vv` is too high or its `-uv` too low by about 7% in the log layer.
- Replay remark: Sillero 6500 was committed earlier as raw files (`wall_budget_dns/zpg_sillero`) and used by
  another line; "unused" meant unused in this line, its rows never read here.
- Limits: only one Couette and one boundary-layer set reach `Re_tau` 1900; the inner sub-window has 3 to 6 points
  in the `Re_tau` 2000 sets; margin of B6-a is small (2.5 against 3). Unused sets, full window: open channel +4 to
  +6.5%, Sillero boundary layer +0.5 to +1.8% (inside the LOOPB3 limit of 10%).

## LOOPB5: births derived from the nonlinear term (frozen d4f4285; `fpB5_triad_births.py`): RUN NOT FINISHED

No final verdict: the run was not finished at hand-over (10:51 UTC) and `fpB5_triad_births.log` is PARTIAL. What it
had printed: T1 PASS (9.3e-3), T2 PASS (LOOP4 state recovered), and the base-grid scan over `s`, all 19 fixed points
converged. Maximum growth at `s* = 1.2` (interior), growth rate 0.078, ratios 0.436, 0.243, 0.321, 0.039.
- **B5-a will FAIL as frozen whatever the remaining checks give:** `-uv/q^2` = 0.039 against 0.139 (-72%), `vv` +29%,
  `uu` -17%. No `s` on the grid gives `-uv/q^2` above 0.039. Births that inherit the parents' covariance through the
  triangle destroy the shear stress and the growth (0.078 against 0.253 with isotropic births).
- B5-b (wall foot), T3, T4 and the LOOPB4-operator variant had not printed. No number for the slope ratio exists.
- Caution before naming the assumption: T1 tests the birth formula only on an isotropic population. A coding error
  that shows only for anisotropic populations (index order in the second pairing, the direction bins near the poles)
  is NOT excluded and must be checked by an independent evaluation of `F` for one anisotropic test population before
  Q1/Q2 are blamed. If the code is right, the candidates are Q2 (equal-sided triangles for sheared modes) and Q3
  (LOOP4 removal rate kept while the births changed); LOOP8's simpler form did not lose the stress (0.127).

**LOOPB5 finished at 10:54 UTC; the log is now COMPLETE and supersedes the paragraph above. Verdict as frozen: FAIL**
(B5-a FAIL, B5-b FAIL; T1-T3 pass, T4 fails: the refined grid picks `s* = 1.1`, not 1.2; refinement change 1.6%).
- B5-a: `-uv/q^2` 0.039 (-72%), `vv` +29%, `uu` -17%, `ww` +12% against a 15% limit.
- B5-b: foot ratio `ww/uu` 0.782 over the window (refined 0.788) against 0.465 (+68%, limit 30%). Isotropic births in
  the same code give 1.009. So derived births move the ratio the right way (1.01 to 0.78; 0.55 at `s = 0.45`; 0.85 in
  the LOOPB4 operator against 1.07) but not far enough, and at the price of losing the straight-shear state.
- The possible coding error in `births` (above) is still unchecked; no assumption is named as broken until it is.
- **Update (replay, `REPLAY_REPORT_B3_B6.md`):** an independent evaluation on an anisotropic population agrees with
  `births` to 3.8e-4; the index pairing is right. Direction binning on the 24 x 48 grid errs by up to 7.6% per
  component, far too little to explain -72%. **Assumption that broke: the combination Q1-Q3** (quasi-normal births,
  equal-sided triangles, LOOP4's removal rate kept while the births changed); this test does not separate them.
  Replay remarks: T4 compared `s*` only within 0.1 of the base-grid value; B5-b took mean(ww)/mean(uu) over 5 values
  of `c` (the freeze did not fix the order).

## LOOPB7: one damping per eddy, its home rate, over its whole height (frozen df9fbc4; `fpB7_home_rate.py/.log`)

**Verdict as frozen: FAIL** (S3 refinement fails, so B7-a, B7-b and B7-c all FAIL). B7-a/b not blind; B7-c blind.

Derived: the renewal/Lyapunov identity LOOPB4 relied on holds only for one scalar rate per eddy (a replacement removes
the whole eddy at once). LOOPB4's damping `d(y)`, which varied with height inside one eddy, broke it. The model's own
statement is the home rate `d_h = 0.274 |dU/dy|(y_h)` = 1.63 (in `u_tau/delta`), uniform over the eddy. On paper,
below the eddy `v ~ K y` and the local shear `~ 1/y` lift it into `u` at a rate independent of `y`. So with the
home rate the `u` foot is flat in `y` (a log footprint) and `w` gets nothing from lift-up.

| | Model (N 200, 10x12) | refined (N 300, 14x16) | Measured | Limit |
|---|---|---|---|---|
| slope ratio `ww/uu` | 0.575 | 0.524 | 0.465 | 30% |
| `d(uu+)/d ln y` | -1.95 | -2.05 | -0.907 | 40% |
| `d(ww+)/d ln y` | -1.12 | -1.08 | -0.422 | 40% |

- S1, S2 pass; S4 (stability, reported) holds; **S3 fails: 9% change of the ratio on refinement (limit 2%)**. So no
  part can pass. As computed, B7-a would be inside 30% at both resolutions (+24%, +13%); B7-b is far outside.
- B7-c (blind, slopes never computed before): measured ratios pipe 6000 0.454, pipe 12000 0.376, channel 4200 0.661,
  open channel 6000 0.458; the model's 0.575 is within 30% of three, outside for pipe 12000 (+53%).
- What moved, as derived: the ratio went from 1.07 (LOOPB4, local rate) to 0.52-0.58 with the **same isotropic
  births**; `rho_uu` now rises slowly with height through the window (1.37 to 2.69 in units of `Z` from 0.042 to
  0.15) instead of as `y`. Variants: `c* = 3` gives 0.450; `y_h = 0.3` 0.588; `w = y_h/4` 0.585 with slopes
  -0.91 and -0.53, the only variant near the measured slopes (not scored).
- Measured slope ratios differ between flows and Reynolds numbers more than I expected (0.38 to 0.66); the claim
  "one ratio for every high-`Re` log layer" is itself in doubt at the 30% level.

**Convergence diagnostic after the verdict (`fpB7b_convergence.py/.log`; does not change it).** `N` 200 against 300:
no change (0.5752, 0.5753; 0.4928 at 20 x 24 on both). Directions: 10x12 0.575, 14x16 0.524, 20x24 0.493,
28x32 0.486 (last step 1.4%). Slopes at 28x32: `uu` -2.14, `ww` -1.04. So the converged ratio is about 0.48-0.49,
**4 to 5% above the measured 0.465**, while the slopes stay 2.4 times too large. A reading, not a pass: the test as
frozen could not converge, and 0.465 had been seen.

**Assumptions that broke.** (i) The frozen numerics: the direction count (not `N`) does not resolve the foot when the
damping is weak (lift-up concentrates the response near `kx = 0`). (ii) The size of
the foot: with the home rate the foot is now too **strong** by a factor 2 in the slopes, the opposite of LOOPB4.
The slopes depend on `Z` (one eddy's `-uv` integral) and on the eddy family (Y3, sharp top at `y_h = 0.5 delta`),
which this test did not change. Not broken: the derived claim that the rate, not the births, sets most of the
ratio; LOOPB5's derived births are not needed for the ratio to fall below 1.

## LOOPB8: the one-sided bias of LOOPB3 from transport (frozen df9fbc4; `fpB8_bias_transport.py/.log`)

**Verdict as frozen: FAIL** (B8-a FAIL, B8-c FAIL, B8-b PASS). Not blind for the ratios, blind for `P/eps`; B8-c
(El Khoury pipe 1000) blind in full. No model run; thinning changes no median by more than 0.3%.

Derived: (1) the common inner offset of LOOPB6 (+6.6%) equals LOOP4's offset against measured homogeneous shear
(`rho_0` = 0.742 from Tavoularis & Corrsin): it is the wall-free state's own error, not a wall effect (`-uv/vv` of
LOOP4 moves from 0.746 to 0.646 as `s` goes from 0.40 to 0.50 while the growth rate changes by 0.4%). (2) Exact
local balance `P - eps + T = 0`. Closure Z2: imported energy (`r = P/eps < 1`) carries `vv` but no `-uv`, so
`-uv/vv = rho_0 r`; Z3: export leaves the shape unchanged.

| Set (`Re_tau`) | `r` median | measured | predicted | error | constant `rho_0` |
|---|---|---|---|---|---|
| channel Lee-Moser 1000 | 0.967 | 0.746 | 0.718 | -3.8% | -0.5% |
| channel Lee-Moser 5200 | 1.068 | 0.731 | 0.742 | +1.5% | +1.5% |
| Couette Hoyas-Oberlack 2000 | 1.079 | 0.750 | 0.742 | -1.0% | -1.0% |
| boundary layer Schlatter-Orlu 974-1272 (5) | 0.93-0.96 | 0.705-0.711 | 0.687-0.709 | -3.1 to +0.6% | +4.4 to +5.4% |
| boundary layer Sillero 1307 | 0.965 | 0.707 | 0.716 | +1.3% | +5.0% |
| boundary layer Sillero 1989 | 1.002 | 0.711 | 0.742 | **+4.5%** | +4.5% |
| pipe El Khoury 999 (blind) | 0.943 | 0.730 | 0.700 | **-4.1%** | +1.7% |

- B8-b: mean absolute error 1.9% against 3.7% for the constant (limit 2.8%): PASS.
- **The sub-windows contradict Z2.** Sillero 1989: inner `r` 0.949, measured 0.733; outer `r` 1.005, measured 0.703.
  Lee-Moser 5200: `r` 1.05 in both, measured 0.745 inner and 0.721 outer. Hoyas Couette: inner `r` 0.974,
  outer 1.095, measured 0.752 and 0.751. The ratio falls toward the outer edge where `r` does not, and in the
  boundary layer it is lowest where `r` is highest. The B8-b improvement comes from the boundary layers having
  `r < 1` on average in the full window, not from the mechanism.
- Reported: digitised pipes (Pirozzoli 2000 to 6000) have `r` 1.13 to 1.15 and measured 0.707 to 0.721: with
  `r > 1` the formula gives 0.742, +3 to +5%; the digitised Couette 986 gives -3.9%; El Khoury 550: -15%.

**Assumption that broke: Z2** (energy brought by transport is stress-free and is what lowers the ratio toward the
outer edge). The outer drop of LOOPB6 is not set by the local `P/eps`. What stands: the attribution of the inner
offset to the wall-free state (step 1). Reading after the verdict, not scored: the constant `rho_0` is within 1.5%
of the channel and Couette sets and +1.7% on the blind pipe, but 4.4 to 5.4% high on every boundary layer. The outer drop is still unexplained; the rival named in the freeze (the eddies of
size `delta`, which differ between flows) is untested.
