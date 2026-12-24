# Rapid pressure from the eddies' structure (route B)

> **Standing check:** every statement about the rotating pipe is tested with the azimuthal shear A = r d(V/r)/dr in it before it is written.

**Status:** derivation, 2026-12-22. **Stopped at the stop rule:** the exact part gives no closed expression for the two pipe numbers. No model was evaluated, nothing was fitted.
**Judge on 8d95f9de:** UNSOUND as written, because A was left out of the main conclusion; the exact part is right and the stop is earned. This is the corrected text; section 6 lists the changes.
**Checks and numbers:** `validation/turbmom_v2_rapid_pressure.py` / `.log`. Directions: r, theta, z (pipe axis). Omega = V/r, A = r d(V/r)/dr, S = dU_z/dr. n: direction of an eddy's wave vector. < >: sum over eddies.

## Answer
1. **B is a published model.** The class is the structure-based model of Kassinos and Reynolds; Poroseva and others (2000, 2002) ran it in this very pipe. Writing it again would be renaming.
2. **It keeps the pipe turbulent at N = 1,** where ordinary stress models lose the turbulence. Against our held simulation it gets the fall of u_r u_z about right (0.59 against 0.65), has 20% too much energy and too much swirl (0.35 against 0.27). The "twice the energy" of the first version came from the paper's experiment (section 3).
3. **The exact part explains part of both numbers.** Eddies long along the pipe do not feel Omega, but they do feel A. With A in, such eddies cancel the source of u_theta u_z to within 4 to 16%, and lose u_r u_z faster: 1.31 times at N = 1, against 1.96 in the simulation. About a third of the increase, with no tilt and no action of rotation. The rest is open.
4. **Better rapid pressure alone is not enough, as far as tested:** S-V2-1 had the exact rapid term, locally, with one start and one lifetime, and failed on swirl and stress ratio at the shear it solved for. Other nonlinear parts are untested, and nothing is said on u_theta u_z.

## 1. Exact
| | Statement | Check |
|---|---|---|
| X1 | Coriolis force plus its pressure only **turns** each eddy's velocity about n, at rate 2 Omega n_z | 2e-15 |
| X2 | What is left of rotation in the u_theta u_z equation: -2 Omega < n_z^2 u_r u_z - n_z n_r (u_z^2 - u_theta^2) - n_z n_theta u_r u_theta > | 3e-15 |
| X3 | What is left in the u_r u_z equation: -2 Omega < n_z n_theta (u_z^2 - u_r^2) + n_z n_r u_r u_theta - n_z^2 u_theta u_z > | 3e-15 |
| X4 | The size of X3 is at most 2 Omega k | holds |
| X5 | Eddies with n_z = 0 do not feel Omega at all. **They do feel A,** which tilts them in the plane across the pipe and weakens their u_r | 2e-15 |
| X6 | The same eddies, started isotropic in that plane, carry no u_r u_theta at any A | below 0.005 of u_r u_z |

**These are one expression with two components.** The rapid terms from S and A have the same form. All need < n_i n_j u_k u_l >, the M tensor.

- **First number, the cancellation.** The source is (2 Omega + A) u_r u_z: 9.9 per k/eps at N = 1, not 6.8. With A in it, the simulations need about 95 to 105% (was 92 to 108% with 2 Omega only), and the published stress model's rapid term cancels 20% (was 10%).
  For eddies with n_z = 0 the Omega part cancels exactly. The A part does not: pressure gives 1.16, 1.14, 1.11 of the whole source at N = 0.25, 0.5, 1 (lives 0.38 k/eps, isotropic start; confirmed by the judge).
  **Long eddies are sufficient, not shown to be the cause:** the simulated plain pipe is far from that limit (section 3).
- **Second number, the loss** (13.5 against 6.9 at N = 1). Two exact sources: A, already in long eddies (above: 1.06, 1.14, 1.31, 1.68, 2.03 times at N = 0.25 to 4, against 1.17, 1.40, 1.96, 3.78, 4.67); and Omega, only through eddies with n_z not zero, by X3.
  A and S also act through the rapid pressure of such eddies. That a one-signed tilt is *needed* is not shown.
- **Could Omega supply the rest?** X4 does not forbid it: even the whole extra loss is 15 to 19% of that limit up to N = 1. *Weak:* the limit ignores the measured stresses.

