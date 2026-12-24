# Route A in full: stress transport with constants from the calibration list

> **Standing check:** every statement about the rotating pipe is tested with the azimuthal shear A = r d(V/r)/dr in it before it is written.

**Status:** paper statement, 2026-12-22, written *as if* A were chosen. No fit, no solver, no score. Algebra: `validation/turbmom_v2_route_a.py` / `.log`. R = 2 Omega/S; R > 0 is the stabilised side, R = -1 is zero absolute vorticity.

**Judge: SOUND WITH LIMITS.** Not building A was earned as a priority; "it can't do better" was not, because the exact line **together with** the pair g1\*, g3\* had been passed over. That option was then screened and **failed**: [../b1d/screen_route_a.md](../b1d/screen_route_a.md). **Route A is closed for the forms tried:** rapid term linear in the stress, with or without the pair, one P/eps for all rotations.

## Answer
1. **I find no reason why A would beat the published elliptic-blending model** on the stable wall (-31%) or in Couette flow (-5%). In the pipe (-59% at N = 1) there is a reason for the *direction* only, and for constants that also give plain shear it costs the unstable side of the rotating channel.
2. **Nothing in A is ours except bookkeeping:** which flow sets which constant. The equations are Launder-Reece-Rodi or SSG, with Manceau's wall blending.
3. **The calibration list as it stands cannot fix the rotation response.** In the SSG form one direction in the constants is weak (mainly g1\*, g3\*, g5). In the form with exact symmetry they are determined, but that form loses its turbulence too early on the unstable side.
4. **Recommendation: do not build A as version 2.** Keep the published model as yardstick. If A is built all the same, use exact linear theory of rotating shear as a constraint, not rotating data.

