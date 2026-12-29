# Plan: does the rest know a pair only as a sum? (S1; Tyra, 29 December 2026)
**Status: OFF. Gate: not testable as written ([report](../../../judge/v6_s1_plan_gate.md)). Never programmed or run. Replaced by the cheaper test the judge pointed to: [lines_s1_t2.md](lines_s1_t2.md).**
**Question.** S1 gives <uu(z) v v'> from two-place averages. Is that nearer the truth than leaving the non-Gaussian part out, and does it keep the fluid free of divergence at the second place?
**Why now.** One minute's work on small exact flows can stop S1 before anybody solves an equation in 6 to 10 variables.

**Exact flow.** Navier-Stokes in a periodic box, no mean flow, no stirring; many draws from Gaussian starts with one round spectrum, peak at wave 2 to 3; 32³ points, waves up to 10 (products free of aliasing); viscosity fixed beforehand so that dissipation fades well inside the net (energy at the last wave below 1e-4 of the peak at all times read). Read at t = 0.5, 1 and 2 turnover times of the start (box length of the peak wave over rms speed). 48 draws in 4 groups. *The flow is small and slow; nothing here speaks for high speed or walls.*

**What is computed** at separations r along the three axes, r = 2 to 10 net steps, averaged over place, draws and axes:
- F_ijk(r) = <a_i(x) v_j v'_k>, a = pressure push. *Exact* from the draws.
- *S1:* its h + h' is the least-squares fit of uu(z) - G by a function of v plus a function of v' (that is what the two containment equations say). Functions as polynomials of degree d = 2, 3, 4, all from two-place averages; the push then from Poisson's equation over all z.
- *G alone* (Gaussian rest given both velocities) and *quasi-normal* (fourth averages from pair averages by the Gaussian rule).

**Numbers read**
- D = |S1 - exact| / |quasi-normal - exact|, root mean square over components and r.
- E = |S1 - exact| / |exact|.
- V = root mean square of d_k F_ijk of S1 (second place), over that of its single terms.

**Controls (a miss means no answer).** Exact F: V below 0.02. At t = 0 all three ways agree with the exact one within the scatter. First degree: S1 returns <a_i v_j> and <a_i v'_j> within the scatter. d = 3 and 4 agree in D within 0.1. Half the step moves D by less than 0.02. Scatter of D from the four groups below a quarter of its distance to the nearest line; else more draws (up to 192), decided on the scatter alone.

| Outcome at t = 1 and 2 | What we do |
|---|---|
| D >= 1 at either | **S1 out:** the pair-made non-Gaussian part is no better than none. The claim "only a sum" is wrong for a real flow; record what the three-way part looks like, repair nothing |
| D <= 0.5 at both and V <= 0.05 | S1 goes on: its steady equation in round flow (6 variables), plan to a gate |
| D <= 0.5 and V > 0.05 | the claim holds roughly, the form contradicts its own ties: back to paper for a form that keeps both |
| else | can't tell; reported |

**Not decided by this:** whether S1 has a settled state (tests 5, 6). **Choices that nothing forces:** the start, sizes, times, 1, 0.5 and 0.05. None enters an equation; the draws never set or choose a number or form.
**Cost:** under an hour on 4 cores; saved after each group.
