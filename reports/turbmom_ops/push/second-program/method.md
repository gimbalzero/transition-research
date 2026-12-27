# The second program: how it solves form 1c (Anatole, 26 December)
Written from `equation.md`, `walls.md`, `bench.md` and the answers in [questions.md](questions.md). No file of the first program was opened.

| Part | How |
|---|---|
| Functions of y | polynomials, (1-y^2)^2 P_n for v and (1-y^2) P_n for wall-normal vorticity, made orthonormal in energy; Gauss points enough for all products. A second choice: viscous eigenmodes cut out of a larger polynomial set |
| Exchange | the force on a motion is the integral of its **strain** times the product of two swirls (one partial integration; nothing left at the walls). Given: 2 D* [C C] D. Taken: 4 D* [C H] e, H the partner's response to a strain. Products at pairs of heights, on a net of separations in x and z that is exact for them |
| Fading | pressure written in polynomials that are orthonormal in the energy of their gradient, for every wave k - p, so no delta function appears; the kernel is made once |
| Cap | the **dual**: M = (1 + Lam)^-1 with a price Lam >= 0. Conditions: room Q = R - M S M >= 0 and Lam Q = 0. Newton steps on Lam = positive part of (Lam - Q), both scaled by a power of R (first 1/4), so that nearly empty motions weigh like full ones; if Newton stalls another power is tried, which can't change the answer. Hard cases are reached by walking from S = R. Every map is tested by its conditions, which prove the least value whatever way it was found |
| Time | linear motion by the matrix exponential with U at mid-step; fading at mid-step from the present and the last moment; exchange by the trapezoid, closed twice; the stirrers' memory by the exponential midpoint rule; the cap at the end of every step, on every age, against R of that moment, S with the R of birth |
| Memory integral | trapezoid over births, half weight at both ends |

**Differences from the first program that vanish as step and border go to zero:** fading at mid-step (hers: start of the step); a birth enters the exchange as 1 (hers: as the projector on motions above the border); more polynomials for the pressure.

Checks: `validation/turbmom_v2_second_checks.py`, log beside it.
