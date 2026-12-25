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
