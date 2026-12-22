# If the state must say which way eddies lie: the smallest exact system for a 1-D flow

> **Standing check:** every statement about the rotating pipe is tested with the azimuthal shear A = r d(V/r)/dr in it before it is written.

**Status:** one page, 2026-12-22. **Judge on 5aa32308: SOUND WITH LIMITS;** its corrections are in. No model, nothing solved. Counts: `validation/turbmom_v2_structure_system.py` / `.log`; pipe numbers: `validation/turbmom_v2_rapid_pressure.log`.

## Answer
1. **I find no small exact system.** A closed one is the whole distribution over directions. With tensors, each equation needs the next higher tensor. (For the rotating pipe N1 supports this; for plain shear it is plausible, not shown.)
2. **What would ours have that the published model lacks? I found nothing: not for the swirl, not for the energy, not for the constant that changes with Reynolds number.** That is not a proof. For the swirl the exact equations do give the form of the rapid part; it just doesn't close in tensors. For the other two they give no form.
3. **One thing is ours to use:** the energy miss is mostly the paper's experiment. Against our held simulation it is 20%, not 80%.

## 1. The state
n: direction of an eddy's wave vector. M = < n_i n_j u_k u_l >: what the rapid pressure needs, for shear, A and Omega alike.

| Carried | Numbers: pipe with swirl | plane flows, spanwise rotation, curved channel |
|---|---|---|
| stress R | 6 | 4 |
| + dimensionality D (along which directions eddies vary) | 11 | 7 |
| + stropholysis Q* (their handedness) | 18 | 10 |
| **needed for exact rapid pressure in the R equation** | **27** | **15** |
| still missing (a fourth-rank part) | 9 | 5 |
| the D equation asks for further | 9 | 5 |

So R, D and Q* carry 18 of 27. The missing fourth-rank part must be modelled, and carrying it only moves the problem one rank up.

## 2. The equations, with A in them
Pipe, frame turning with the local fluid: Omega = V/r, S = dU_z/dr, A = r d(V/r)/dr.

| Equation | Exact terms | Must be closed |
|---|---|---|
| mean flow | nu dU_z/dr - <u_r u_z> linear in r; **<u_r u_theta> = nu A** | nothing |
| R (6) | production by S and A; turning by Omega and by the coordinates; viscous diffusion | rapid pressure (9 missing numbers); slow pressure; dissipation tensor; turbulent and pressure transport |
| D (5 more) | turning of n and energy production by S and A. Omega does not enter: it neither turns n nor changes an eddy's energy | two fourth-rank parts; how the nonlinear term and transport change D |
| Q* (7) | production by S, A; turning by Omega | a fourth- and a fifth-rank part; its nonlinear loss |
| length or dissipation (1) | none | all of it |
| wall | no slip; blocking is non-local in the pressure | all of it, in a one-point rule |

That is 21 profiles in the pipe and 12 in plane flows (2 and 1 velocities, 18 and 10 for the state, one scale). In homogeneous turbulence R + D + F = q^2 I holds and F need not be carried; near walls it does not hold.

**The directional form** replaces R, D, Q* by the energy and polarisation in each direction. All linear terms are then exact and closed, A included. The nonlinear part, transport, scale and wall are open in the same way. Our S-V2-1 is its simplest case and failed.

## 3. The two misses and the moving constant
**Swirl** (0.35 against 0.27 of the wall speed at mid-radius).
- It is set by one balance: 0 = 2 Omega <u_theta^2> - (2 Omega + A) <u_r^2> + pressure and the rest.
- **The first two terms nearly cancel.** In the simulation the rest is +17, +11, -1, -13, -26% of 2 Omega <u_theta^2> at N = 0.25 to 4. An error of 10 points moves the swirl exponent by about 0.3.
- **Long eddies can't settle it:** with n_z = 0 and an isotropic start they carry no <u_r u_theta> at *any* A. So the swirl depends on eddies that do vary along the pipe, on transport and on the nonlinear part: the least known pieces.
- *Ours:* nothing found. A sharper target only: the five percentages above.

**Energy level** (20% high at N = 1; from N = 0 to 1 it grows 1.56 times in the model, 1.18 times in the simulation).
- Momentum fixes <u_r u_z>, so production is known from the shear. The energy follows from <u_r u_z>/k and the scale equation.
- *Ours:* nothing found.

**The constant that changes** (1.65, 1.58, 1.5 for the production of dissipation).
- No exact equation gives it. A changing value says that the scale equation, or the wall treatment, lacks something at low Reynolds number.
- *Ours:* nothing found. Our rule would have to hold one value, and would then show that error openly.

## 4. What follows
- **Building our own structure model would be renaming.** The published one, as a yardstick, is the right step.
- **What we can add is tests, not terms:** the balance percentages above, the fall of <u_r u_z> with N (0.65 at Re_b 17000), and one frozen set of constants across flows. The published work has none of the last.
- **A first check for any structure model, before solving a pipe:** put the simulated stresses in and compare its pressure with those five percentages, A included. It costs minutes. It needs D and Q*, which no held simulation of a rotating pipe gives, so they would have to come from the model itself.

**Limits.** "Nothing" is a statement about what I can derive, not a proof that nobody can. The percentages leave viscous terms out and rest on medians over r/R 0.3 to 0.7 of one simulation series (Re_tau0 1140). The swirl of the published model was read at one radius.
