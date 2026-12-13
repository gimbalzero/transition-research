# LOOPD1 freeze: the factor of two in the LRA response equation, and the Kolmogorov constant as an independent check

Line D (theory), owner sandbox, 2026-12-13. Screen-grade. Written and pushed before `fpD1_lra_factor.py` exists.

## What has been seen
- LOOP9 (`fp13_lra_rate.log`, NOTES): the reduction with kernel factor `c = 1` gives `g(1), g(2), g(3) = 0.701, 0.316,
  0.113`, `I = 1.679`; with the kernel doubled (`c = 2`) the curve matches the 400 dpi reading of figure 1 of Yoshida,
  Ishihara & Kaneda (2003, "YIK") to plotting accuracy, `I = 1.187`. So the match of `c = 2` to the figure is NOT blind.
- YIK pages 2387-2389 re-read today from the open copy (Tsukuba repository). Eq. (23) as printed has no factor 2.
- Not yet seen: any value of the Kolmogorov constant computed from my reduction; Kaneda (1981, 1986); Kida & Goto (1997).

## Derivation
Conventions of YIK: `<u_i u_j> = int d^3k Q_ij(k)`, isotropic `Q_ij = Q(k) P_ij(k)`, `E(k) = 4 pi k^2 Q(k)`, triads
`int d^3p d^3q delta(k - p - q)`, `p = k - q`, `mu = k.q/(kq)`, `x = q/k`.

Exact steps.
1. The generalised velocity `v(x,s|t)` (velocity at `t` of the particle that was at `x` at `s`) obeys
   `dv/dt = (-grad p + nu lap u)` at the particle. The LRA correlation is `Q_ij(x,t;x',s) = P_x <v_i(x,s|t) u_j(x',s)>`,
   `P` the solenoidal projection in `x`.
2. Inviscid, at `t = s`: `dQ/dt = P<(-grad p) u'> = 0` (a gradient is annihilated). Second derivative:
   `d^2 v/dt^2 = D(-grad p)/Dt = -grad(dp/dt) - u_m d_m grad p`; the first part is a gradient, so
   `d^2 Q_ij/dt^2 |_(t=s) = -P_x <u_m d_m d_i p (x) u_j(x')>`  (exact).
3. `p = -lap^(-1) d_a d_c (u_a u_c)`, so in Fourier space `(d_m d_i p)(p) = + p_m p_i (p_a p_c/p^2) (u_a u_c)(p)`.

Closure step (Gaussian evaluation of the fourth moment; this is the lowest order of the renormalised expansion).
4. `<u_m(k-p) u_a(q') u_c(r') u_j(-k)>` with `q' + r' = p` has two non-zero pairings, `(m,a)(c,j)` and `(m,c)(a,j)`,
   equal by the symmetry of `u_a u_c`. Hence, with `q = k - p` and `q_m Q_ma(q) = 0`,
   `d^2 Q_ij(k)/dt^2 |_(t=s) = -2 int d^3q [k.Q(q).k] P_ib(k) (p_b p_c/p^2) Q_cj(k)`.
   The 2 is the linearisation `delta(u_a u_c) = 2 u_a delta u_c` of the quadratic pressure source.
5. YIK (15), (21), (23), (25) give `dQ/dt = -eta Q` with, as printed,
   `eta_il(k,t,s) = c int d^3q int_s^t ds' [k.Q(q,t,s').k] P_ib(k) p_b p_l/p^2`, `c = 1`. Its second derivative at
   `t = s` is `-c int d^3q [k.Q(q).k] P p p P/p^2 Q(k)`. Step 4 requires `c = 2`.
   **Hypothesis H:** the LRA equation has `c = 2`; eq. (21) and (23) of YIK as printed lack the factor (or carry it in
   a convention I have not identified). Assumption in H: the LRA reproduces the Gaussian short-time curvature (true of
   lowest-order renormalised expansions in general; not verified from Kaneda 1981, which I have not read).
