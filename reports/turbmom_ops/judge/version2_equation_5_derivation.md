JUDGE REPORT  mode=DERIVATION  item=reports/turbmom_ops/ideas/v2_equation_5.md  commit=b26767005a4b
VERDICT: SOUND WITH LIMITS, as the statement of one closed, unsolved equation between smooth plane walls. It is not a derived law, and it makes no prediction, so there is nothing to freeze yet.
Reason: I tried to break the fading rate with my own code (turning, carrying, streaks, its own memory) and did not succeed. What remains are stated assumptions, known violations and gaps in notation.

RULINGS
1. One defined equation: SOUND for plane walls, with one notation gap (finding 1).
2. Conservation, positivity, closed averages: SOUND, same conditions as before.
3. Turning, carrying, streaks, walls included: SOUND.
4. No first-gradient repair: SOUND within its class (finding 4).
5. Finiteness and settling: SOUND for the size change; for h with its memory, supported on a small set of waves, OPEN for a real state.
6. Ko = 2.029: SOUND; status told honestly.
7. New violations: none found. Ready for a written test plan: yes, with finding 6. Ready for a claim: no.
8. Claims: see the end.

FINDINGS

1. [limits] Definition.
 - A_s with P(h+V)P and the componentwise memory in D_s can stand together: the stirrer, a fluid velocity, uses A_s; the swirl and the result, treated as scalars, use e^(-s(h+V)/2). The page says so in step 4. They are different motions next to a wall (the componentwise one does not keep a swirl solenoidal). That is a further choice and is missing from the list of choices.
 - The noise condition holds for both: with pure numbers each gives exactly 1/(sum of the three), and it fixes the weight uniquely.
 - "Symmetric kernel" and "^T" are wrong if read literally. With mean shear, h is complex: in my test its imaginary part is 8 to 12% of its size. It must be Hermitian, with ^T the conjugate transpose for each wave. A coder using the plain transpose loses positivity. The intended reading follows from real fields in y, x, z, but the page doesn't say it.

2. [supports] Conservation and positivity. <D^T D> is non-negative, V is positive, and projecting keeps both. The exponent contains nu times the Stokes operator, so A_s returns no-slip solenoidal fields, the triad cancels as before, and -uv ~ y^3 survives.

3. [supports] Exact demands, own code:
 - streak stirrers with random profiles in y: exactly 0;
 - uniform carrying: 2e-14;
 - turning about the wall-normal axis, swirl at the wall: 1e-8 against 0.37 to 0.52 for strain, for uniform turning and for a turning that falls to zero at the walls;
 - full h with its memory, stirred only by waves that don't vary along the flow: making the streaks 5 times stronger changes h of such waves by 2e-15.
 The streak demand assumes no rotation across the flow and no streamline curvature, as before.

4. [limits] The impossibility claim. Requiring zero for rigid turning fixes the extra term to c (grad a)^T u - (1-c)(grad a)u; I rederived this. Streaks acting on streaks need c = 0, streaks acting on cross-flow motion need c = 1. So it holds for: size read by the Stokes operator, and a term local and linear in the first gradient. It is not shown for nonlocal or nonlinear terms. The page's words "to first order in the gradient" cover most of this.

5. [limits] h with its own memory. Small closed sets of waves, made-up statistics, viscosity 0.01 and 0.001:
 - iteration from three starts (almost 0, 0.3, 30) reaches the same h within 1e-5;
 - 16, 32, 48 modes: rates of six smooth swirls change by 0.2% or less from 32 to 48;
 - h is positive for the one wave printed (lowest eigenvalue 6 and 23% of the highest), and by form for all.
 This is evidence for one solution, not a proof, with 8 or 14 waves and smooth stirrers. Nothing is shown for a real near-wall state or a wide range of waves.

6. [limits] What a plan must fix before a solution would mean something:
 - the reading in finding 1;
 - the starting disturbance, and a check that the final state doesn't depend on it (R = 0 always solves the equation);
 - the set of waves and heights and a second resolution;
 - the outcome that would count as failure, written before the run. The page has none;
 - that a plane channel's answer is known to everyone here, so it can refute but is not blind.
 No further exact demand has to be settled on paper first, as far as I can see. Items 1 and 2 of the page's open list can only be answered by such a solution.

7. [limits] Listed violations (spin, shear in the memory, y^2, helicity and plane enstrophy between walls) are correct. Without walls h is one number per wave, so helicity is safe there; the page's wording leaves that open. Two limits not listed:
 - very long streaks count as tearing when their shear acts on swirls that vary along the flow, while the same shear in the mean flow doesn't. The rule changes abruptly between "mean" and "very long";
 - with weak turbulence and viscosity only, the exact memory acts on one side of the product, here half on each side. They agree without walls and differ between walls when Stokes modes are correlated (by argument, size not computed).

8. [limits] Ko. Own calculation: 2.0295 on two grids. No data enters; "chosen", not derived. It misses the measured range by 19 to 35%, and the page says so. Moving from 1.77 to 2.03, away from the measured range, speaks against selection by Ko.

9. [minor] The committed script tests the size change C, not h, and its first demand is zero by construction. The page says h with memory was not computed.

10. [minor] Pipe, annulus and curved channel: "by argument" is plausible, not checked. They remain outside the equation as written.

MAY BE CLAIMED
 - One closed equation for smooth plane walls, unsolved, no number from data, its choices listed in words.
 - It conserves energy in the exchange and keeps averages non-negative (stated conditions).
 - Its fading rate is zero for uniform carrying, for rigid turning about the wall-normal axis, and for streaks acting on motion that doesn't vary along the flow.
 - Ko = 2.03 as an output that misses the measured range.
MAY NOT BE CLAIMED
 - Derived from the Navier-Stokes equations, first-principles, or one assumption.
 - That a turbulent state exists, or anything about friction, slope, rotation, curved or rough walls, or success over version 1.
 - That h has one solution, or settles, in general.
 - That all exact demands hold: the listed ones are violated.

RAN: verify_logs on the script (OK); own ko5.py, dem5.py, h5.py (same directory).
NOT CHECKED: h with real statistics or many waves; cost; curved walls; finding 7's sizes; literature; any flow. "Written before the run" can't be verified (one commit).
