# Screen S-RSM: the published transported-stress model on four flows

Plan: [screen_rsm_plan.md](screen_rsm_plan.md). Screen-grade: not evidence, no score. Model:
`src/turbmom/b1d_rsm.py`, the published constants. Points and status rules: `src/turbmom/b1d_rsm_screen.py`.

## Definitions, committed before any of these points was solved

- **Friction** is the wall stress; each wall by itself. Error = model / simulation - 1.
- **Rotating channel:** Re_b = 20000, Ro = 0.15, 0.45, 0.9, 1.5 (`brethouwer2017_table1.dat`); friction u_tau^2/U_b^2 =
  (Re_tau/Re_b)^2. Flow rate fixed, pressure gradient solved for.
- **Curved channel:** Re_b = 40000; C_f = 2 |column 10 at the wall row| / Re_b, as `tools/b1d_rows.py`. Flow rate fixed,
  K solved for. **U_b is the area (r-weighted) mean**, which the simulation held fixed (the files give 1.000005; the
  plain gap mean gives 0.998-0.99997, although the data README and `b1d.py` use it). The gap mean is solved too, with the
  same grids and starts, and printed beside. *History:* this page first made the gap mean primary; the coordinator, who
  checked the files, changed it after both had been run once. The two differ by at most 0.4% in C_f.
- **Rotating pipe:** the Re_tau0 1140 series (Re_b 44001), N = 0 to 4, the run of each N in Table 1 of the paper (N = 4:
  the first 15R run). lambda = 8 tau_w/U_b^2, relative to the model's own N = 0; simulation value lambda(N)/lambda_0
  with lambda_0 = 21.352e-3 (column 17, the paper's reference). The N = 0 file of that series gives 21.188e-3 (column
  12), printed beside. Frame rotating with the pipe. **Swirl exponent:** least-squares slope of ln V against ln r over
  0.3 <= r/R <= 0.7, V the absolute azimuthal velocity (the rotating-frame value plus Omega r).
- **Plane Couette** (*correction made by the coordinator before any Couette solve*): the plan's "Lee & Moser cases 507
  and 986" are Pirozzoli, Bernardini & Orlandi (2014), `coue507.dat` and `coue986.dat`. C_f = 2/u_c+^2 as
  `tools/b1d_rows.py` (u_c+ extrapolated to the centreline), interpolated log-log between the files' own Re_tau 509.47
  and 989.39. The model is solved at Re_tau = 700 (wall stress fixed, wall speed solved for). **Not blind:** the two end
  points are flows of benchmark rows.
