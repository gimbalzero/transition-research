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
- **Numerics:** n = 200 and 400 intervals (doubling on to 3200 until every wall's friction changes by less than 0.5%),
  starts nu_t x 1 and x 10 on the finest grid, tolerance ten times tighter moving friction by less than 0.05%.
  Status, in order: unconverged; laminar (both starts, largest nu_t/nu below 1); not unique; ok.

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
| 1.5 | unstable | 4.438e-4 | 3.423e-4 | +29.7% | ok | 400 |
| | stable | 2.448e-4 | 2.132e-4 | +14.9% | ok | 400 |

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
| 3 | convex | 2.192e-3 | 2.877e-3 | -23.8% | **unconverged** (second start fails) | -24.1% (ok) |
| | concave | 6.241e-3 | 6.203e-3 | +0.6% | unconverged | +0.3% (ok) |

**Rotating pipe**, Re_b 44001, lambda relative to N = 0

| N | lambda model | lambda simulation | model ratio | simulation ratio | error | error, column 12 reference | status | n |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.022139 | 0.021188 | 1 | - | (absolute +4.5%; +3.7% on column 17) | - | ok | 400 |
| 0.25 (mild) | 0.021079 | 0.019562 | 0.952 | 0.916 | +3.9% | +3.1% | ok | 400 |
| 0.5 (mild) | 0.018114 | 0.016982 | 0.818 | 0.795 | +2.9% | +2.1% | ok | 400 |
| 1 | 0.005572 | 0.013158 | 0.252 | 0.616 | -59.2% | -59.5% | ok | 400 |
| 2 | 0.002149 (0.001589) | 0.010806 | 0.097 | 0.506 | -80.8% | -81.0% | **unconverged** | 3200 |
| 4 | 0.001800 (0.001455) | 0.009441 | 0.081 | 0.442 | -81.6% | -81.8% | unconverged | 3200 |

At N = 2 and 4 the iteration does not converge and the shear stresses vanish; several grids sit at 64/Re_b = 1.455e-3,
the laminar value. **Suspected** laminar solutions, not shown.

| Swirl exponent, r/R 0.3-0.7 | N 0.25 | 0.5 | 1 | 2 | 4 |
|---|---|---|---|---|---|
| model | 2.02 | 1.98 | 1.73 | 1.01 | 1.00 |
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
| rotating channel, unstable wall, Ro 1.5 (+30%) | vv reaches 9.7; the rapid pressure-strain is the largest modelled term in uv (+0.39 against production -2.0 at y/H 0.3) | the rapid pressure-strain |
| rotating pipe, N 1 (-59%) | the turbulence is dying: at y/H 0.03-0.3 uv is 0.24-0.29 against 0.66-0.84 and the azimuthal stress 0.96-1.9 against 2.1-2.5; the radial stress is halved next to the wall (0.39 against 0.77). In the <u_r u_z> balance the Coriolis term cancels 85-105% of production; at N = 0 the model matches the profiles closely in the log layer | pressure-strain under rotation (exact terms are not in doubt); the simulation file has no <u_r u_theta> or <u_theta u_z>, so the exact terms cannot be checked against it |
| Couette (-5.1%) | U+ is 2-3% low at y+ 50-100 and the centre value is high (21.23 at y+ 700, against 20.67 from the friction target): the excess is built in the core, where the shear stress is 0.994 against 1.000, and 0.006 of viscous stress over several hundred wall units is units of U+. The core uv balance is local (no diffusion): production against pressure-strain. Streamwise stress half the simulation's | the large streamwise rolls of Couette flow, not representable here; else the core length scale (eps equation) |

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