6. Reduction (same as LOOP9, with `c` kept). `k.Q(q).k = Q(q) k^2 (1 - mu^2)`; the azimuthal average of
   `P(k) q q P(k)` is `q^2 (1 - mu^2) P(k)/2`; `d^3q = 2 pi q^2 dq dmu`. With `Q(q,t,s') = g Q(q)` and the inertial
   range `Q = (K_o/4 pi) eps^(2/3) q^(-11/3)`, `g = g(xi)`, `xi = tau eps^(1/3) k^(2/3)`:
   `g' = -h g`, `h(xi) = c (K_o/4) int_0^inf x^(-1/3) A(x) I(xi x^(2/3)) dx`, `I(z) = int_0^z g`,
   `A(x) = int_-1^1 (1 - mu^2)^2/(1 + x^2 - 2 x mu) dmu`.
   Scaling: `g(xi) = ghat(a xi)`, `a = (c K_o)^(1/2)`, with `ghat` the solution for `c K_o = 1`. So
   `I_inf = Ihat/(c K_o)^(1/2)`.
7. Independent discriminator: the Kolmogorov constant. The single-time equation (14), (18), (19) has the standard
   direct-interaction coefficients (`-P_iab P_cde`, `+P_iab P_ecd/2`, i.e. `4 M M` and `2 M M` with `M = -(i/2) P`),
   with the Lagrangian `Q`, `G`. With (25) both terms carry the same time integral, so in the inertial range
   `T(k) = int int_Delta dp dq Theta_kpq ((xy + z^3)/q) E(q) [k^2 E(p) - p^2 E(k)]`,
   `Theta_kpq = eps^(-1/3) int_0^inf g(k^(2/3) t) g(p^(2/3) t) g(q^(2/3) t) dt`
   (`x, y, z` the cosines of the angles opposite `k, p, q`; the classical isotropic form shared by DIA, EDQNM and the
   test-field model; written from memory and therefore checked numerically below). Constant flux `Pi = eps` with
   `E = K_o eps^(2/3) k^(-5/3)` and step 6 gives `1 = K_o^2 Fhat/(c K_o)^(1/2)`, that is
   **`K_o(c) = c^(1/3) Fhat^(-2/3)`**, where `Fhat` is a pure number computed from `ghat`. Therefore
   `K_o(2)/K_o(1) = 2^(1/3) = 1.26` exactly: only one of the two can equal the published 1.72.
   Flux from the symmetrised triad function `S(k,p,q)` (`T = (1/2) int int S`), Kraichnan's form:
   `Pi = (1/2) [ int int_(v,w<1) S(1,v,w) ln(1/max(v,w)) - int int_(v,w>1) S(1,v,w) ln(min(v,w)) ] dv dw` over
   triangles `|v - w| < 1 < v + w`.

## Self-checks frozen in advance
- S1. Monte-Carlo check of step 6: the average over random directions of `q` of the full tensor contraction in (23),
  half its trace, equals `(1/2) int (1-mu^2)^2 x^2/(1+x^2-2x mu) dmu/2` to 1% at `x = 0.3, 1.7`.
- S2. Wick count of step 4 by brute force: for a random Gaussian vector the two pairings are equal (symbolic identity;
  checked numerically on a random symmetric covariance to 1e-12).
- S3. Detailed conservation `S(k,p,q) + S(p,q,k) + S(q,k,p) = 0` for random triads and an arbitrary spectrum, 1e-10.
- S4. EDQNM benchmark of the flux code: with `g = exp(-mu_k t)`, `mu_k = lambda (3 K_o/4)^(1/2) eps^(1/3) k^(2/3)`, the
  code must return `K_o = 2.76 lambda^(2/3)` (Andre & Lesieur 1977, quoted from memory) within 1.5%.
- S5. Two resolutions agree within 1% on `Fhat`, and within 0.5% on `Ihat`.

## Frozen prediction and criterion
If H is right: `K_o(2) = 1.72` within 2% (1.686 to 1.754), and then `K_o(1) = 1.365`.
- PASS (H supported): S1-S5 hold and `K_o(2)` is within 2% of 1.72.
- FAIL-A (H refuted): S1-S5 hold and `K_o(1)` is within 2% of 1.72.
- FAIL-B (my reading of the equations is wrong somewhere else): neither, or any self-check fails.
Reported whatever the verdict: `Ihat`; `I_inf` and `g(0.5 ... 3)` for `c = 2`, `K_o = 1.72` against the 400 dpi
figure reading of LOOP9; the long-time decay rate. A primary-source reading of Kaneda (1981, 1986) or Kida & Goto
(1997) is being sought separately and is recorded beside the verdict; it does not change the numerical criterion.