## 1. Equations

    D<u_i u_j>/Dt = P_ij + F_ij  [exact]  + (1 - a^3) phi_w + a^3 (phi_slow + phi_rapid) - eps_ij + diffusion  [closed]
    D eps/Dt = (Ce1' P - Ce2 eps)/T + diffusion;     a - L^2 lap(a) = 1
    phi_slow = -(g1 eps + g1s P) b;    phi_rapid = k [(g3 - g3s |b|) S + g4 (bS + Sb - 2/3 tr) + g5 (b W^T + W b^T)]

S, W: strain and absolute rotation. Full 1-D forms, wall terms and T, L: `../b1d/rsm_equations.md`, sections 2 and 3.

| Family (rows) | Exact | Closed beyond the above | Form? |
|---|---|---|---|
| channel, pipe, annulus (29) | mean momentum, production | nothing more | yes |
| open channel (6) | the same | **how the free surface blocks v.** A symmetry plane doesn't. New assumption | with one assumption |
| Couette, Couette-Poiseuille (24) | the same | nothing more. No rolls | yes |
| rotating channel (12), rotating pipe (5), curved channel (10) | Coriolis, curvature and swirl in every stress equation; both mean components; in the pipe both S and A | nothing more | yes |
| injection and suction (2) | convection of every stress | nothing more | yes |
| **rough walls (13)** | - | wall values of the stresses, of eps and of a | **no form. They would read "cannot run"** |
| supersonic (7) | mean density in all exact terms | pressure terms as in constant density; no pressure-dilatation; a turbulent heat flux with one constant | with assumptions |
| free shear (5) | convection in similarity form | a = 1, no wall; ambient values as SPEC section 4 | yes, equations not written |
| sink flow (6) | decay along the stream: -2 f for the stresses, -4 f for eps; normal strain in production | nothing more. The two-equation models leave the normal strain out | yes, equations not written |

**106 of 119 rows have a form,** 13 of them only with an added assumption. The solver has none of: density, sink, free shear, free surface.
SPEC section 4 on the Coriolis force has been amended (2026-12-22): a stress model carries it in every stress equation.

## 2. Constants
Two versions of the rapid term:
- **A-free:** the SSG form, g1, g1s, g3s, g4, g5 free. Its published pair g4 = 1.25, g5 = 0.40 **breaks the exact symmetries** of the pressure tensor (they ask for g4 = 2.91 at that g5).
- **A-exact:** linear in the stress with those symmetries kept. Then g3 = 0.8 and g4 = 3.429 - 1.286 g5, so one number is left. **This is LRR's form, 1975.**

| Step | Constant | Label | Set by | Objective |
|---|---|---|---|---|
| 0 | g3 = 0.8; wall factors 5 and 1/2; wall value of eps | exact | rapid limit; near-wall expansion | - |
| 0 | g4 as a function of g5 (A-exact only) | exact, given linearity | symmetry | - |
| 1 | Ce2 | elementary flow | decay of isotropic turbulence, k ~ t^-n: Ce2 = (n + 1)/n. **No decay data are held;** a published exponent | none, direct |
| 2 | g1, g5 (A-exact), or g1, g1s, g3s, g4, g5 (A-free) | fitted | homogeneous shear without rotation, and the channel's log layer | squares of (model - data)/band over b_11, b_22, b_12 in both |
| 2 | Ce1 | elementary flow | P/eps in homogeneous shear: P/eps = (Ce2 - 1)/(Ce1 - 1) | none, direct |
| 3 | sig_e | elementary flow | log-law slope of the channel | none, direct |
| 4 | CL, A1, Cmu, sig_k, CT, Ceta | fitted | friction and stress profiles, smooth channel and pipe | squares over channel and pipe rows, each over its band |
| 5 | none | check | boundary layer and round wake, not fitted | reported |

- **Order:** a later step never changes an earlier constant. If a step can't meet its data within 2 bands, stop. Data, weights and script are committed before the fit.
- **Return to isotropy is not on the list.** The list has *isotropic* decay only, so g1 can't be set where SSG set it.
- **Step 4 is weak:** six constants on one kind of flow. I expect at least two of them to be undetermined.

### Two lists
**How well step 2 is posed** (at measured states, rounded; ratio of smallest to largest singular value, 1 is ideal):

| | ratio | Reading |
|---|---|---|
| A-free on shear alone | 0 | 3 equations, 5 constants |
| A-free on shear and log layer | **0.017** | solvable on paper; data errors can grow up to about 60 times |
| A-exact on shear and log layer | 0.83 | well posed |

| | (a) list as it stands | (b) with rotating elementary flows |
|---|---|---|
| A-free | rotation response is mostly fitting noise. **A "prediction" of rotation from it would mean little** | HOM14 and Brethouwer 2005 would fix g3s, g4, g5. Most lie at higher S k/eps than our flows |
| A-exact | rotation response is a true prediction, and a poor one (section 4) | nothing is left to fit |
| Blindness | full | no row touched; but these flows stop being a check, and rotating rows are no longer predicted from flows without rotation |

**Between them:** neither list as such. **(c) Exact linear theory** as a constraint: rotating shear is unstable for -1 < R < 0 and only there. It uses no data and costs no blindness. It is what SSG did, so the result would be close to SSG. If a choice between (a) and (b) is forced: (b) for A-free, (a) for A-exact.

## 3. What is ours
| Piece | Whose |
|---|---|
| slow term, rapid term | Rotta, LRR 1975, SSG 1991 |
| wall blending, length and time scales, Ce1' | Durbin, Manceau |
| dissipation equation | standard |
| constraint by linear theory of rotating shear | SSG |
| fixed order, held-back rotation data, one set for all rows, 106 rows | ours: a protocol, not physics |

**No physics is ours.**

## 4. Would it do better? The reasons, one by one
**Rotations at which homogeneous shear keeps a turbulent equilibrium** (algebra; no data compared; Ce1 1.44, Ce2 1.83):

| Form | from | to | |
|---|---|---|---|
| exact linear instability | -1 | 0 | nonlinear turbulence may live beyond it |
| published elliptic blending (SSG) | -1.02 | +0.12 | reaches zero absolute vorticity |
| LRR, C1 1.5, C2 0.40 | **-0.68** | +0.16 | |
| LRR, C1 1.8, C2 0.52 | **-0.72** | +0.12 | |
| A-exact with g1 = 3.4, g5 from 0 to 1.6, no pair | **-0.86 to -0.68** | -0.14 to +0.34 | the window shifts; it doesn't reach -1 in this range of g5 |
| SSG's g4, g5 without the pair (judge) | -0.78 | -0.09 | so the reach to -1 comes from the pair, not from the broken symmetry alone |
| exact line **with** the published pair, g5 1.31 | -1.00 | +0.50 | wide, but plain shear is wrong: b_12 -0.22, b_11 0.09 |
| exact line, pair **refitted** to plain shear | **-0.68** | +0.10 | the screen: no admissible set that gives plain shear keeps R = -1 or +0.35 |

- **In A-exact without the pair, one number moves both ends the same way.** What helps the stable side hurts the unstable side. Rotating channel cores sit near R = -1, so A-exact should lose turbulence there at high rotation.
- *Limits:* equilibrium at one P/eps, g1 tried at three values only. A channel adds transport.

| Known miss of the published model | A reason why A would be better? |
|---|---|
| Stable rotating wall, -31% | **None.** It sits at the edge +0.12 to +0.15. LRR's values give +0.12 to +0.16: the same |
| Pipe, N = 1, -59% | **Direction only.** With both Omega and A in the source of u_theta u_z, the rapid pressure cancels 0.44 to 0.46 of it for LRR's values against 0.20 for the published model. Along the exact line the fraction runs from 0.27 (g5 = 0) to 0.51 (g5 = 1.6); 1 would take g5 near 4.6. About 0.95 to 1.05 is needed, so more than half of the gap stays. No size for the friction follows |
| Couette, -5% | **None.** No rolls, same class |
| Curved channel, convex +8% to -24% | **None.** The same window seen in a mirror |

## 5. Sockets
| Later addition | Where | Without a refit? |
|---|---|---|
| **B,** rapid pressure from structure | replaces phi_rapid; carries D and Q* beside the stress | **No.** g1 and g5 were set together with the old term in homogeneous shear. A new rapid term changes those states, so steps 2 to 4 are redone. A correction made to vanish in plain shear would avoid that, but it would be a switch |
| **C',** roll field | an added stress in the mean equations, and production in <u_i u_j> | **Yes, if rolls are exactly zero in channel and pipe.** For rotation and curvature that holds by construction. For Couette rolls it is open: an earlier check suggests that the channel grows them too |

## 6. Predictions and what kills it
On held flows that are not scored. **None is blind to me:** I have seen all of them. They are blind to the constants.

| # | Flow | Prediction | Killed if | My odds |
|---|---|---|---|---|
| 1 | rotating homogeneous shear, R = -1 (Brethouwer: energy grows to 4.4 times by St 14) | A-exact: grows too little | k at St 14 below half the measured growth | killed: 65% |
| 2 | the same, R = 1/2 and -3/2 (energy falls to 0.60 and 0.36 by St 8) | falls faster | k below half of measured at St 8 | killed: 40% |
| 3 | curved homogeneous shear (HOM27 E, F) | shear stress falls too far on the stable side | below half of measured in case E | killed: 45% |
| 4 | contraction with rotation (HOM12 b, d) | **withdrawn:** the effect is exactly zero in any such model, because the turbulence is symmetric about the axis of rotation. Measured: about +0.04 | - | - |
| 5 | boundary layer friction, Re_theta 2000 to 4000 | within 6% | outside 10% | killed: 15% |

**Order:** 1 to 4 need only ordinary differential equations in time, no wall and no wall constants. **They come before step 4 and cost minutes.** If 1 fails, A-exact stops there. A-free can't be tested by them under list (b), which uses them up.

**Odds for A as version 2:** more rows than the published elliptic-blending model outside the calibration list: 15%. More than SSG/LRR-omega there: 35% (unchanged from `v2_next.md`; the gain would come from the wall layer, which is Manceau's). Full pass: under 1%.

## 7. Seen, and not checked
- **Not examined by anybody here:** a P/eps target that varies with rotation; terms quadratic in b.
- **Seen by accident today:** a listing of row *parameters* in `rows.json` printed values that amount to targets: the wall-stress ratios of the injection and suction row (a flow closed to me), Re_tau of the rotating-channel and rotating-pipe rows, and wall values of the Couette-Poiseuille rows. Used for nothing here. No score was seen.
- Constants of the elliptic model that I could not trace: Cmu, sig_k, sig_e, CT, Ceta (`rsm_equations.md`).
- Forms for sink flow, free shear, density and the free surface are named, not derived.
- The measured states in section 2 are rounded from the requirement list and the held channel.