- **Numerics** (revised after the first run, see "Iteration" below): n = 200 and 400 intervals (doubling on to 3200 until every wall's friction changes by less than 0.5%),
  starts nu_t x 1 and x 10 on the finest grid, tolerance ten times tighter moving friction by less than 0.05%.
  Status, in order: unconverged; laminar (both starts, largest nu_t/nu below 1); not unique; ok.

## Iteration (changed after the first run, the same day)

CI showed that the first run's status words depended on the processor: the Newton iteration of `solve()` accepts or
rejects a step on a residual test, and at stiff points rounding sent it down different paths (Ro 1.5 converged on
AVX-512 and not on AVX2; two curved points swapped "ok" and "unconverged"). The screen now uses `solve_march`: every step
accepted, damped to a relative change of 0.3, the time step a continuous function of that change (cap 3, then 0.3, in
half-width over u_tau). Each start is solved from its field on 200 intervals and carried to the finer grids. Nothing
numeric is printed for a solve that does not converge. The screen logs were identical on both processor classes where
converged values are concerned. Converged friction values did not change. Status words that changed: rotating Ro 1.5 ok
to **unconverged** (the second start has no converging path), curved r_c/H 3 unconverged to **ok**. No mild point changed,
and no verdict line.

## Results (screen-grade)

Logs in `validation/`: `turbmom_b1d_rsm_screen_{rotch,curved,pipe,couette,budgets}.log`. Error = model / simulation - 1.

**Rotating channel**, Re_b 20000, friction u_tau^2/U_b^2

| Ro | wall | model | simulation | error | status | n |
|---|---|---|---|---|---|---|
| 0.15 (mild) | unstable | 2.872e-3 | 3.064e-3 | -6.3% | ok | 800 |
| | stable | 1.178e-3 | 1.702e-3 | **-30.8%** | ok | 800 |
| 0.45 | unstable | 2.450e-3 | 2.323e-3 | +5.5% | ok | 400 |
| | stable | 5.183e-4 | 8.821e-4 | -41.2% | ok | 400 |
| 0.9 | unstable | 1.749e-3 | 1.146e-3 | +52.6% | **unconverged** (second start fails) | 400 |
| | stable | 4.604e-4 | 3.331e-4 | +38.2% | unconverged | 400 |
| 1.5 | unstable | 4.438e-4 | 3.423e-4 | +29.7% | **unconverged** (second start fails) | 400 |
| | stable | 2.448e-4 | 2.132e-4 | +14.9% | unconverged | 400 |

**Curved channel**, Re_b 40000, C_f (area-mean bulk velocity; gap mean beside)

| r_c/H | wall | model | simulation | error | status | gap-mean error |
|---|---|---|---|---|---|---|
| 40.5 (mild) | convex | 4.575e-3 | 4.231e-3 | +8.1% | ok | +8.2% |
| | concave | 5.404e-3 | 5.879e-3 | -8.1% | ok | -8.0% |
| 20 (mild) | convex | 4.193e-3 | 4.057e-3 | +3.3% | ok | +3.4% |
| | concave | 5.692e-3 | 6.170e-3 | -7.7% | ok | -7.7% |
| 10 | convex | 3.647e-3 | 3.816e-3 | -4.4% | ok | -4.2% |
| | concave | 6.013e-3 | 6.361e-3 | -5.5% | ok | -5.3% |
| 6 | convex | 3.154e-3 | 3.532e-3 | -10.7% | ok | -10.4% |
| | concave | 6.195e-3 | 6.405e-3 | -3.3% | ok | -3.0% |
| 3 | convex | 2.192e-3 | 2.877e-3 | -23.8% | ok | -24.1% |
| | concave | 6.241e-3 | 6.203e-3 | +0.6% | ok | +0.3% |

**Rotating pipe**, Re_b 44001, lambda relative to N = 0

| N | lambda model | lambda simulation | model ratio | simulation ratio | error | error, column 12 reference | status | n |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.022139 | 0.021188 | 1 | - | (absolute +4.5%; +3.7% on column 17) | - | ok | 400 |
| 0.25 (mild) | 0.021079 | 0.019562 | 0.952 | 0.916 | +3.9% | +3.1% | ok | 400 |
| 0.5 (mild) | 0.018114 | 0.016982 | 0.818 | 0.795 | +2.9% | +2.1% | ok | 400 |
| 1 | 0.005572 | 0.013158 | 0.252 | 0.616 | -59.2% | -59.5% | ok | 400 |
| 2 | - | 0.010806 | - | 0.506 | - | - | **unconverged** (both starts) | - |
| 4 | 0.001455 (first start) | 0.009441 | 0.066 | 0.442 | -85.1% | -85.3% | **unconverged** (second start) | 400 |

At N = 4 the first start converges to the laminar value, 64/Re_b = 1.455e-3; the second does not converge, so the status
is unconverged and no laminar answer is claimed. At N = 2 neither start converges.

| Swirl exponent, r/R 0.3-0.7 | N 0.25 | 0.5 | 1 | 2 | 4 |
|---|---|---|---|---|---|
| model | 2.02 | 1.98 | 1.73 | - | 1.00 |
| simulation | 2.02 | 2.02 | 1.87 | 1.61 | 1.38 |

**Plane Couette**, Re_tau 700, C_f (both walls, by symmetry)

| model | simulation | error | status | n |
|---|---|---|---|---|
| 4.439e-3 | 4.680e-3 | **-5.1%** | ok | 400 |

The miss of the 5% line is 0.1 point. The lower end point's two published definitions differ by 0.28% in C_f, which
would move the error by about 0.15 point. The verdict below does not turn on it.

## Verdict, the plan's lines applied literally

| Flow | Mild points inside 5% | A mild point above 15% or laminar |
|---|---|---|
| rotating channel | no | **yes** (stable wall, Ro 0.15, -30.8%) |
| curved channel | no (worst 8.1%) | no |
| rotating pipe | **yes** | no |
| Couette | no (-5.1%) | no |

- **Keep** needs 3 of 4 flows inside: **not met** (1 of 4).
- **Drop** needs two or more flows above 15% or laminar at a mild point: **not met** (1 of 4).
- So: **in between**. "Keep it only if the failing term can be named from the budgets of the same solves."
  **It cannot be named as shown** (next section): the budgets say which stresses are wrong and which terms carry the
  balance, and there is no simulation budget at any screen point to say which modelled term is at fault. The candidates
  below are suspicions. Whether that is enough is the coordinator's and judge's call.

**Against what was expected:** trends right at mild points; pipe mild points inside 5% and too much drag reduction from
N = 1 (both as expected, the size at N >= 1 much larger); curved channel outside 5% at mild curvature (not expected);
stable side of the rotating channel loses too much friction already at Ro 0.15 (expected from 0.45); Couette 5% low
(within the expected 3-15%).

## Budgets: what is shown and what is suspected

Stresses in u_tau^2 of the simulation's wall; numbers from the budgets log.

| Point | Shown | Suspected (not tested) |
|---|---|---|
| curved, concave, r_c/H 40.5-10 (-8 to -5%) | uv 5-10% low at y/H 0.03-0.3 and vv 18-25% low at y/H 0.03; streamwise stress far low at y/H 0.3 (2.0 against 3.3 at 40.5); the model's velocity peak sits near mid-gap (0.50-0.51 at 40.5 and 20), the simulation's further out (0.63-0.67). uv balance: production against slow and rapid pressure-strain and, near the wall, phi_w; turbulent diffusion and convection are under 3% of production | the large longitudinal (Taylor-Gortler) motions on the concave side are missing, which no 1-D mean closure carries; else the pressure-strain |
| curved, convex, r_c/H 40.5 (+8%) | uv 9-13% high (y/H 0.03-0.3): the stabilised side is not suppressed enough. At 6 (-11%) uv is 10-20% low: suppressed too much. The same term balance in both | the curvature response of the pressure-strain (rapid part) together with the eps equation; a single factor cannot do both signs |
| rotating channel, stable wall (-31%, -41%) | at y/H 0.03-0.3 the uv balance is mostly the two exact terms, production and Coriolis, nearly cancelling (Ro 0.45: 0.144 and -0.137 at 0.1); uv is near zero there at Ro 0.45. No simulation profiles | the normal-stress split <uu> - <vv> that sets the Coriolis term, hence pressure-strain or dissipation anisotropy in the normal-stress equations. The preprint Yin 2026 blames the quasi-linear SSG term |
| rotating pipe, N 1 (-59%) | the turbulence is dying: at y/H 0.03-0.3 uv is 0.24-0.29 against 0.66-0.84 and the azimuthal stress 0.96-1.9 against 2.1-2.5; the radial stress is halved next to the wall (0.39 against 0.77). In the <u_r u_z> balance the Coriolis term cancels 85-105% of production; at N = 0 the model matches the profiles closely in the log layer | pressure-strain under rotation (exact terms are not in doubt); the simulation file has no <u_r u_theta> or <u_theta u_z>, so the exact terms cannot be checked against it |
| Couette (-5.1%) | U+ is 2-3% low at y+ 50-100 and the centre value is high (21.23 at y+ 700, against 20.67 from the friction target): the excess is built in the core, where the shear stress is 0.994 against 1.000, and 0.006 of viscous stress over several hundred wall units is units of U+. The core uv balance is local (no diffusion): production against pressure-strain. Streamwise stress half the simulation's | the large streamwise rolls of Couette flow, not representable here; else the core length scale (eps equation) |

**Ro 1.5** has no budget: the point is unconverged.

**Not done:** no term was switched off or altered to test a suspicion (each would be a new screen). Budgets for
unconverged points are not given.

## Solves made, and limits

Only the listed points were solved, each with the published constants: 4 rotating-channel, 5 curved (both bulk
definitions), 6 pipe, 1 Couette. No benchmark row; the Couette end points are row flows, so that comparison is not blind.
No injection/suction data. Frame invariance and the driving-value unknown were checked without solving a flow
(`turbmom_b1d_rsm_laminar`, `turbmom_b1d_rsm_mms`). One solver fault was fixed during the screen, found without using a
target: with the Couette wall speed as the unknown, fixing the stress on the other wall made every step fail; the stress is
now fixed on the moving wall (same converged solution by the momentum balance). The unconverged points may be limits of
my Newton iteration rather than of the model. There is no second code.

## Control added after the plan (does not enter the verdict)

Asked by the coordinator after the results above were seen; written here before it was solved. The model on the plane
channel with neither rotation nor curvature, at the screen's bulk Reynolds number: Re_b = 20000 on the half gap (which
is also Re_b = 40000 on the full gap, so one flow serves both), flow rate fixed, against `brethouwer2017_table1.dat` at
Ro = 0 (Re_tau 1000). Same grids, starts and status rules. It is not a benchmark row (the channel rows are given by
Re_tau: 186, 547, 934, 2004, 4179).

