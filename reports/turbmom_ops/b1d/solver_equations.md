# B1D 1-D solver: the equations and definitions both codes implement

SPEC.md governs; this page only writes out what it and design section 6 name, so that two codes can be written from
the same statement and not from each other. Nothing here is a result. Parameters of the verification cases are in
[`solver_cases.json`](solver_cases.json); none of them is a row.

## 1. Common
Unknowns of the first code: between smooth walls `omega^(-1/2)`, on rough walls `omega` (section 8, row 17). The equations
below do not depend on that choice.
`mu` laminar viscosity, `mu_t` eddy viscosity, `rho` density, `nu = mu/rho`, `d` distance to the nearest solid wall,
`m = 0` planar, `m = 1` cylindrical (operator `(1/r^m) d/dr (r^m ...)`). Incompressible: `rho = 1`, `mu = nu`.

Momentum, axial component `u`:
`(1/r^m) d/dr [r^m (mu+mu_t) du/dr] + G - rho V du/dr = 0`, `G` = driving force per unit volume (`-dp/dx`),
`V` = constant transpiration velocity (zero except injection/suction).

Momentum, azimuthal component `w` (curved channel, rotating pipe):
`(1/r^2) d/dr [r^2 (mu+mu_t) r d(w/r)/dr] + G/r = 0`, `G = -dp/dtheta`.

Strain magnitude `S = sqrt(2 S_ij S_ij)`: `sqrt((du/dr)^2 + (dw/dr - w/r)^2)`.
Vorticity magnitude `W`: `sqrt((du/dr)^2 + (dw/dr + w/r + 2 Om)^2)`, with `Om = 0` in the scored (wall-fixed) frame.

A solution is "laminar" if `max(mu_t/mu) < 1`.

## 2. S-A with f_t2 (TMR "SA"; no density in the nu~ equation)
`0 = cb1 (1-ft2) St nt - (cw1 fw - cb1 ft2/k^2) (nt/d)^2 + (1/sig) [ (1/r^m) d/dr (r^m (nu+nt) dnt/dr) + cb2 (dnt/dr)^2 ]
     - V dnt/dr`
`mu_t = rho nt fv1`, `chi = nt/nu`, `fv1 = chi^3/(chi^3+cv1^3)`, `fv2 = 1 - chi/(1+chi fv1)`,
`ft2 = ct3 exp(-ct4 chi^2)`, `Sbar = nt fv2/(k^2 d^2)`;
`St = W + Sbar` if `Sbar >= -c2 W`, else `W + W (c2^2 W + c3 Sbar)/((c3 - 2 c2) W - Sbar)`; then `St = max(St, 1e-10)`
(units of the solver); `c2 = 0.7`, `c3 = 0.9`. `r = min(nt/(St k^2 d^2), 10)`, `g = r + cw2 (r^6 - r)`,
`fw = g [(1+cw3^6)/(g^6+cw3^6)]^(1/6)`.
`cb1 = 0.1355, cb2 = 0.622, sig = 2/3, k = 0.41, cw2 = 0.3, cw3 = 2, cv1 = 7.1, ct3 = 1.2, ct4 = 0.5`,
`cw1 = cb1/k^2 + (1+cb2)/sig`. Wall: `nt = 0`. Free stream: `nt = 3 nu`.
Rough wall (SU2/TMR "SA-rough"): everywhere `d -> d + 0.03 ks`; `chi = nt/nu + 0.5 ks/d` (shifted d) in `fv1` and
`ft2`; `fv2 = 1 - nt/(nu + nt fv1)`; wall condition `d nt/dn = nt/(0.03 ks)` (n into the fluid).

## 3. k-omega 2006 with stress limiter and production limiter (TMR "Wilcox2006-klim")
`wh = max(om, (7/8) S/sqrt(0.09))`, `mu_t = rho k/wh`.
`k:  (1/r^m) d/dr [r^m (mu + 0.6 rho k/om) dk/dr] + Pk - 0.09 rho om k - rho V dk/dr = 0`
`om: (1/r^m) d/dr [r^m (mu + 0.5 rho k/om) dom/dr] + Pw - 0.0708 rho om^2 + Xd - rho V dom/dr = 0`
`Pk = min(mu_t S^2, 20*0.09 rho om k)`, `Pw = (13/25) rho S^2 om/wh`,
`Xd = (1/8) (rho/om) max(dk/dr dom/dr, 0)`. `f_beta = 1` (all these flows have zero vortex stretching).
Smooth wall: `k = 0`, `om -> 6 nu/(0.0708 d^2)` as `d -> 0`.
Rough wall (Wilcox 2006): `k = 0`, `om_w = u_tau^2 S_R/nu`, `ks+ = u_tau ks/nu`,
`S_R = (200/ks+)^2` if `ks+ <= 5`, else `100/ks+ + [(200/ks+)^2 - 100/ks+] exp(5 - ks+)`;
`u_tau = sqrt(|tau_w|/rho_w)` of that wall, from the solution.

