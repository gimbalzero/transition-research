# Leaving out sound: how large is the error? (Gideon, 2026-12-25)

**Plan and marks pushed before the program.** Screen-grade.

**By size.** At bulk Mach M the wall-friction Mach number is about M u_tau/u_b, 0.05 to 0.07 of M for smooth channels: M_tau 0.08 to 0.1 at M 1.5, 0.11 to 0.2 at M 3.
- Pressure fluctuations of the swirls: about 2 to 3 tau_w, so p'/p = (2 to 3) 1.4 M_tau²: 2 to 4% at M 1.5, 3 to 17% at M 3 with the widest range.
- Temperature fluctuations by carrying: (0.4 M²)(u'/u_b) of T_w at most, about 0.1 at M 1.5 and 0.3 at M 3. **Density changes come mostly from heat, not from sound**, and heat is kept.
- Neither is itself the error in C_f. What sound does to the *stress* has to be computed.

**The computation.** Uniform shear S at uniform density, exact linear motion, one size k: with sound speed c against without. Start: round, solenoidal, no pressure disturbance. One number rules it: m = S/(c k). Output: the change of the shear stress -<uv> and of energy, for m = 0.05 to 0.6 at St = 2, 4, 6,
and its power in m. In a wall layer S = u_tau/(0.4 y) and k is about 1/y to 2/y, so m is about M_tau/0.4 to M_tau/0.8: 0.1 to 0.25 at M 1.5, 0.15 to 0.5 at M 3. (0.4 is used for this estimate only; it enters no equation.)

**Marks.** Program: at m -> 0 the incompressible answer within 0.1%. **Sound may be left out at a Mach number if the change of stress stays below the row's limit** (2.3% at Mach 3; about 1% at 1.5) over the whole range of m and St above. In between: "open".
Said beforehand: linear, no walls, one start; it can show that the error is large, not prove that it is small.

---
## First run: unconverged, no verdict
As planned (start without pressure): the change of stress was 3 to 15% and swung in sign with m and time. Finer directions moved it by up to 4.6%, more than the limits. So **the marks can't be read**, though as printed they said "too large" at both Mach numbers.
Cause of the swings: swirls without their own pressure at the start ring, and the sound of that start stays for good, since nothing damps or carries it away. A steady flow has no such start.

## Second run, fixed now, pushed before it is computed (a change made after seeing the first)
- **Start in balance:** the pressure that the swirls make without sound, and the small divergence that its change needs (first order in m²). What is left is what a finite sound speed does to swirls that are already there.
- The first start is repeated with enough directions, beside it.
- Converged means: finer directions and half the step move every change of stress by less than 0.2% (of the stress). Otherwise "unconverged".
- Marks unchanged: 1% at Mach 1.5 (m 0.1 to 0.25), 2.3% at Mach 3 (m 0.15 to 0.5), largest change over St 2, 4, 6. **The verdict is read off the balanced start; if the two starts disagree, both are reported and the ringing one bounds the harm of sound that comes from elsewhere.**
- Expected: a change that goes as m².
