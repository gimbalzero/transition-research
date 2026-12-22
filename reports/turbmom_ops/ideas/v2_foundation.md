# Version 2: what must a description of the turbulent stress carry?

**Status:** foundation page, 2026-12-22, for the coordinator, then the judge. Not a DNN entry yet. Nothing was solved and
no candidate was compared with data for this page. Algebra: `validation/turbmom_v2_foundation_identities.py` / `.log`
(labels E0 to E7 below).

## 0. Answer

1. **No short list of one-point quantities is enough, exactly.** The exact effect of rotation and of mean gradients
   depends on the direction of each eddy's wave vector. The state that is closed under those terms is a function of direction (N1).
2. **One point in space is not enough either.** Couette flow and the walls with large rolls need two points across the layer (N2).
3. **An earlier kill has to be narrowed.** Screen S-RDT ("linear rapid distortion is not the cause in the rotating pipe") used axial
   shear and rotation but **left out the azimuthal mean shear**, which in the simulations is as large as the local
   rotation. The exact equations say that this term reverses the sign of the effect on the longest-lived eddies (section 3).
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
| Eddy viscosity plus rotation factor | same | mild effects in one plane | zero stress away from the velocity maximum (N4); swirl; one local factor does not serve curved channel and pipe (R21) |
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
- *Scope.* It concerns exactness. It does not say a finite state must miss by more than our limits. It agrees with the published
  statement that the rapid term is not a function of R (Kassinos & Reynolds; Mishra & Girimaji), and is not claimed as new.
- *Consequence for counting.* The project counts **constants**, not unknowns. A function of direction adds unknowns and no constants.

**N2. No closure at one point, with only local transport, produces rolls.**
- For streamwise-uniform motions in a plane parallel flow the energy equation of (v, w) contains no mean-flow term unless there is rotation
  or curvature. So Couette rolls are fed by the nonlinear term alone, and concave-wall rolls by a linear instability that spans the layer.
- *Evidence, screen-grade:* at matched S k/eps and P/eps, Couette carries about 1.85 times the channel's normal-stress anisotropy
  (backlog fact 54). No map from local state to anisotropy gives both. S-PHI misses in the same two places.
- Judged: a two-field k-omega class can't give both drags (D80, within its scan). N2 is an argument, not a proof, for closures with transport.

**N3. Exact linear terms with a nonlinear part that ignores rotation are not enough in at least one flow.** The sandbox model of this kind
(LOOP12, no constant changed) was blind-tested on a contraction with rotation: its rotation effect was about **three times too
large** (lineC, HOM12b and d). It also fails on the strongest stabilising curvature (LOOP11 case E, shear stress -51%).

**N4. Stress and strain must be free to vanish at different places** (added 2026-12-22 on the coordinator's note; source: Meyer 1979, KfK 2764,
as reported in finding 8 of the judge's D90 report on the coordinator's branch; not read by me, friction values not opened). In channels with one rough and one smooth wall the zero of the
shear stress is not at the velocity maximum.
- *Any* eddy viscosity puts them together, whatever sets it, non-local or not, as long as it is finite. Version 1 is out for this reason alone.
- With no rotation, where dU/dy = 0 the uv balance has no production. A closure local in the stresses, the mean gradient and the scale, with an isotropic
  return, then gives uv = 0 there. The offset needs **transport or non-local pressure**. In a rotating channel -2 Omega (uu - vv) also shifts it.
- *Direction alone does not help:* D has the offset only through its transport term A5, which is therefore needed and not optional. Y has it
  from the operator, because eddies formed on both sides reach the point.
- *What A5 implies* (gradient transport with diffusivity K(y), stress loss rate c/T, high Reynolds number). The total stress is linear, so uv'' = 0 and the transport is K' uv'. At the
  velocity maximum uv = (T/c) K' uv', so **y(velocity maximum) - y(zero stress) = (T/c) dK/dy**: the maximum lies on the side where K rises, the rough side.
  A constant K gives no offset. The sign has no free constant; the size depends on A5's.
- *Not evidence:* I recall from memory that Hanjalic & Launder (1972) report this sign; not checked, and so not a blind prediction. The annulus should show an offset by the same argument.

**Strongest of the four:** N1 as mathematics; N3 as a practical threat, because it hits the candidate I would otherwise prefer.

## 3. The rotating pipe, from the exact operator

Local frame turning at Omega = V/r. The mean gradients left are **S = dU_z/dr** and **A = r d(V/r)/dr**. E0 checks that this
is the exact cylindrical mean flow.

**A is not small.** For V proportional to r^p, A = (p - 1) Omega. The simulated exponents already printed in `b1d/screen_rsm.md`
(2.02, 2.02, 1.87, 1.61, 1.38 at N = 0.25 to 4) give A/Omega = 1.0, 1.0, 0.9, 0.6, 0.4. `rdt.py` of S-RDT has S and Omega and no A.
A solid-body core would have A = 0; the simulations do not have one.