## 4. SST 1994, vorticity production (SU2 `V1994m, VORTICITY`)
`mu_t = rho a1 k / max(a1 om, W F2)`.
`k:  (1/r^m) d/dr [r^m (mu + sk mu_t) dk/dr] + min(mu_t W^2, 20 b* rho om k) - b* rho om k - rho V dk/dr = 0`
`om: (1/r^m) d/dr [r^m (mu + sw mu_t) dom/dr] + al rho W^2 - be rho om^2 + 2 (1-F1) rho sw2 (dk/dr)(dom/dr)/om
     - rho V dom/dr = 0`
`phi = F1 phi1 + (1-F1) phi2` for `sk, sw, be, al`; `al_i = be_i/b* - sw_i kap^2/sqrt(b*)`.
`sk1 = 0.85, sw1 = 0.5, be1 = 0.075, sk2 = 1.0, sw2 = 0.856, be2 = 0.0828, b* = 0.09, a1 = 0.31, kap = 0.41`.
`CD = max(2 rho sw2 (dk/dr)(dom/dr)/om, 1e-20)`,
`arg1 = min( max( sqrt(k)/(b* om d), 500 nu/(d^2 om) ), 4 rho sw2 k/(CD d^2) )`, `F1 = tanh(arg1^4)`,
`arg2 = max( 2 sqrt(k)/(b* om d), 500 nu/(d^2 om) )`, `F2 = tanh(arg2^2)`.
Smooth wall: `k = 0`, `om -> 6 nu/(0.075 d^2)` as `d -> 0` (the exact solution of the near-wall balance; SU2's
`60 nu/(be1 d1^2)` is its device for the same limit).
Rough wall (SU2 `WILCOX1998`): `k = 0`, `om_w = u_tau^2 S_R/nu`, `S_R = (50/ks+)^2` if `ks+ <= 25`, else `100/ks+`.

## 5. Supersonic flows
Ideal gas, `gamma = 1.4`; `theta = T/T_w`; `mu/mu_w = theta^1.5 (1+s)/(theta+s)`, `s = 0.41`; uniform pressure, so
`rho = p_hat/theta`. Uniform force per unit volume `F` in place of `G`. Energy (as SU2: no k-diffusion term, no
2/3 rho k in the stress):
`(1/r^m) d/dr [r^m (mu/Pr + mu_t/Pr_t) dtheta/dr] + (gamma-1) M^2 (mu+mu_t) (du/dr)^2 = 0`, in units
`u_b = 1, rho_b = 1, h = 1` (`h` half height or pipe radius), with `M = M_b = u_b/c_w`, `mu_w = 2/Re_b`.
`Pr_t = 0.9`; `Pr` = 0.72 channel, 0.71 pipe. `rho_b` = volume mean of `rho`; `u_b` = mass-weighted mean
`int(rho u)/int(rho)`. Wall `u = 0, theta = 1`; symmetry at the centre. `C_f = 2 tau_w/(rho_b u_b^2)`.
S-A uses local `nu = mu/rho` and its equation has no density; k and omega equations as written above.

