# Version 2: what must a description of the turbulent stress carry?

> **Standing check:** every statement about the rotating pipe is tested with the azimuthal shear A = r d(V/r)/dr in it before it is written.

**Status:** foundation page, 2026-12-22. Judge on 7bed445: **UNSOUND as written, the screen may run after changes**
(`judge/v2_foundation_derivation.md`, coordinator's branch). This is the corrected text; section 9 lists each change. Not a DNN entry yet. Nothing was solved and
no candidate was compared with data for this page. Algebra: `validation/turbmom_v2_foundation_identities.py` / `.log`
(labels E0 to E9 below).

## 0. Answer

1. **No short list of one-point quantities is enough, exactly.** The exact effect of rotation and of mean gradients
   depends on the direction of each eddy's wave vector. The state that is closed under those terms is a function of direction (N1).
2. **In a 1-D solution one point in space is probably not enough either.** Couette flow and the walls with large rolls suggest two points across the layer (N2, an argument and not a proof).
3. **An earlier kill has to be narrowed.** Screen S-RDT ("linear rapid distortion is not the cause in the rotating pipe") used axial
   shear and rotation but **left out the azimuthal mean shear**, which in the simulations is as large as the local
   rotation up to N = 1. With it, the eddies that are never sheared away become stable oscillators (section 3). The test stands as a failure of
   axial shear plus rotation without that shear, isotropic start, one rotation-blind lifetime; the full linear operator is untested.
   **Screened since: S-V2-1 failed on all three lines** ([result](../b1d/screen_v2_1.md)). With that shear solved for, local linear theory with a fixed lifetime gives too little stress and the wrong swirl.
4. **Two candidates, one foundation.** D: the stress as a function of eddy direction, at a point. Y: the same exact linear dynamics
   kept across the layer. D is the local limit of Y. Both are known frameworks; neither is called new.
5. **Neither is shown to work.** D has already failed blind tests in this repository when rotation is present (section 5). I do not
   expect D to pass every row, because it has no rolls.

## 1. What the exact equations need, term by term

Homogeneous turbulence, mean gradient G_ij = dU_i/dx_j, frame rotation Omega. For a wave vector k with direction n:

    dk/dt = -G^T k        du/dt = -(G u + 2 Omega x u) + n n.(2 G u + 2 Omega x u)      (viscosity left out)

The rate depends on n and not on the size of k. So the spectral tensor summed over |k|, C_ij(n), obeys an exact closed linear
equation for production, rotation and rapid pressure. This is the particle representation of Kassinos & Reynolds. The stress is
R_ij = integral of C_ij over directions. Everything else (nonlinear transfer, slow pressure, dissipation, transport) is closure.

| Candidate state | What the exact equations force | Can answer | Can't answer, and why |
|---|---|---|---|
| Length only (version 1) | nothing; it is an assumption | plain channel, pipe, annulus, open channel | rotation: Omega is absent. Rotating pipe: the stress can't turn from the strain |
| Scalar eddy viscosity plus rotation factor | same | mild effects in one plane | zero stress away from the velocity maximum (N4); swirl; one local factor does not serve curved channel and pipe (R21) |
| Stresses R_ij, scale, wall blending (Reynolds-stress models) | production and Coriolis exact; rapid pressure is **not** a function of R (N1) | trends of every F3 flow; both shears in the pipe | the size of the response: S-RSM (-31% on the stable wall, -59% in the pipe at N = 1); rolls |
| R plus dimensionality D and circulicity F (R + D + F = q^2 I) | exact definitions; their own rapid terms need higher moments (N1) | eddies long in one direction | not closed; one factor from D missed tz (S-PIPE-TZ, follow-up) |
| R, D, F plus stropholysis | needed under rotation: it carries the sense of the turning | more of the same | still not closed (N1) |
| Eddy axis, one per point (ASBM, eddy-axis models) | one direction stands for the distribution | one-population flows | the pipe needs two populations with opposite fate (section 3) |
| **C_ij(n) over directions** | closed and exact for all linear terms | rotation, curvature, swirl, strain, free layers, from one operator | rolls and wall-to-wall transport (N2) |
| Time or length scale | needed: no linear term sets it | all | its equation has no exact form; every candidate at one point pays 2 to 3 constants |
| Strain memory (Hamlington-type) | the exact solution is a history integral, but over n, not over R | moderate unsteadiness, skewing | same loss of direction as R |
| Non-local wall information, one field (elliptic blending) | wall blocking is exact in the pressure problem; the blending equation is a model | plain walls | rolls: it has no structure across the gap |
| **Two-point covariance across the layer**, C(y, y'; kx, kz) | closed and exact for all linear terms with walls, curvature, swirl | everything above, plus blocking and the shape of rolls | the nonlinear part; cost in 2-D and 3-D (R11) |
| Resolvent modes | same operator, frequency resolved | same | forcing is an input unless closed; then it is the line above |

## 2. No-go arguments

**N1. No finite one-point state is exactly closed under rotation.** Take homogeneous turbulence in pure rotation, linear limit.
- Each mode turns about its own wave vector at rate 2 Omega n_z (E1). A stress component is then
  g(t) = constant + integral of w(m) cos(4 Omega m t) dm over m = n_z, where w is set by the initial polarisation and can be chosen freely.
- *Linear state.* A state of d variables with constant coefficients gives a signal whose Hankel matrix has rank at most d.
  The even derivatives of g are moments of w. For positive w on an interval those Hankel determinants are positive at every size, so
  the rank is infinite (written argument; sizes 1 to 8 checked, E7).
- *Nonlinear state.* If the state is any continuous function of the spectrum with d components, take a (d+1)-dimensional
  family of w. No continuous map to d numbers is one-to-one on it, so two spectra share a state; the cosine integral separates them,
  so their stresses later differ. No autonomous law on the state gives both.
- *Scope.* It concerns exactness, for continuous autonomous finite states over all initial spectra. It says nothing about the restricted states real flows visit, nor that a finite state must miss by more than our limits. So "direction must be in the state" is a bet (section 7), not a consequence. It agrees with the published
  statement that the rapid term is not a function of R (Kassinos & Reynolds; Mishra & Girimaji), and is not claimed as new.
- *Consequence for counting.* The project counts **constants**, not unknowns. A function of direction adds unknowns and no constants.

**N2. In a 1-D solution, a closure at one point has no rolls (argument, not proof).**
- For streamwise-uniform motions in a plane parallel flow the energy equation of (v, w) contains no mean-flow term unless there is rotation
  or curvature. So Couette rolls are fed by the nonlinear term alone, and concave-wall rolls by a linear instability that spans the layer.
- *Evidence, screen-grade:* at matched S k/eps and P/eps, Couette carries about 1.85 times the channel's normal-stress anisotropy
  (backlog fact 54). No map from those two numbers alone to anisotropy gives both; a map from a richer local state is not excluded. One-point closures solved in the cross-plane may produce rolls; that is outside 1-D. S-PHI misses in the same two places.
- Judged: a two-field k-omega class can't give both drags (D80, within its scan). N2 is an argument, not a proof, for closures with transport.

**N3. Exact linear terms with a nonlinear part that ignores rotation are not enough in at least one flow.** The sandbox model of this kind
(LOOP12, no constant changed) was blind-tested on a contraction with rotation: its rotation effect was about **three times too
large** (lineC, HOM12b and d). It also fails on the strongest stabilising curvature (LOOP11 case E, shear stress -51%).

**N4. A finite scalar eddy viscosity can't separate zero stress from zero gradient** (coordinator's note; Meyer 1979, KfK 2764, as reported in finding 8 of
the judge's D90 report on the coordinator's branch; not read by me, friction values not opened). In channels with one rough and one smooth wall the two are at different places.
- *What is excluded:* -uv = nu_t(y) U'(y) with finite nu_t, whatever nu_t depends on. A non-local eddy viscosity, uv(y) = -integral nu(y,y') U'(y') dy', is **not** excluded.
- Version 1 has this form, so it can't make the offset. That this exceeds a row limit is not shown.
- *Direction alone does not help:* without rotation, a closure local in the stresses, the gradient and the scale, with isotropic return, gives uv = 0 where U' = 0. D has the offset only
  through its transport term A5. In a rotating channel -2 Omega (uu - vv) also shifts it. Y can have it from its operator.
