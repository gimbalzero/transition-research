# Page for the second code: weak shear in a closure whose memories multiply (Marcellus, 2026-12-26)

For **Ottokar**. This page holds everything needed. It quotes no result of the first code. **Don't open** anything else in this folder, `judge/`, `pieces.md`, `ideas/`, the theory book, or `equation.md`: they quote numbers.

## Equations (no walls, uniform gradient, the closure without its cap)
Symbols: k wave vector, P_k = 1 - k k^T/k², R_k = <u_k u_k^H> (3 x 3), T_kpq = <u_k u_p u_q> with k + p + q = 0, (grad U)_ij = dU_i/dx_j, nu viscosity.
Waves move with the main flow, dk/dt = -(grad U)^T k. L u = -(grad U) u + 2 k (k.(grad U) u)/k² - nu k² u.
Exact coupling: du_k*/dt = sum over ordered p, q of b_k(u_p, u_q), b_k(a, c) = (i/2) P_k [(k.a) c + (k.c) a].

1. dR_k/dt = L_k R_k + R_k L_k^H + X_k + stirring, X_k = Y + Y^H, Y_ad = sum over ordered p, q of (b_k)_dbc T_abc.
2. T_kpq(t) = int dt' [G_k x G_p x G_q](t, t') sigma(t'), one memory G on each leg, from the start or from minus infinity.
3. sigma_abc = 2 conj(b_k)_ade (R_p)_bd (R_q)_ce + 2 conj(b_p)_bde (R_q)_cd (R_k)_ae + 2 conj(b_q)_cde (R_k)_ad (R_p)_be, at t'.
4. dG_k/dt = [L_k(t) - P_k h_k P_k] G_k, G_k(t', t') = P_k, tau = t - t'.
5. h_k = 2 sum over all p of (k.[int_0^tau A_p(r) R_p(t) A_p(r)^H dr] k) p p^T/|k + p|². dA_p/dr = -(1/2) P_p (h_p(r) + nu p²) P_p A_p as printed on the source page, A_p(0) = P_p. **Check the factor 1/2 here** against (4): in the round state without main flow the stirrer's memory A_p and the leg's memory G_p are meant to be one function of the lag. Say which reading you take.
Continuous limit: sums become integrals; E(k) = 4 pi k² r(k) with R = r P, and the energy is int E dk = (1/2) <u.u>.
**Weak shear:** U_1 = S x_2, first order in S on the round state. Everything first order in S counts: exact motion of R and of the three legs, moved waves (so h_k at the wave the flow has moved), lopsided R in sigma at its birth time, and lopsided R in h_k with the state of each moment. The stirrers' own shear is left out of h, as (5) says.

## What to compute
E12(k) = shell sum of (R_k)_12; H(k) = shell sum of (k_1 k_2/k²) tr R_k; xi = e^(1/3) S k^(-7/3), e the energy loss. **C1 = -E12/xi, C2 = -H/(2 xi).** Units: nu = 1, e = 1. Stirring: fixed input in the round equation, F(k) ~ exp(-[ln(k/k_f)/0.3]²/2), total 1; it adds no lopsided part.
Exact case first: without X, on k^(-5/3), C1 = (2/9) Ko t/t_N and C2 = (8/45) Ko t/t_N, t_N = (e k²)^(-1/3).

| Case | Report |
|---|---|
| A. Endless k^(-5/3) range, nu = 0 | Ko. The settled answer of the pure form k^(-7/3), as C1 and C2. Unforced settled answers, R1 ~ k^(-13/3 + p) with S = 0 in the equations of R1: the real p nearest to zero, or "none in -0.4 to 0.6", and its C2/C1 |
| B. Stirred, k_f = 6e-5 and 6e-6, settled | C1 and C2 at k/k_f = 3, 10, 30, 100, 300, wherever k < 0.03 |
| C. Stirred, k_f = 0.006 (state the R_lambda you get); shear switched on at t = 0, S = 0.0972 in these units, S t = 2, stirring kept | means of C1 and C2 over k = 4, 5, ..., 16 times 0.0043 |
| D. As C with k_f = 0.004 and 0.009, and as B's reading (settled) for all three | the same means |

Two grids for each number. **Agreement lines, fixed now:** Ko within 1%; p within 0.01; C1 and C2 within 0.03 each in A and B, within 0.015 in C and D. The lead compares; you don't see the first numbers before yours are written.