## 6. Flows: domain, forcing, outputs
Wall = no slip plus the model's wall condition; "sym" = zero gradient of u and of the turbulence variables.
| key | domain, conditions | driven by | outputs |
|---|---|---|---|
| channel | y 0..1: wall, sym; h=1 | `Re_tau`: `u_tau = 1, nu = 1/Re_tau, G = 1` | `Ub_plus` = mean u/u_tau |
| pipe | r 0..1: sym, wall; m=1 | `Re_b = 2 u_b R/nu`: mean `u_b = 1` (area mean), G unknown | `Ub_plus`, `lambda = 8 (u_tau/u_b)^2` |
| open_channel | as channel (the free surface is the sym condition) | `Re_b = u_b h/nu`, `u_b = 1`, G unknown | `Ub_plus` |
| couette | y 0..1: wall u=0 at y=0; centre u = 1 (Dirichlet) with zero gradient of turbulence | `Re_c = h u_c/nu`; G=0 | `Cf = 2 tau_w/u_c^2` |
| annulus | r ri..ri+1, m=1 (every equation), both walls; `alpha = ri/(ri+1)` | `R_b = u_b delta/nu` (delta = gap), area mean u = 1 | `Cf_inner`, `Cf_outer` (`2 tau_w/u_b^2`) |
| cp_kkh | y 0..2: wall u=0, wall u=1 | `Re_w = Uw delta/nu` (Uw=1, delta=1), `G = P` given (`P = -(delta/(rho Uw^2)) dP/dx`) | `Retau_fixed`, `Retau_moving` (`u_tau delta/nu`) |
| cp_flowrate | gap h = 1: y 0..1, y=0 wall moving at Uw, y=1 wall at rest | `Re_q = u_q h/nu`, `Re_w = Uw h/nu`; mean u = u_q = 1, G unknown | `Retau_fixed`, `Retau_moving` (`u_tau (h/2)/nu`) |
| cp_cpqs | y -1..1: wall u=-1 (y=-1), wall u=+1 (y=+1) | `Re = Uw h/nu` (h=1), `G = P` given | `Retau_fpg` (wall y=-1, `u_tau h/nu`) |
| cp_cheng | y 0..2: stressed wall u=0 at y=0; wall at y=2 has zero shear (du/dy=0) but is a wall for the turbulence (its velocity `U2` is an outcome) | `Re = sqrt(Re_c^2+Re_M^2)`, `Re_c = U2/(2 nu)`, `Re_M = (mean u - U2/2)/nu`, h=1; G unknown | `Retau_top` = stressed wall `u_tau h/nu` |
| rotating_channel | as channel half domain (scored: rotation does not enter) | `Re_b = u_b h/nu`, mean u = 1; `Ro = 2 Om h/u_b` | `Retau_unstable = Retau_stable` |
| rotating_channel, inertial side | y 0..2, two walls; `W = abs(du/dy - Ro)` in the model, S unchanged | same | `Retau_unstable` (wall y=0), `Retau_stable` (wall y=2) |
| rotating_pipe | r 0..1, m=1, u and w (w = velocity relative to the rotating wall, zero at wall and axis) | `Re_b = 2 u_b R/nu`, `u_b = 1`; `N = Om R/u_b` | `lambda` |
| rotating_pipe, inertial side | same, `Om = N` in `W` | same | `lambda` |
| curved_channel | r (R-1/2)..(R+1/2), m=1 (every turbulence equation), both walls, velocity `w` | `Re_b = u_b H/nu`, `u_b = int w r dr / (r_c H) = 1` (SPEC section 4; the plain mean `int w dr / H` is printed beside as `gap_mean` and never scored), `R = r_c/H`, `G = -dp/dtheta` unknown | `Cf_convex` (inner), `Cf_concave` (`2 abs(tau_w)/u_b^2`, `tau = mu (dw/dr - w/r)`) |
| injection | y 0..2 (delta = 1), walls; `V = v_over_Um * U_m` from y=0 to y=2 | `Re_m = 2 delta U_m/nu`, mean u = U_m = 1 | `Cf_blown` (y=0), `Cf_suction` (y=2) |
| rough_pipe | pipe; `ks/R = 1/r_over_k` | `Re_D`, as pipe | `lambda` |
| rough_channel | channel half height H=1; `ks = ks_over_k * k_over_H` | `Re_tau` | `dUplus` = mean over 0.2 <= y <= 0.3 (uniform in y) of smooth u+ minus rough u+ at the same Re_tau |
| compressible_channel | section 5, y 0..1 | `Re_b = 2 rho_b u_b h/mu_w`, `M` | `Cf` |
| compressible_pipe | section 5, r 0..1 | same with radius | `Cf` |
| sink | section 7 | `K` | `Re_theta`, `H` |