- *Sign, conditional.* With scalar gradient transport K(y), loss c/T and linear total stress, y(velocity maximum) - y(zero stress) = (T/c) dK/dy. That is the rough side **if** K rises
  toward the rough wall there. K is an output of the closure, so this is assumed. Tensor transport adds terms. Nothing is claimed for the annulus.

**Strongest of the four:** N1 as mathematics; N3 as a practical threat, because it hits the candidate I would otherwise prefer.

## 3. The rotating pipe, from the exact operator

Local frame turning at Omega = V/r. The mean gradients left are **S = dU_z/dr** and **A = r d(V/r)/dr**. E0 checks that this
is the exact cylindrical mean flow.

**A is not small up to N = 1.** For V proportional to r^p, A = (p - 1) Omega. The simulated exponents already printed in `b1d/screen_rsm.md`
(2.02, 2.02, 1.87, 1.61, 1.38 at N = 0.25 to 4) give A/Omega = 1.0, 1.0, 0.9, 0.6, 0.4. `rdt.py` of S-RDT has S and Omega and no A.
A solid-body core would have A = 0; the simulations do not have one.

**Exact, for every mode, turning of k included (E8):** with w = k^2 u_r, e = k_theta u_z - k_z u_theta and k_r = k_r(0) - (A k_theta + S k_z) t,

    dw/dt = -2 Omega k_z e          de/dt = [(A + 2 Omega) k_z - S k_theta] w/k^2

