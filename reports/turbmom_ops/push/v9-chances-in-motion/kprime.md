# K', the first correction of version 2.2's equation without shear, term by term (Oddny, 30 December 2026)
**UNJUDGED.** Written for a term-by-term comparison with Solvor's own derivation (Ada, 04:23 UTC), before theirs was opened. In numbers it is `dG` and `kprime` in [paths.py.txt](paths.py.txt), pushed at 5521817b with [checks](paths_check.log.txt).

**From** [next-form](../next-form/page.md), (3) to (8), with A = 0, steady round given energies R_q = U_q P_q, linear loss n_q (nu q², or any function of size), a nudge at time 0, age t. m = k + q runs over all partners q, both signs. a = R_q k = U_q P_q k, b = P_m q, f(x,t) = (1 - e^{-xt})/x, E(x,y;t) = int_0^t e^{-x(t-r)} e^{-yr} dr.

**Answers:** G_k = e^{-n_k t} P_k + g_k, C_k = G_k U_k at every age (so nothing beyond G R).

    dg_k/dt = - n_k g_k + P_k sum_q [ H + B_m S + B_q (Z1 + Z2) ] P_k ,      B_m = -(n_m - n_k),  B_q = -(n_q - n_k)

| term | tensor | function of age |
|---|---|---|
| H, pressure loss | - 2 (k.a)/m² (P_k q)(P_k q)^T | f(n_q,t) e^{-n_k t} |
| S, bent, then carried back | (k.a) P_m + (P_m a) q^T | [ 2 E(n_m, n_k) - E(n_m, n_k+n_q) - E(n_m+n_q, n_k) ] / n_q |
| Z1, the partner's path shift | - a q^T (the corrected sign) | [ E(n_q, n_k) - e^{-n_q t} f(n_k,t) ] / n_q |
| Z2, the nudge shifts the partner's path | - [ a b^T + (R_q b) q^T ] | [ E(n_q, n_k) - E(n_q+n_m, n_k) ] / n_m |

For partners with m = 0 nothing is added. **The trio:**

    T = int_0^inf dr [ G_k x G_p x G_q ](r) sigma(R),       K' = part of T linear in g_k, g_p, g_q

sigma is the Gaussian source with R at the earlier time, equal to today's in a steady state. The same as the pair closure's trio integral with C = G R put in, which is how the program does it.
**With a loss alike for all** B = 0: only H is left, Kaneda's own theory.

**Left out, as the form leaves it out:** D in C = G R + D (of the same order as the viscous terms, by next-form section 2, but entering (3) two orders higher; *in the trio integral it would enter at the order of K'*); foursomes at the start.
**Checks:** settle.cpp 1e-4; plain sums 5e-4; frozen carrying; equal energies.