## 7. Sink flow (similarity)
`eta = y/L` (`L` distance to the sink), `u = U_e f(eta)`, `K = nu/(U_e L)` = the given constant, `nu_t = U_e L n_t`,
`k = U_e^2 kap(eta)`, `om = (U_e/L) w(eta)`, S-A `nt = U_e L n(eta)`. The mean wall-normal velocity cancels every
convective term except the decay of k and omega:
`d/deta [(K + n_t) df/deta] + 1 - f^2 = 0`, `f(0) = 0`;
k and omega equations as sections 3 and 4 with `nu = K`, `rho = 1`, `y = eta`, `S = W = |df/deta|` (boundary-layer
production) and an added `-2 f kap` and `-2 f (w - 1e-7)` respectively (the floor of SPEC section 4: omega does not fall below
`1e-7 U_e/L`); S-A as section 2 with `nu = K` and no added term.
Outer edge `eta_e = 3 eta99` (`f(eta99) = 0.99`): `f = 1`; `nt = 3 K`; `kap = kap_inf`, `w = 10`. k-omega and SST:
solve with `kap_inf = 2.25e-7`, then tenfold smaller each time, until Re_theta and H stop changing (SPEC section 4;
at most eight reductions). `Re_theta = int f(1-f) deta / K`, `H = int(1-f) / int f(1-f)`.

Clarification added after the first comparison of the two codes: "m=1" was not written in the annulus and
curved-channel lines of section 6. Sections 1 to 4 already give the operator; a flow solved in `r` uses `m = 1`.

## 8. Choices made where SPEC.md and design section 6 are silent (for the judge)
Each was made before any wall-bounded or transitional row was solved. Correction of 2026-12-22: the off-row sweep case `rough_pipe` 2 is the row `rough_pipe.lambda.rk15.logRe6.006` (`solver_sweep_plan.md`). "Effect" says whether it can move a scored number.