**Exact, for modes with no radial wave number at the instant looked at,** k direction (0, s, c), c the tilt against the axis:

| Statement | Check |
|---|---|
| Modes with c = 0 do not feel Omega at all | E2 |
| u_theta = -(c/s) u_z in each such mode: <u_theta u_r> and <u_theta u_z> measure tilt | E3 |
| growth^2 = 2 Omega c [S s - (A + 2 Omega) c] at that instant | E5b |
| the radial wave number grows at rate -(A s + S c), which ends the mode's usefulness | E5b |
| the one tilt that is never sheared away is c/s = -A/S: eddies along the **total** mean shear | E4 |
| those eddies oscillate, with frequency^2 = 2 Omega A [1 + 2 Omega A/(S^2 + A^2)], which is positive for A Omega > 0 | E4 |

**Reading.**
- With A = 0 (S-RDT), modes of small tilt last long **and** are amplified: Pedley's instability. That is why S-RDT found too much stress.
- With A > 0 the modes that last are stable, and the modes that are amplified are sheared away faster. The azimuthal shear is what
  separates them. Its rate is of order Omega, the order of the extra loss found in the follow-up (about 2 Omega k/eps up to N = 2).
- <u_r u_theta> = nu (V' - V/r) exactly, so it is nearly zero at high Reynolds number. By E3 the tilt averaged with weight u_r u_z is then nearly zero. If
  u_z^2 is distributed over tilt in the same way (an assumption), <u_theta u_z> is nearly zero too. A stress model solves the same momentum
  balance but has no tilt, so nothing ties its u_theta u_z to it.
- "The pressure cancels the Coriolis source of u_theta u_z" and "u_theta u_z is small" are the same fact in a steady balance, not two.

**What this does not show.** It was written knowing the pipe data. These are statements about single modes with k_r = 0, not about the
stress. Whether the sum over modes gives the right size is the screen in section 6.

**Other flows with the same operator.** Spanwise rotation and curvature have A = 0 and one term: growth^2 = 2 Omega_s (G - 2 Omega_s) for
rolls (E6). The convex wall and the pipe are therefore **different** cases of one operator. This is why one scalar rate (the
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

Common to both. **Exact:** production, rotation, curvature, swirl, rapid pressure, the mean momentum balance. **Assumed:**
- A1. The nonlinear term acts as a loss of each eddy at a rate set by the turbulence, and a return of part of the energy.
- A2. The returned energy is isotropic in direction.
- A3. The rate does not contain the mean rotation. *N3 is evidence against A2 or A3 and does not say which.*

### Candidate D: directional closure at a point
State C_ij(n; x), one scale equation (eps), one blending field for walls. Loss rate c_s (eps/k) times 3 n.R.n/q^2, as in LOOP12.

| Further assumption | Constants |
|---|---|
| A4 eps equation of standard form | 3 (C_e1, C_e2, sigma_e) |
| A5 gradient transport of C (required by N4) | 1 |
| A6 wall blocking by elliptic blending, applied to each direction | 2 (length, viscous limit) |
| A1 | 1 (c_s) |

**7 constants.** Fitted on: c_s and C_e1 on homogeneous shear without rotation; C_e2 on decay; the rest on the smooth channel and pipe.
No F3 row. 2-D and 3-D: a field equation with two extra angular coordinates, no wall distance, R11 possible.

**Already seen against it (blind, screen-grade):** 4 of 17 scored rows of six homogeneous flows pass (lineC). For it: S-bend passes (3 to 14%), and curved
shear passes 5 of 6 cases, not blind, though the frozen verdict was FAIL on a grid check.

### Candidate Y: the same dynamics across the layer
State C(y, y'; kx, kz) at each wavenumber pair, with viscosity, no-slip, curvature and swirl exact. No eps equation, no blending, no wall distance.
Loss rate c_d times the local eddy turnover rate of that wavenumber; the energy taken out is returned up to a fraction c_f that goes to
small scales. **2 to 3 constants** (c_d, c_f, perhaps a transport weight), fitted on homogeneous shear and decay, then the channel.
- *Assumed besides A1 to A3:* a local rate defined from a two-point state (not yet written down); no phase information.
- *Open:* infinite-Reynolds-number free shear needs similarity variables; roughness and variable density need their own operator;
  cost at high Reynolds number; R11 (in 2-D and 3-D it becomes a stochastic linear simulation).

### Behaviour by argument (not computed)

| Flow | D | Y |
|---|---|---|
| Plain channel, pipe, annulus, open channel | as a stress model: possible after calibration; free surface needs blocking; annulus offset (N4) through A5 only | possible; log-layer kappa is an output and the main risk |
| Plane Couette, Couette-Poiseuille | same local answer as the channel plus transport: **expected to miss** (N2) | rolls exist if the returned energy feeds v, w at kx = 0; size unknown |
| Rotating channel, unstable wall | right sign; no layer-wide rolls | rolls included, saturated by A1 |
| Rotating channel, stable wall | not decided: LOOP11 case E says too much suppression | same, plus supply from the other wall |
| Rotating pipe | section 3; decided by the screen | same, with real radial structure |
| Curved channel, convex | mild: supported by curved-shear data; strong: too much suppression | same |
| Curved channel, concave | amplified; rolls missing | rolls included |
| Injection and suction | paper only: convection of C exact | same |
| Supersonic walls | mean density in exact terms; extra assumption that pressure stays incompressible | same |
| Rough walls | no form; left to `claude/b1d-rough-wall` | no form |
| Sink flow | streamwise strain exact in the operator | same, similarity form needed |
| Free shear | defined; round against plane jet: strain differs exactly, size unknown | needs similarity form |

## 6. Screens, with fail lines fixed here. None has been run

**S-V2-1 (first; minutes; decides whether section 3 is more than words).** S-RDT repeated with the missing shear A.
- *Data:* rotating pipe, Re_tau0 1140 series, medians over r/R 0.3 to 0.7, as S-RDT. u_theta u_z from Ashton et al. The pipe rows are the 3020 series.
- *Computation:* the same exact linear theory, isotropic start, exponential lifetime **0.38 k/eps, unchanged**. Inputs S k/eps and Omega k/eps as
  in S-RDT. A is **not** taken from data: it is solved from <u_r u_theta> = 0. No constant is chosen or changed.
- *Outputs:* swirl exponent p = 1 + A/Omega; F = <u_r u_z>/<u_r u_r> over the same ratio at the same S k/eps with Omega = A = 0 (S-RDT's definition); |<u_theta u_z>/<u_r u_z>|.

| Line | Holds if |
|---|---|
| L1 swirl | p within 0.35 of the simulation at N = 0.25, 0.5, 1, 2 (at least three) |
| L2 stress | F over data within 0.74 to 1.35 at all five N: the old line, unchanged |
| L3 azimuthal stress | at most 0.5 at N = 0.5 and 1 |

  *All three hold:* the linear operator explains the pipe, and D goes on. **Killed** (for the pipe, with a rotation-blind rate): L2 outside at N = 0.5 and at N = 1,
  or no root for A there. *Anything else:* undecided, reported as such.
- *Controls:* A = 0 must return S-RDT's printed values; doubling the direction grid and halving the step must move each output by less than 2%.
- *Expected:* L1 and L3 more likely than not to hold; L2 about even up to N = 1 and less likely at N = 2 and 4.
- *Count for M:* 15 (three quantities, five N), plus the control.
- *If it is killed:* the broken assumption is A3 or A2, the same pair as N3. No factor will be added.

**S-V2-2 (for Y; only after its rate is written down and judged).** Log layer alone, constants set on homogeneous shear and decay, no channel data.
- *Line:* a steady state exists and kappa lies in 0.36 to 0.44. Outside: killed in that form.
- *Expected:* fails (about four in five), since the relatives in the record gave 0.6 to 1.9.

## 7. What I would bet on

| Statement | How sure |
|---|---|
| Direction must be in the state for one rule to cover the pipe and the curved and rotating channels | 80% |
| The missing azimuthal shear is a main part of the pipe's explanation | 60% |
| D, as written, passes every 1-D row | under 3% |
| Y, or D with rolls supplied by Y's operator, passes every row | about 5% |
| D does better on F3 than the published stress model | about 40% |

The bet is the shared exact operator. The weak point of both is the nonlinear part under rotation (A2, A3), and it should be derived
before any solver is written.

## 8. Seen, and limits

- **Row values seen** in pages I had to read: SPEC section 9 (errors of the three reference models and of `principle-c1` on the free-shear rows, and several
  wall-row errors of the reference models), SPEC section 12 (centres), and rotating-channel remarks in the inventor pages. Used for nothing here.
- **Injection and suction:** two inventor pages mention that data; no value was seen. The closed directory was not opened. No score, `run1` file or vault file was opened.
- **Data seen before section 6 was written:** all pipe tables quoted above, S-RDT's output, the simulated swirl exponents and Ashton's u_theta u_z.
  S-V2-1 is therefore a consistency test with fixed lines, not a blind prediction.
- **Not read in full:** Poroseva 2002, the 2005 and 2010s algebraic structure papers, Zhu 2019 (abstracts). Kassinos 2026 was read through a helper's report.
- **Not checked:** N1's nonlinear part by anyone else; the effect of radial structure in the pipe; whether D's angular equation is stable and affordable in a solver.
- **Not settled:** the local rate in Y. Until it is written down, Y is a direction and not a derivation.
