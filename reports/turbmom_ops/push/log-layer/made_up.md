# Made-up problems with known answers (Honorine). For two hands that don't see each other's programs
Units: |k| = 1, velocities in V, U' = 1/y, U = ln y, half space y > 0, nu(y) = e y. Fields u = (u,v,w)(y) exp(i(kx x + kz z)), kx = cos t, kz = sin t, solenoidal, v(0) = 0, no stress at y = 0 from the wall (free slip; finite dissipation is enough), decaying at infinity.
**L u** = P[ -i kx (ln y) u - (v/y) e_x + div(2 nu(y) S(u)) ], P the projection by pressure on solenoidal fields with v(0) = 0, S the symmetric gradient.

## T1. The toy closure
    0 = L R + R L^H + q0 P Q P^H,    nu = e y,  e = 1/B + c sqrt(I)
    Q(y,y') = w(y) w(y') exp(-(y-y')²/2) times the 3x3 unit matrix,   w(y) = y exp(-y)
    R(y,y') = <u u^H>;   I = - int_0^{2 pi} dt int_0^inf dy/y Re R_uv(y,y; t)
(For |k| = 1 with y standing for ky. For other k the force scales as the problem does.) R is linear in Q, so I = q0 J(e). q0 = 1, B = 50. **Asked:** J(0.05), J(0.1), J(0.2), J(0.4) and I for c = 0.5 and c = 1, each to 0.3% with two resolutions.
Symmetry: t -> -t mirrors w; t -> t + pi is the conjugate. So t in 0 to pi/2 is enough.

## T2. Products at chosen points
Made-up, smooth, positive, solenoidal averages: with a scalar amplitude and |p| = p, direction p^ = (cos t, 0, sin t), n = (0,1,0), m = p^ x n (horizontal, across the wave),

    R_p(y,y') = p^-2 sum_{j=1..4} g_j(t) f_j(py) f_j(py')^H,       f_j a solenoidal field given by (V_j, W_j):
    f = V n + i V' p^ + W m        (V' the derivative with respect to py; check: i p^ . f p + dV p/d(py) = 0 up to the sign of the convention: use f = V n + i V' p^)
    V_1 = x e^-x,            W_1 = e^-x (1 + x/2)
    V_2 = x² e^(-x/2)/2,     W_2 = -i 0.7 x e^(-x/2)
    V_3 = 0,                 W_3 = 1/(1+x)²
    V_4 = 0.6 x e^(-0.7x),   W_4 = 0.5 i e^(-1.4x)
    g_1 = 1,  g_2 = 0.5 + 0.3 cos² t,  g_3 = 0.4 + 0.4 sin² t,  g_4 = 0.3 + 0.2 sin t cos t
For t outside a half circle use R_{-p} = conj R_p. *(Whoever finds that g_4 or the phases break this or the mirror t -> -t in w uses the formula on 0 <= t < pi and the conjugate on the rest, and doesn't assume the mirror. The program under test may use the mirror; then g_4's product term is replaced by 0.3 for both.)*
Made-up memory: G_p(tau) = exp(-i cos t · p · tau · ln y) exp(-0.4 p tau - 0.1 (p tau)²) times the projector, in the order [phase] [projector]; C_p = G_p R_p.
**Asked:** gain G1 = [F_k(tau) G_k(tau)^H] and loss G2 = [S_k(tau) R_k G_k(tau)^H] of `bench.md` section 1 at |k| = 1, t = 0.3, 0.9, 1.4; tau = 0.5, 2; and their sum tested against five fields: with a = f_1, f_3 and f_2 of the wave k, the numbers <a, X b> for (a,b) = (1,1), (2,2), (3,3), (1,3), (2,3), X = G1 + G2 + h.c. Partners with p < 0.03 or q < 0.03 are left out by the factor p^4/(p^4 + 0.03^4) on R_p in gain and in loss alike, and on nothing else.
Also h_k (E3) at the same waves between the same fields, with A_p(r) = exp(-0.3 p r) times the unit, at tau = 0.5 and 2.
To 0.3% with two resolutions; say what is reached.

## T3. The marched memory with its cap (condition C4 of the ruling)
A made-up positive state of full rank with slip at the wall, on the shell |k| = 1 with x = y; other waves by stretching, R_p(y,y') = p^-2 r(t; py, py'):

    r = s [ sum_{j=1..4} g_j(t) f_j f_j^H  (T2, g_4 replaced by 0.3)  +  r_5 ]
    r_5 = <f f^H> for f = V n + i V' p^ + W m, V and W independent of each other, with
    <V(x) V(x')*> = 0.3 a(x) a(x') (1 + d + d²/3) e^-d,    a = x e^(-x/3)
    <W(x) W(x')*> = 0.3 b(x) b(x') (1 + d) e^-d,           b = e^(-x/3),      d = |x - x'|
    <V' V'*> and <V V'*> are the derivatives of the first line (it is smooth enough).
Mean flow U = ln y, viscosity nu = 0.05 y, L as at the top. No steady state is asked and none is implied.
**March** (E3 of `bench.md`; h[0] = 0, A = G = 1 on solenoidal fields at tau = 0), for the whole shell together, since h needs A of all partners:

    dA/dtau = -(1/2)(h(tau) + N) A,    N the viscous part of -L;     dG/dtau = [L - h(tau)] G;    and at every age G -> M G
    h_k(tau) = 2 int d²p  D_ij D*_i'j' g_{k-p}(y,y')  int_0^tau dr [A_p(r) R_p A_p(r)^H]_jj'(y,y')
    cap: W = G R^(1/2) in the energy measure int dy; M G is the change of G with the least square of (W' - W) for which W' W'^H <= R. It is applied at each step to the G already capped before; the step goes to zero.
Partners with py or py' small: the factor q(py) q(py') on R_p in h, in gain and in loss alike, q(x) = x²/(x² + 0.03²), for each leg that is a partner (p and q = k - p).
**Strength s:** 1 first. If the cap takes less than 5% of tr(G R G^H) at every age and direction, take 0.3, then 0.1; keep the first that reaches 5%. ("Takes": trace of G R G^H without M minus with M, over the trace of R, accumulated along the march with the cap on.)
**Asked** at t = 0.1, 0.8, 1.5 and tau = 0.5, 1, 2: with f_1, f_2, f_3 and one more field f_5 (V = x² e^-x, W = x e^-x) the numbers <f_a, G R G^H f_b> for (a,b) = (1,1), (2,2), (3,3), (5,5), (1,3), (2,3), where <f,g> = int dy f*.g; the same without the cap; <f_a, h f_a> for the four fields; the share taken by the cap. Then <f_a, (Y + Y^H) f_a>, Y summed over ages from 0 to 2 with E1's F and S.
Each to 0.5% by two resolutions in heights, ages and directions, or say what is reached. Pass line of the comparison 1%.

## Correction, 26 December, before any comparison (found by Rosalba)
T2 as written jumps at t = 0: V W* has one sign on each side, which no real state does (mirror: V W* is odd in t; with p -> -p it must be real at t = pi/2). T2 stays as it is, for whoever has done it. **T2s**, asked in the same way, is the smooth version:

    W_1 -> W_1 sin t,    W_2 -> W_2 sin 2t,    W_4 -> W_4 sin 2t,    g_4 = 0.3,    the formula for all t (conjugate rule and mirror now hold by themselves)

**T3 uses the T2s fields**, in the state and as test fields f_1 to f_3 (at the asked t); f_5 stays V = x² e^-x, W = x e^-x. K2a is decided on T2s; T2 is reported beside it.

## Readings, fixed 26 December (from Leocadie's report)
- **Partner cut in T2 and T2s:** each R of a partner carries the factor (gain: C_p and C_q; loss: C_q only). G and R_k carry none, h carries none.
- **In T3:** the same rule with q(py) q(py') of that partner, and there h's R_p carries it too. G, A and R_k carry none.
- [phase] [projector]: project first, then the phase.
- D_ij acts on g only; after moving the derivatives, <a, h b> = 2 int d²p of sigma_a g_q sigma_b*, sigma = d_i a_j d_j r_i.

## T3h. The fading alone, nothing marched (26 December, 15:30, after K7 had missed by up to 3% in h)
The state r of T3 (T2s fields, strength 1), the cut of T3 on R_p as before, |k| = 1. **A is given, not marched:**

    (i)  A_p(r) = 1:                h(tau) = tau H,     asked: H
    (ii) A_p(r) = exp(-0.3 p r):    h at tau = 0.5 and 2

times the unit on solenoidal fields. Asked at t = 0.1, 0.8, 1.5: <f_a, h f_a> for f_1, f_2, f_3, f_5, to 0.1% by two resolutions. And one marched number, h not in it: with h = 0, so dA/dr = -(1/2) N A, J_t(tau) = int_0^tau A (q r q) A^H dr of the shell itself: <f_a, J f_a> for the same four at tau = 0.5 and 2.
Line for "the same": 0.3%. *If (i) and (ii) agree, the gap of K7 is in the march of A or the repetition; if J agrees too, in the repetition or the ages.*
