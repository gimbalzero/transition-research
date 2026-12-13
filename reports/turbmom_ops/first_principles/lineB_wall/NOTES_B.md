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
  6.4e-6, 1.6e-6 at 1600, 2000, 4000, 8000 steps). Both failures are in how the checks were written, not in the
  fields; the verdict stays FAIL either way because `ww` and `kappa` are far outside.
- Model's own pressure transport by the image term: 10% of production (inside the 20% stated).
- Reported forks: discrete cascade `c* = 1.18`, ratios 0.517, 0.099, 0.383, 0.071, `kappa = 0.307`; uniform-rate
  form `c* = 0.95`, ratios 0.528, 0.084, 0.389, 0.068, `kappa = 0.237`. Both are worse on the ratios.

What the table against `c` shows (diagnostic, read after the numbers):
- Blocking acts in one direction only: as `c` falls, `vv` and `-uv` fall and the energy goes to `ww` (0.306 wall-free,
  0.324 at `c = 2`, 0.407 at `c = 1`). `uu/q^2` hardly moves (0.51 to 0.53). The measured log layer has **less** `ww`
  and **more** `uu` than homogeneous shear. No value of `c` gives that: the best worst-error over the whole table is at
  `c >= 5` (the wall-free state), 25% on `ww`. The weak point named in the freeze is what happened.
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
- What is wrong in number: the foot of the model eddy is far too strong and has no preference for the stream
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
