# Screen S-ROLL: large rolls on top of the published stress-transport model, curved channel

Written 2026-12-22 before any number was computed. Screen-grade, not evidence. It tests candidate 2 of the
[inventor report](../ideas/inventor/2026-12-22_roll_carried_stress.md): the streamwise roll equations (kx = 0), with the eddy viscosity taken from the
background model (EB-RSM as published, solved in [S-RSM](screen_rsm.md)) in place of the straight-channel one that failed. This is a
repair after a failure and is counted as such.

**Assumption under test.** The stress that model misses on curved walls is carried by rolls that grow on its own mean flow.

**Quantities.** Solved S-RSM fields at Re_b 40000, r_c/H 40.5, 20 and 10 (n = 400, start 1; no benchmark row).
ν_b = ν + 0.21 T<v²>, the model's own gradient-diffusion viscosity; no new constant.
1. λ0: the factor on the curvature coupling that makes the least stable roll neutral. Below 1 the roll grows.
2. Effect on the walls. The roll's stress s = −uv of that neutral mode is added to the mean momentum balance with ν_b held fixed, total stress a + b/r²,
   no slip and unchanged r-weighted bulk velocity. This gives the change of friction on both walls up to one amplitude. The amplitude is then
   chosen so that the concave wall's error against the simulation is zero, and the convex wall's remaining error is read.

**Lines, fixed now**, at r_c/H 40.5 and 20 (10 is printed, not judged):
- Killed if λ0 ≥ 1 at both (no roll, no effect), or λ0 < 0.1 at both (rolls would swamp errors of 8%).
- Killed if, with the concave wall repaired, the convex error is larger than it was before the roll at both.
- Kept for a derivation only if 0.1 ≤ λ0 < 1 at both and the convex error falls below 5% at both.
- Anything else: undecided; it is not adopted.
- The numbers must agree within 2% between 100 and 130 collocation points; otherwise no verdict.

**Controls.** Constant viscosity: critical value 1707.8. Coupling set to zero: no growing roll.

**Expected.** λ0 between 0.2 and 0.8. On the walls: a roll adds momentum transport across the gap, so I expect it to raise the friction on both
walls, which would make the convex wall worse. If so, the candidate dies on the second line.

**Count in the register:** 3 (one formula, three curvatures).