## Analysis asked after the results

Logs `turbmom_b1d_rsm_screen_control.log` and `..._analysis.log`. No constant changed, no altered model solved.

**Control (does not enter the verdict):** plane channel at Re_b 20000 (half gap): u_tau^2/U_b^2 2.5038e-3 against
2.5000e-3, **+0.2%**, both starts, ok. So the screen's errors are errors in the **response** to rotation and curvature.

**Response:** (model friction / model plane) against (simulation / simulation plane). "Share" is model change over
simulation change; 1 is right.

| Point | wall | model | simulation | share |
|---|---|---|---|---|
| rotating Ro 0.15 | unstable | 1.148 | 1.225 | 0.65 |
| | stable | 0.471 | 0.681 | 1.66 |
| rotating Ro 0.45 | unstable | 0.979 | 0.929 | 0.30 |
| | stable | 0.207 | 0.353 | 1.23 |
| curved 40.5 | convex | 0.914 | 0.846 | 0.56 |
| | concave | 1.079 | 1.176 | 0.45 |
| curved 20 | convex | 0.837 | 0.811 | 0.86 |
| | concave | 1.137 | 1.234 | 0.58 |
| curved 10 | convex, concave | 0.728, 1.201 | 0.763, 1.272 | 1.15, 0.74 |
| curved 6 | convex, concave | 0.630, 1.237 | 0.706, 1.281 | 1.26, 0.84 |
| curved 3 | convex, concave | 0.438, 1.246 | 0.575, 1.241 | 1.32, 1.02 |