## 2. What a 1-D rule can carry, and what must be closed
| Carried | Its exact transport | Missing |
|---|---|---|
| R and D (stress, dimensionality) | needs M and the fourth moment of n | M is fixed by R and D only without rotation (Kassinos & Reynolds). D has no energy weighting by component, so it gives neither X2 nor X3 |
| plus Q* (stropholysis), the handedness | needs the next higher moment | the smallest set the authors accept under rotation; closed for weak anisotropy only |
| energy and polarisation by direction (Cambon's split) | **closed** for all linear terms | nothing in the rapid part. The nonlinear part, walls and transport stay open |

No finite set closes (N1). So any expression for both numbers contains a modelling choice, either in M or in the nonlinear part. **That is where the stop rule applies.**

**The one closed version has been run** with one start and one lifetime (S-V2-1). At the shear it solved for, it gives too little u_r u_z and the wrong swirl.

## 3. How the published model did (Poroseva, Kassinos, Langer & Reynolds 2000, fully developed pipe)
Curves of their figure 7 (Re 20000), now read from the vector drawing, at r/R = 0.5. Beside them our held simulation at Re_b 17000.

| N = 1 | model | the paper's experiment | held simulation |
|---|---|---|---|
| u_r u_z over q^2 (N = 0: 0.147; 0.126; 0.140) | 0.056 | 0.048 | **0.077** |
| q^2 over U_b^2 (N = 0: 0.0106; 0.0122; 0.0116) | 0.0165 | 0.0092 | **0.0137** |
| azimuthal velocity over wall speed | 0.35 | 0.19 | **0.27** |
| u_r u_z, N = 1 over N = 0 | 0.59 | 0.29 | **0.65** |

- **The experiment and the simulation disagree,** and the last line shows it best: by the momentum balance it is close to the ratio of the two wall stresses. With the viscous part (judge) that ratio is 0.69 in the simulation and about 0.34 in the experiment, so rotation would remove about 66% of the friction there. Its own friction was not looked up.
- **Against the simulation the model does better than the paper suggests in energy** (20% high, not 80%) **and in the fall of u_r u_z.** Not in the rest: its share of u_r u_z in the energy is 27% low and nearer the experiment's, and in swirl model and experiment miss the simulation by the same amount, on opposite sides.
- **u_theta u_z:** small at r/R = 0.5, as measured. At 0.7 to 0.8 the experiment is 2 to 3 times the model.
- The paper gives no loss coefficient, so the second pipe number itself can't be read from it.
- **Not one frozen rule.** The production constant of the dissipation equation is 1.65, 1.58 or 1.5 with Reynolds number and flow. A swirl term needed near the entrance **kills the turbulence** in the developed pipe and was removed there. The wall length is on below y+ 60 and off above.
- **Walls:** the pressure at the wall comes from elliptic relaxation, as in stress models. In a simulated plain pipe the core's dimensionality along the stream is about 0.2 to 0.25 of the total (isotropic 0.33; Stylianou et al. 2016, by eye): long eddies, but far from the limit n_z = 0.
- **Constants:** at least 4 in the structure equation, 3 in the dissipation equation, 3 for transport, plus the wall. On which flows they were set was not found in what I read. If on rotating flows, our calibration list does not allow them today.

## 4. What this changes
| Assumption | Before | Now |
|---|---|---|
| "The rapid pressure is the gap in the pipe" | shown for u_theta u_z | holds for u_theta u_z in stress models. For the loss of u_r u_z: a third of it follows from A in long eddies; the rest **not shown** |
| "B's first step needs a new expression" | yes | a published one comes near. New is only whether **one** set of constants from lawful flows can do it, and repair the swirl |

**Decided (coordinator, 2026-12-22):** B as our own expression stops. A published structure model is built as a yardstick by another helper.

**Not derived here:** the rotating channel and Couette lines of the first step, since no expression passed the pipe. Couette: X1 to X5 say nothing, there is no rotation.

## 5. Not checked, and seen
- Poroseva 2002 (journal version), Kassinos 2001 and Langer & Reynolds (Stanford report TF-85, a scan without text) were not read. Figure 7 was read from the drawing after a first reading by eye.
- The simulation's Reynolds number is 15% below the paper's. Which of experiment and simulation is right was not checked further; a second simulation set (Ashton 2019) agrees with ours on u_r u_z within 4%.
- **Seen before writing:** both target numbers, S-V2-1's output, Ashton's u_theta u_z. Nothing here is blind.

## 6. Changes after the ruling
A put into answers 1 to 4 and section 1; "no extra loss" withdrawn; tilt no longer called necessary; the limit X4 called weak; cancellation and the stress model's share recomputed with A; "not enough" limited to what S-V2-1 tested; X6 added; section 3 re-read from the drawing and set beside the held simulation.
