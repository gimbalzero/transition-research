## 12-27, where does the gap between answer and two-time average come from? (Hadewych)
**Question.** Form 1c writes C = G R. In developed turbulence the two differ. What exact term was thrown away, is it tied to the transfer, and can it be put back without a number?

**Reasoning.** With S = -grad ln(density), integration by parts gives G = <u(t) S^H>, so

    D = C - G R = <u(t) (u - R S)^H>                          zero for a Gaussian start, zero at equal times
    fixed places:   D'(0) = <n u^H>                           the transfer itself; sums to zero over swirls
    moving:         D'(0) = 0                                 the transfer is carrying, the rest a gradient
                    sum tr D''(0) = -2 nu <w.S.w> - [<|grad p|²> - Gaussian value]       stirring terms aside

The viscous part is a trio average, and the steady balance gives it from pairs. The pressure part is an average of four swirls. At second order in the coupling, with t(k|q) the energy k gets from swirl q through carrier p,

    D_k = sum_q t(k|q) int_0^tau G_p(r) [G_k(tau-r) G_q(r) - G_q(tau)] dr       fixed-place leftover minus the carried part

Guess (form 1B): eddy fading does to a bent swirl what viscosity does, D_k' = -l_k D_k + sum (l_q - l_k) Th_p G_q t(k|q).

**Outcome.** `HINT`, by hand, small checks by the author only (`page.md`, `checks/`).
- The curvature sum holds on one made-up field to 2e-5, the second-order form to 1e-4.
- In the moving frame C = G R is right to the order 1c keeps, except for viscosity. The rest comes with terms 1c also drops.
- 1B, first order, inertial range: area under C is -0.24 of that under G, which no settled average can have. Kaneda's constant would rise by 0.22 in ln.
- Four cores with forms; which survive is for somebody else to test. "Can't be closed without a number" isn't shown.

**Broke on.** 1B: the first-order gap is as large as G, so nothing small controls it. 1C (label time): goes below -1. Births white in time: wrong slope at age zero. Lasting births: exchange no longer sums to zero (known since DERIV_LRA_T 9.21).

**Taught.**
- Say the frame first. The gap is the transfer at fixed places and a four-swirl effect when moving.
- With one tensor per trio, energy is safe for any D. Equal sharing isn't: D must vanish with the trios, so a fixed ratio C/G by size is excluded.
- Two curves don't tell the sign of the repair: partners with independent strengths lower the transfer, partners with one strength raise it.
- Test a proposed C for a non-negative area before anything else.

**Unsure.** Which part of the curvature is larger at our speeds: single moments would tell. The stirring terms. Shear, walls. Whether the curvature sum is published.