**Homogeneous limits.** The model's own routine, homogeneous shear at P/eps = (Ce2-1)/(Ce1-1) = 1.886:

| | turbulent equilibrium exists for | exact linear instability |
|---|---|---|
| rotating shear | -0.076 < Om/S < 0.521 | 0 < Om/S < 0.5 |
| curved shear, g = dU/dr - U/r | -0.521 < (U/r)/g < 0.076 | -0.5 < (U/r)/g < 0 |

The two are mirror images. -<uv>/k is 0.32 at zero, 0.28 and 0.20 at Om/S = -0.02 and -0.05, and 0.39 at +0.05.

**Local ratios in the solutions** (y/H 0.03, 0.1, 0.3): rotating Ro 0.15 stable wall -0.011, -0.036, -0.074; Ro 0.45
stable -0.02, -0.04, -0.36; Ro 1.5 unstable 0.81, 0.62, 0.53; curved 40.5 and 20 between 0.0014 and 0.055 in size.

### The three questions

**1. Rotating channel, stable wall at Ro 0.15, and the other sign at Ro 1.5.**
- *Shown:* at Ro 0.15 the stable side sits at Om/S -0.04 to -0.07, at the edge of the model's own equilibrium (-0.076),
  and its friction falls 1.66 times too far.
- *Ro 1.5 is unconverged* (no status "ok"), so nothing is shown there. For information only: the first-start solution
  (values in the rotating-channel log) makes 0.95 and 0.99 of the simulation's change against the control, its +30% and
  +15% being large in ratio because little friction is left.
- *Shown, rapid pressure-strain against linear theory:* linear theory fixes neutrality at Om/S = 0 and 0.5. The model
  restabilises at 0.521, close to 0.5 (SSG's constants were chosen for that). Below zero linear theory says stable and
  says nothing about how far nonlinear turbulence survives, so **it does not convict the rapid term**.
- *Shown, scale equation:* the eps equation has no rotation term; Ce1 and Ce2 set the P/eps at which the equilibrium
  must sit, so they set -0.076 **together with** the pressure-strain constants. There is no simulation eps at these
  points: whether eps is too high or too low for its k cannot be told.
- *Shown, wall blending:* phi_w and the wall eps tensor contain no rotation. At Ro 0.15 alpha is 0.88-0.99 beyond
  y/H 0.1 on the stable side and phi_w is negligible in the uv balance there. At Ro 0.45 and 1.5 alpha is only 0.3-0.6
  at y/H 0.03-0.1 on the stable side, so there the wall form does cover part of the region.
- *Suspected:* the stable-side over-suppression is the edge of existence, set jointly by the slow and rapid
  pressure-strain and Ce1, Ce2. **One term is not identified.**

**2. Curved channel at 40.5.** *Shown:* the two walls are one fault, not opposite ones: the model makes 56% of the
convex change and 45% of the concave one; a friction too high on one side and too low on the other follows. *Shown:* the
local ratios (0.0015 to 0.025) are far inside the equilibrium range. *Differs from 1:* the rotating stable wall
over-responds near the edge, the convex wall under-responds far from it. *Suspected:* one cause with two faces, a
response that is too weak near zero and then ends too abruptly; this would be the pressure-strain with the eps equation.
Rolls could add to the concave shortfall but cannot explain the convex one by the same argument. Not tested.

**3. The control** is above: the plane channel is right to 0.2%.

So the condition of the "in between" line, **the failing term named from the budgets, is not met**: what is shown is
where the model fails (its response, not its baseline) and that no single term can be singled out from these solves.

### What the two starts did

| Point | start 1 | start 10 |
|---|---|---|
| rotating Ro 0.9 | converges (1.749e-3, 4.604e-4) | does not converge: no second solution is shown, and none is excluded |
| rotating Ro 1.5 | converges (4.438e-4, 2.448e-4) | does not converge |
| rotating pipe N 2 | does not converge | does not converge |
| rotating pipe N 4 | converges to the laminar value | does not converge |

An earlier version of this table gave residuals and decaying k for unconverged runs. Those numbers depend on the machine
and have been removed, with the reading "laminar from both starts" at N = 2.
