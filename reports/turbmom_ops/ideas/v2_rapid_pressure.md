# Rapid pressure from the eddies' structure (route B)

**Status:** derivation, 2026-12-22, for the judge. **Stopped at the stop rule:** the exact part gives no closed expression for the two pipe numbers. No model was evaluated, no kill line was needed, nothing was fitted.
**Checks and numbers:** `validation/turbmom_v2_rapid_pressure.py` / `.log`. Directions: r, theta, z (pipe axis). Omega = V/r, A = r d(V/r)/dr, S = dU_z/dr. n: direction of an eddy's wave vector. < >: sum over eddies.

## Answer
1. **B is a published model.** The class is the structure-based model of Kassinos and Reynolds; Poroseva and others (2000, 2002) ran it in this very pipe. Writing it again would be renaming.
2. **It already comes near both target numbers at N = 1,** where ordinary stress models lose the turbulence. It misses the swirl, and has about twice the energy.
3. **The exact part explains one number and leaves the other open.** Eddies that are long along the pipe do not feel rotation. That gives the cancellation, and by itself gives *no* extra loss of u_r u_z.
4. **Better rapid pressure alone is not enough.** S-V2-1 had the exact rapid term, locally, and failed. What differs in the published model is its nonlinear part, transport and dissipation equation.

## 1. Exact
| | Statement | Check |
|---|---|---|
| X1 | Coriolis force plus its pressure only **turns** each eddy's velocity about n, at rate 2 Omega n_z | 2e-15 |
| X2 | What is left of rotation in the u_theta u_z equation: -2 Omega < n_z^2 u_r u_z - n_z n_r (u_z^2 - u_theta^2) - n_z n_theta u_r u_theta > | 3e-15 |
| X3 | What is left in the u_r u_z equation: -2 Omega < n_z n_theta (u_z^2 - u_r^2) + n_z n_r u_r u_theta - n_z^2 u_theta u_z > | 3e-15 |
| X4 | The size of X3 is at most 2 Omega k | holds |
| X5 | Eddies with n_z = 0 do not feel rotation at all | 2e-15 |

**These are one expression with two components.** The rapid terms from S and A have the same form. All need < n_i n_j u_k u_l >, the M tensor.

- **First number, the cancellation.** By X5 it is complete for eddies that are long along z. So 92 to 108% needs no new physics, only long eddies. The published stress model has none, and cancels 10%.
  *With the azimuthal shear the source is (2 Omega + A) u_r u_z, not 2 Omega u_r u_z: 9.9 against 6.8 per k/eps at N = 1. The inventor's equations contain A; the text says 2 Omega.*
- **Second number, the loss** (13.5 against 6.9 at N = 1). Long eddies give 6.9, no change. An extra loss from rotation needs < n_z n_theta (u_z^2 - u_r^2) >: a **tilt** of the eddies towards the azimuth, of one sign, weighted by their energy. It is zero without rotation, by mirror symmetry.
- **Could rotation supply it? Yes.** It needs only 15 to 19% of the limit X4 at N = 0.25 to 1, 13% at N = 2 and 6% at N = 4. So this is no no-go. But nothing in the exact part says how large the tilt is.

## 2. What a 1-D rule can carry, and what must be closed
| Carried | Its exact transport | Missing |
|---|---|---|
| R and D (stress, dimensionality) | needs M and the fourth moment of n | M is fixed by R and D only without rotation (Kassinos & Reynolds). D has no energy weighting by component, so it gives neither X2 nor X3 |
| plus Q* (stropholysis), the handedness | needs the next higher moment | the smallest set the authors accept under rotation; closed for weak anisotropy only |
| energy and polarisation by direction (Cambon's split) | **closed** for all linear terms | nothing in the rapid part. The nonlinear part, walls and transport stay open |

No finite set closes (N1). So any expression for both numbers contains a modelling choice, either in M or in the nonlinear part. **That is where the stop rule applies.**

**The one closed version has been run.** S-V2-1 is the directional form with isotropic start and one rotation-blind lifetime. At the shear it solved for, it cancels 77% and 58% of the source at N = 0.5 and 1 (from its committed output) and gives too little u_r u_z.
A finite set of tensors approximates that calculation. If it does better with the same nonlinear part, it does so through its error.

## 3. How the published model did (Poroseva, Kassinos, Langer & Reynolds 2000, fully developed pipe)
Read once, by eye, from their figure 7 at r/R = 0.5; rough.

| N = 1 | structure model | experiment (Imao et al. 1996) |
|---|---|---|
| u_r u_z over q^2 (N = 0: 0.145, 0.127) | 0.054 | 0.048 |
| u_theta u_z over u_r u_z | 0.4 to 0.5 | about 0.45 |
| azimuthal velocity over wall speed | **0.34** | **0.18** |
| q^2 over U_m^2 | **0.018** | **0.009** |

- **Works:** the drop in shear stress, the small u_theta u_z, no loss of turbulence at N = 1.
- **Fails:** swirl too close to solid rotation; energy rises with N instead of staying.
- **Not one frozen rule.** The production constant of the dissipation equation is 1.65, 1.58 or 1.5 with Reynolds number and flow. A swirl term needed near the entrance **kills the turbulence** in the developed pipe and was removed there. The wall length is on below y+ 60 and off above.
- **Walls:** the pressure at the wall comes from elliptic relaxation, as in stress models. In a simulated plain pipe the core's dimensionality along the stream is about 0.2 to 0.25 of the total (isotropic 0.33; Stylianou et al. 2016, by eye): long eddies, but far from the limit n_z = 0.
- **Constants:** at least 4 in the structure equation, 3 in the dissipation equation, 3 for transport, plus the wall. On which flows they were set was not found in what I read. If on rotating flows, our calibration list does not allow them today.

## 4. What this changes
| Assumption | Before | Now |
|---|---|---|
| "The rapid pressure is the gap in the pipe" | shown for u_theta u_z | holds for u_theta u_z in stress models. For the loss of u_r u_z: **not shown** |
| "B's first step needs a new expression" | yes | a published one comes near. New is only whether **one** set of constants from lawful flows can do it, and repair the swirl |

**For the coordinator to decide, none started:**
1. **Reproduce the published structure model as a yardstick,** beside SSG/LRR-omega. It answers whether structure helps on our four flows. Needs the 2000 wall-flow paper (Kassinos, Langer, Haire & Reynolds) for the full equations; not looked for yet. My odds that it beats the elliptic-blending model in the rotating pipe: 60%; on the four flows together: 30%; full pass: under 1%.
2. **Stop B.** Reasonable if rotation constants may not be set on rotating flows (see `v2_next.md`).

**Not derived here:** the rotating channel and Couette lines of the first step, since no expression passed the pipe. Couette: X1 to X5 say nothing, there is no rotation.

## 5. Not checked, and seen
- Poroseva 2002 (journal version), Kassinos 2001 and Langer & Reynolds (Stanford report TF-85, a scan without text) were not read. Figure 7 was read once.
- The experiments and our simulations differ in Reynolds number; the comparison above is within the paper.
- **Seen before writing:** both target numbers, S-V2-1's output, Ashton's u_theta u_z. Nothing here is blind.