**For modes with no radial wave number at the instant looked at,** k direction (0, s, c), c the tilt against the axis:

| Statement | Check |
|---|---|
| Modes with c = 0 do not feel Omega at all | E2 |
| u_theta = -(c/s) u_z in each such mode: <u_theta u_r> and <u_theta u_z> measure tilt | E3 |
| growth^2 = 2 Omega c [S s - (A + 2 Omega) c] with the turning of k **left out**; with it, u_r''/u_r is lower by 2 (A s + S c)^2 | E5b, E9 |
| the radial wave number grows at rate -(A s + S c), which ends the mode's usefulness | E5b |
| the one tilt that is never sheared away is c/s = -A/S: eddies along the **total** mean shear | E4 |
| those eddies oscillate, with frequency^2 = 2 Omega A [1 + 2 Omega A/(S^2 + A^2)], which is positive for A Omega > 0 | E4 |

**Reading.**
- With A = 0 (S-RDT), the never-turning mode has no tilt and is neutral. Modes of small tilt last long, and those of one sign are amplified (Pedley's instability). I read S-RDT's excess stress as coming from them; this was not isolated.
- With A > 0 the modes that last are stable, and the modes that are amplified are sheared away faster. The azimuthal shear is what
  separates them. Its rate is of order Omega, the order of the extra loss found in the follow-up (about 2 Omega k/eps up to N = 2).
- <u_r u_theta> = nu (V' - V/r) exactly, so it is nearly zero at high Reynolds number. For modes with k_r = 0 (E3) this would make the tilt averaged with weight u_r u_z nearly zero; for the full sum it does not follow. If
  u_z^2 is distributed over tilt in the same way (an assumption), <u_theta u_z> is nearly zero too. A stress model solves the same momentum
  balance but has no tilt, so nothing ties its u_theta u_z to it.
- "The pressure cancels the Coriolis source of u_theta u_z" and "u_theta u_z is small" are the same fact in a steady balance if the slow pressure term is proportional to u_theta u_z, as in the models used here.

**After the screen (2026-12-22).** Two of these readings failed S-V2-1 and are withdrawn: that zero <u_r u_theta> sets A in local linear theory (it asks for p of 2.5 to 3.4, or has no root, against 2.0 to 1.4), and
that this makes <u_theta u_z> small (at N = 1, at the solved shear, the ratio is 2.4, simulated 0.12 to 0.35; at the simulated shear it is untested). The equations above are not affected.

**What this does not show.** It was written knowing the pipe data. These are statements about single modes with k_r = 0, not about the
stress. Whether the sum over modes gives the right size is the screen in section 6.

**Other flows with the same operator.** Curvature has S = 0 and A = r d(V/r)/dr; spanwise rotation is the same case with the frame's rotation. For
rolls, k along the axis, growth^2 = -2 Omega (A + 2 Omega) exactly, since they never turn (E6). The convex wall and the pipe are therefore **different** cases of one operator. This is why one scalar rate (the
Rayleigh frequency) could fit the pipe and fail the convex wall.

## 4. Published frameworks

| Framework | Relation | Known limits |
|---|---|---|
| Particle representation and its interacting form (Kassinos & Reynolds 1996 on); ray-column form (Kassinos 2026) | **Candidate D is this framework** with our choice of nonlinear part | homogeneous flows. The 2026 paper shows rotating shear, gives no error measure, and has no walled flow in the text read |
| Structure-based one-point model, rotating pipe (Poroseva et al. 2002) | the moment version of D | abstract only: slightly better profiles than a stress model; k too high. Friction: not read |
| Algebraic structure-based model (rotating channel, 2005) | one equilibrium eddy axis | abstract only: good results claimed; no friction by wall seen |
| Angle-dependent spectral closure (Zhu, Cambon, Godeferd & Salhi 2019) | D with |k| kept and a two-point closure | abstract only: needed an added return-to-isotropy model to get growth in plain shear |
| Reynolds-stress models, elliptic blending, explicit algebraic models | finite states of N1 | screened here: S-RSM, S-PHI, S-TERM |
| Hamlington & Dahm non-local strain | finite state with memory | not tested on F3 here |
| Quasi-linear and stochastic linear models (Hwang & Eckhardt 2020; Holford et al. 2023, 2024; Zare et al. 2017) | **Candidate Y is this framework** with energy, not the known mean, closing it. It is backlog I24 | the published ones take the mean as given. u_rms/v_rms peak ratio 13.9 against 2.67 in the minimal form |
| LRA-T (this repository, benched) | Y with a derived nonlinear part and no constants | valid states gave kappa 1.43 to 1.93; last derivation ruled unsound |

Expected novelty: N1 for both; at most N2 for the energy-closed mean across flows. `turbmom-prior-art` has not been run.

## 5. The two candidates

**Exact in both:** production, rotation, curvature, swirl, the mean momentum balance. **Rapid pressure** is exact in Y; in D it is exact only in homogeneous
turbulence, and using it point by point in a walled flow is assumption A0. **Assumed:**
- A0 (D only). Rapid pressure at a point is that of homogeneous turbulence with the local mean gradient.
- A1. The nonlinear term acts as a loss of each eddy at a rate set by the turbulence, and a return of part of the energy.
- A2. The returned energy is isotropic in direction.
- A2b. The loss depends on direction as 3 n.R.n/q^2 (D). A choice, taken from LOOP12.
- A3. The rate does not contain the mean rotation. *N3 is evidence against A2 or A3 and does not say which.*

### Candidate D: directional closure at a point
State C_ij(n; x), one scale equation (eps), one blending field for walls. Loss rate c_s (eps/k) times 3 n.R.n/q^2, as in LOOP12.

| Further assumption | Constants |
|---|---|
| A4 eps equation of standard form | 3 (C_e1, C_e2, sigma_e) |
| A5 gradient transport of C (required by N4) | 1 |
| A6 wall blocking by elliptic blending, applied to each direction | 2 (length, viscous limit) |
| A1 | 1 (c_s) |

**At least 7 constants** (the elliptic-blending model in this repository uses more for the wall than the 2 counted here). Fitted on: c_s and C_e1 on homogeneous shear without rotation; C_e2 on decay; the rest on the smooth channel and pipe.
No F3 row. 2-D and 3-D: a field equation with two extra angular coordinates, no wall distance, R11 possible.

**Already seen against it (blind, screen-grade):** 4 of 17 scored rows of six homogeneous flows pass (lineC). For it: S-bend passes (3 to 14%), and curved
shear passes 5 of 6 cases, not blind, though the frozen verdict was FAIL on a grid check.

### Candidate Y: the same dynamics across the layer
State C(y, y'; kx, kz) at each wavenumber pair, with viscosity, no-slip, curvature and swirl exact. No eps equation, no blending, no wall distance.
Loss rate c_d times the local eddy turnover rate of that wavenumber; the energy taken out is returned up to a fraction c_f that goes to
small scales. **At least 3 numbers** (two fitted, one chosen; see [v2_nonlinear_part.md](v2_nonlinear_part.md)), fitted on homogeneous shear and decay, then the channel.
- *Assumed besides A1 to A3:* a local rate defined from a two-point state; no phase information.
- *Open:* infinite-Reynolds-number free shear needs similarity variables; roughness and variable density need their own operator;
  cost at high Reynolds number; R11 (in 2-D and 3-D it becomes a stochastic linear simulation).

### Behaviour by argument (not computed)

| Flow | D | Y |
|---|---|---|
| Plain channel, pipe, annulus, open channel | as a stress model: possible after calibration; free surface needs blocking | possible; log-layer kappa is an output and the main risk |
| Plane Couette, Couette-Poiseuille | same local answer as the channel plus transport: **expected to miss** (N2) | rolls exist if the returned energy feeds v, w at kx = 0; size unknown |
| Rotating channel, unstable wall | right sign; no layer-wide rolls | rolls included, saturated by A1 |
| Rotating channel, stable wall | not decided: LOOP11 case E says too much suppression | same, plus supply from the other wall |
| Rotating pipe | without A2b and A5: failed S-V2-1; as written: untested | untested; real radial structure |
| Curved channel, convex | mild: supported by curved-shear data; strong: too much suppression | same |
| Curved channel, concave | amplified; rolls missing | rolls included |
| Injection and suction | paper only: convection of C exact | same |
| Supersonic walls | mean density in exact terms; extra assumption that pressure stays incompressible | same |
| Rough walls | no form; left to `claude/b1d-rough-wall` | no form |
| Sink flow | streamwise strain exact in the operator | same, similarity form needed |
| Free shear | defined; round against plane jet: strain differs exactly, size unknown | needs similarity form |

## 6. Screens

**S-V2-1 (run 2026-12-22: all three lines fail; [result](../b1d/screen_v2_1.md)).** The linear theory of S-RDT with the missing shear A, solved from <u_r u_theta> = 0. The plan, the lines and what each failure means are in
[screen_v2_1_plan.md](../b1d/screen_v2_1_plan.md), rewritten after the ruling and before any run with A.

**S-V2-2 (for Y; only after its rate is written down and judged).** Log layer alone, constants set on homogeneous shear and decay, no channel data.
- *Line:* a steady state exists and kappa lies in 0.36 to 0.44. Outside: killed in that form.

**S-V2-3 (planned, not run).** The same linear dynamics in the real pipe geometry: [plan](../b1d/screen_v2_3_plan.md). It asks whether local homogeneity (A0) is what broke.

S-V2-2, *expected:* fails (about four in five), since the relatives in the record gave 0.6 to 1.9.

## 7. What I would bet on

| Statement | Before S-V2-1 | After |
|---|---|---|
| Direction must be in the state for one rule to cover the pipe and the curved and rotating channels | 80% | 70% |
| The missing azimuthal shear is a main part of the pipe's explanation | 60% | 15% |
| D, as written, passes every 1-D row | under 3% | under 1% |
| Y, or D with rolls supplied by Y's operator, passes every row | about 5% | about 3% |
| D does better on F3 than the published stress model | about 40% | about 20% |

The bet is the shared exact operator. The weak point of both is the nonlinear part under rotation (A2, A3), and it should be derived
before any solver is written.

## 8. Seen, and limits

- **Row values seen** in pages I had to read: SPEC section 9 (errors of the three reference models and of `principle-c1` on the free-shear rows, and several
  wall-row errors of the reference models), SPEC section 12 (centres), and rotating-channel remarks in the inventor pages. Used for nothing here.
- **Injection and suction:** two inventor pages mention that data; no value was seen. The closed directory was not opened. No score, `run1` file or vault file was opened.
- **Data seen before the screen's lines were written:** all pipe tables quoted above, S-RDT's output, the simulated swirl exponents and Ashton's u_theta u_z.
  S-V2-1 is therefore a consistency test with fixed lines, not a blind prediction.
- **Not read in full:** Poroseva 2002, the 2005 and 2010s algebraic structure papers, Zhu 2019 (abstracts). Kassinos 2026 was read through a helper's report.
- **Not checked:** N1's nonlinear part by anyone else; the effect of radial structure in the pipe; whether D's angular equation is stable and affordable in a solver.
- **Not settled:** rotation in Y's local rate.

## 9. Changes after the ruling

| Finding | Change |
|---|---|
| 1, 2 | N4 limited to a finite scalar eddy viscosity; its sign made conditional; annulus claim withdrawn |
| 3 | A0 added; "exact" for rapid pressure limited to Y and to homogeneous turbulence |
| 4 | N2 and answer 2 stated as an argument about 1-D solutions |
| 5 | curvature has S = 0 and A not zero; E6 now derived by the script |
| 6 | exact mode equation with turning (E8, E9); three readings weakened |
| 7, 12 | wording of the narrowed kill; "up to N = 1" |
| 8, 9 | screen plan and script rewritten |
| 10 | constants given as lower bounds; A2b listed |
| 11 | N1's scope |

N3 stands at full strength. I had called it weaker because of the entry states; the judge's rerun shows that this makes no difference (v2_nonlinear_part.md, section 3).
