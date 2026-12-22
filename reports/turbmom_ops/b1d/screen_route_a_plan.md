# Screen S-A-PAIR, plan: does a refit of route A with the size-dependent pair keep turbulence at both rotations?

**Status:** plan, committed before its script exists (2026-12-22). Algebra and ordinary differential equations in time; no flow solver, no wall, no scored row. Screen-grade: never a result.
**Why:** the judge found that `../ideas/v2_route_a.md` passed over an option: the exact symmetry line for g4, g5 **together with** the pair g1\*, g3\*. With borrowed values its window is wide, but plain shear is wrong. Can a refit repair that?

> **Standing check:** every statement about the rotating pipe is tested with the azimuthal shear A = r d(V/r)/dr in it before it is written.

## 1. The form
phi = -(g1 eps + g1\* P) b + k [(0.8 - g3\* |b|) S + g4 (bS + Sb - 2/3 tr) + g5 (b W^T + W b^T)], with g4 = 3.4286 - 1.2857 g5 (exact line). **Free: g1, g1\*, g3\*, g5.**
The quadratic return term g2 is set to zero: steady plain shear gives three equations, and they are used up below. The list can't determine it.

## 2. Two facts on paper, before any run
1. **Steady plain shear fixes everything except one split.** Its three equations (b_11, b_22, b_12) are linear in three numbers: G1 = g1 + g1\* P/eps, g3\*, g5. So
   - the one undetermined direction is g1 against g1\* at fixed G1;
   - **the window can't depend on that split,** because every equilibrium of this dissipation equation has the same P/eps, with or without rotation. Nor can the pipe fraction. **Lines 1 to 3 are therefore the same for both rules below; only line 4 can differ;**
   - plain shear is met by construction (three equations, three unknowns). Line 1 tests only whether the solution is admissible and is the state the equations run to.
2. **HOM12 can't test rotation in any form of this kind.** The turbulence is symmetric about the axis of rotation, so b W^T + W b^T = 0 and the Coriolis production vanishes: the rotation effect is exactly zero for every set of constants, against +0.037 and +0.039 measured (seen). HOM12 tests the strain response only.
   *Correction:* prediction 4 of `v2_route_a.md` ("rotation effect of the right sign") was impossible. **HOM14 is the only laboratory rotating state left in the verdict.**

## 3. Data that set the constants
Homogeneous shear without rotation, stations with total shear St from 8 on (simulations: 8 to 16, before the box is filled), at least two stations:
Tavoularis & Corrsin 1981; Tavoularis & Karnik 1989 cases A and G; Rogers & Moin 1987 runs u, w, x; HOM24. Case L (one station) and O (St below 3) drop out by this rule. HOM25 is left out: S k/eps of 16 to 18.
- Each source gives one mean state (b_11, b_22, b_12, P/eps). P = -u1u2 S. Dissipation as given; for Tavoularis & Karnik from the growth of q² (log fit from St 5 on).
- No source file states an uncertainty of b. The error of each component is therefore the standard deviation between the seven sources. With an exact solution the weights have no effect; they matter only if the solution is inadmissible and a bounded least-squares fit is needed.
- **Admissible:** g1 > 0, G1 > 0, g3\* ≥ 0, 0 ≤ g5 ≤ 2.667 (g4 ≥ 0). If the exact solution is outside, the bounded weighted fit is used.
- **Spread:** the fit is repeated on each source alone, and lines 2 and 3 are printed for each.
- Decay: no data held, not needed.

## 4. The rule for the split (both are run)
- **Rule P:** g1\* = 1.8, the published value.
- **Rule L, linear theory:** g1\* ≥ 0 such that the form without g1 (rapid limit) comes closest to exact linear theory of **non-rotating** shear from isotropy: least squares over b_11, b_22, b_12 at St = 1, 2, 3, 4. The value for St 1 to 8 is printed as a check.
  Not used: linear theory *with* rotation, since that would put line 2's answer in.
- If g1 = G1 - g1\* P/eps is not positive, that rule has no admissible value, and that is the report.

## 5. Lines
| # | Line | Pass if |
|---|---|---|
| 1 | plain shear: b_11, b_22, b_12 the equations run to from isotropy | each inside the range of the seven sources |
| 2 | window of R = 2 Omega/S that keeps an equilibrium, at the mean measured P/eps | lower end ≤ -1.00 **and** upper end ≥ +0.35 |
| 3 | pipe at N = 1, both Omega and A in the source: g5/4 + 0.31 g4/4 | ≥ 0.40 (twice the published 0.20; about 1 is needed) |
| 4 | b equation driven by the measured strain, rotation and eps/k from the measured first station: rms error of the measured stresses over q², all later stations | HOM14: at least 10% below the published set's; HOM12 b, c, d together: not more than 10% above it |

- **Rival on line 4:** published elliptic model away from walls (g1 3.4, g1\* 1.8, g3 0.8, g3\* 1.3, g4 1.25, g5 0.40), same input, same start.
- **All four must hold,** for the same rule. One failure closes A, and the reason is the assumption named in the report.
- Line 2 is also printed at the published P/eps of 1.886 with the same constants. If the two verdicts differ, line 2 is "undecided", which doesn't pass.
- If lines 2 or 3 change verdict in more than two of the seven single-source fits, the report says that the calibration list doesn't fix the answer.
- **Numerics:** window step 0.02; time step halved, change below 0.001; exact linear theory on two direction grids, change below 0.001.
- **Apart, not in the verdict:** rotating homogeneous shear of Brethouwer 2005 (R = 0, -1/2, -1, -3/2, 1/2), same treatment. Low Reynolds number, and S k/eps of 9 to 18.

## 6. Seen before
All of these data, including the measured stresses of HOM12 and HOM14, and the windows with borrowed values (judge: -0.99 to +0.48). Nothing in sections 3 to 5 was tried out. The lines are blind to the constants only.

## 7. My odds
Line 1: 90%. Line 2: 20%. Line 3: 40%. Line 4: 45%. All four: 5%.
**Reason:** the judge's wide window came with a shear stress 40% too large. Repairing that takes a stronger return or a weaker production of stress, and both narrow the window at both ends.

## 8. What it can't show
Walls, friction, transport, the size of any miss on a row. A pass gives A a reason to be designed, not a reason to be scored.
**Count for the register:** 2 rules and the rival on 3 flows outside calibration (HOM14; HOM12; Brethouwer): 9.