| # | choice made | alternative | effect |
|---|---|---|---|
| 1 | Supersonic energy equation: no k diffusion, and no 2/3 rho k in the stress (as SU2) **Approved by the owner and now in SPEC.md section 4, which governs.** | heat flux with `(mu + sk mu_t) dk/dr` and the 2/3 rho k term (compressible TMR form) | yes, F6 with k-omega and SST; size not measured |
| 2 | Supersonic S-A: the nu~ equation has no density, with local `nu`. This is the published standard form: NASA TMR, Spalart-Allmaras page, gives the original model "in which density does not appear" as "the standard form for compressible", and its Note 4 warns against putting the density inside the derivatives **Approved by the owner and now in SPEC.md section 4, which governs.** | the density-weighted form with density-gradient terms | yes: the judge found the density-weighted diffusion moves S-A C_f by -0.6 to -1.25 % |
| 3 | SST cross-diffusion floor `CD >= 1e-20` (SU2 V1994) | `1e-10` (TMR's text for SST-V) | yes where F1 < 1; not measured |
| 4 | SST smooth wall: the exact near-wall asymptote `om = 6 nu/(be1 d^2)` | SU2's `60 nu/(be1 d1^2)` at the wall node | no in the grid limit; differs from SU2 on a given mesh |
| 5 | SST production of omega `al rho W^2`, unlimited (SU2 V1994) | `al rho P_k/mu_t` with the limited `P_k` (the 2003 form) | yes where the k-production limiter acts |
| 6 | Rough S-A: `f_v2` uses `nt/nu` without the `0.5 ks/d` shift of `chi` (SU2/TMR) | the shifted `chi` in `f_v2` too | yes, F5 S-A; not measured |
| 7 | Start: omega raised to `6 nu/(beta d^2)` below the height where `nu_t = nu` | `om = k/nu_t` literally (tends to zero at the wall) | only the path of the iteration, unless a case has two solutions |
| 8 | Start of the rotating channel's half domain: rms of the two walls' friction velocities | mean, or one wall's value | as 7 |
| 9 | Start of the sink flow: layer thickness `10 theta` from the reference Re_theta | the thickness of a first solution | as 7 |
| 10 | Start where a Couette-Poiseuille wall has no reference value: the other wall's | half of it, or a force-balance estimate | as 7 |
| 11 | A grid on which the iteration fails does not end the doubling: it goes on to 25600 intervals; a failed grid is never one of the two that are compared (`KEEP_DOUBLING_AFTER_FAILURE`). **Approved by the owner and now in SPEC.md section 4, which governs.** | stop at the first or second failure | yes: "unconverged" against a value |
| 12 | Sink flow: omega decays to a floor of `1e-7 U_e/L` in place of zero (numerical; `solver_verification.md`) **Approved by the owner and now in SPEC.md section 4, which governs.** | no floor (fails on the doubled domain), or a logarithmic variable | it can decide the SST status at the 2e-4 limit of the checks (unconverged with a floor of 1e-8 or none, turbulent from 1e-7 to 1e-3 with the same values); see the measured table |
| 13 | Sink flow: the doubled domain is solved starting from the converged solution **Approved by the owner and now in SPEC.md section 4, which governs.** | a fresh solve on the wide domain (fell to the laminar solution in one trial) | can decide "unconverged" |
| 14 | Rough k-omega and SST: `u_tau` of a wall from the resultant wall stress of all momentum components | the axial component only | none in these rows (the swirl is zero in the wall frame) |
| 15 | Transitional rows: rough channel with both walls rough, `bulk` = mean over the half height from the zero-plane | bulk over the physical height, which the data do not give | part of the measure's definition |
| 16 | From the SPEC start the fields are marched in time (linearised implicit Euler with the real time derivative: momentum with the eddy viscosity held, then the turbulence unknowns; a positive source diagonal is left out of the implicit operator; step halved when the turbulence fields change by more than half, and never above 5 flow times), then Newton; where Newton does not converge (many nodes on a limiter switch, where a one-sided derivative is wrong) the same march is taken to the iteration tolerance. It replaces the segregated warm-up, which drove k-omega to the laminar solution On a finer grid the order is: Newton from the coarser solution; then the march and Newton (or march to tolerance) from the coarser solution; then the SPEC start on this grid | Newton straight from the start (fails on some flows); any other path | the path only, unless a case has two solutions; the warm-up it replaces did decide statuses |
| 17 | Rough walls: the unknown is omega itself (smooth walls: omega^(-1/2)). On a rough wall omega is finite and can rise away from the wall; in omega^(-1/2) the iteration ran to a spurious state with omega about 1e24 at one node | omega^(-1/2) everywhere (failed for SST on the rough pipe at low r/k); ln omega | none on the converged solution; decides whether one is found |
| 18 | The squared gradient in the omega^(-1/2) equation is the weighted mean of the two face values squared | the square of the central node gradient, which admits the spurious state | none in the grid limit |
| 19 | Start on a rough wall: omega near the wall is `6 nu/(beta (d + y0)^2)` with y0 set by the wall value, in place of the smooth-wall `6 nu/(beta d^2)` | the smooth form (jump from 1e6 to the wall value) | path only |
| 20 | Convergence of the iteration: each positive unknown (k, omega or omega^(-1/2), nu~) is measured against its local value, not the field's maximum, so that an unknown running to zero at one node is not "converged" For k and nu~ the local value carries a floor of 1e-6 of the field's maximum, and prescribed wall values are left out of the measure | the field's maximum (accepted the spurious state) | decides "unconverged" against a wrong value |

## 9. The second code's starts
The second code (which scores nothing) tries the factors 1, 10 and 0.1 on its starting k and nu~, in that order, and takes
the first that settles (converged, last refinement below 2e-4), never one chosen by agreement with the first code. If the
first settles it stops there. Otherwise it runs the whole list, and the logs mark the start used (`@10`) and print any
other settled state more than 0.1 % away. Coarse meshes can hold several discrete states where a limiter switches: on the
off-row case `curved_channel` 0 with SST, a 20-element mesh gave concave C_f of 0.00590, 0.00599, 0.00609 and 0.00614
from starts differing in the last digits.

Sink and rough-channel solves of the second code use one start. A laminar answer is not "settled", so the second code
goes on to the next start of its list.

## 10. The held-row correction
The iteration measures its step after clipping it. A clip changes a value by at least 0.8 of itself, so a clipped step can
pass the convergence test only at a k or nu~ node below about 1e-13 of the field's maximum. The residual itself is not
tested by the solver; `newton_correction` is the check (SPEC section 4). Its Jacobian is by central differences: at a
limiter's switch one-sided differences overstate the correction (`turbmom_b1d_solver_central.log`: 1.4e-5 and 3.8e-5
against 1.4e-7 and 1.6e-7). Above 1e-5 with one-sided differences: the four states the residual check flagged (all one
off-row case, `rough_trans` 8, SST, 3200 intervals, from two starts, two of them its smooth-wall solve) and, in
`turbmom_b1d_solver_central.log`, the SST channel at Re_tau 514 and 887 on 3200 intervals. All are below 2e-6 with central
differences.

One limit of the held test: if H and Re_theta of a sink record are accepted on different grids and a check solve fails on
a grid after the first of them, the ambient sequence is solved again, and the earlier ambient solves are no longer in the
test. The row's `failed_checks` line shows that this happened.

The off-row sweep does not compare k-omega on the rough pipe at r/k 12 to 18 or SST at r/k 12 and 14 (the second code
is not settled there); `turbmom_b1d_solver_rpfine.log` compares them with the second code refined to 1280 elements.
