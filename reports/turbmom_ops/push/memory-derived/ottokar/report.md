# Second code (Ottokar), weak shear, 2026-12-26. Read: only ottokar_page/second_code.md. Screen-grade; nothing committed.
## Method (the page names none for the first code)
geom.py: triad coefficients by tensors, birth-time waves and legs differentiated by complex step. caseA.py: one similarity function per
memory, 2x2 matrix for (A, B), power-law small-p tail added in closed form. finite.py/run.py: nodes in ln k, ln p x angle Gauss triads with
q >= p, trapezoid in ln tau, round state by Newton, shear answer by ONE dense linear solve (z = 0) or, for S t = 2, solves at real
Laplace z and Stehfest inversion. Unlikely for a first code, where marching in time is the obvious choice.
First-order equations used, per unit S, R1 = 2A PSP + B (n.S.n)P, r0 round:
- linear part: dA/dt = -r0, dB/dt = +k r0'; minus 2 nu k^2 (A, B). X1 = triad sum of three parts:
  (1) birth waves k(t') = k + tau (grad U)^T k in b, P, r0 and the kinematic leg u -> u + tau(-grad U u + 2 n n.grad U u);
  (2) each leg times 1 - [2a PSP + c nSn P], a, c = integrals over the leg's life of h1 plus k d/dk(eta + nu k^2) times elapsed shear;
  (3) lopsided R in sigma at birth. h1 = 2 sum (k.V k)pp/|k+p|^2, V = W_p R1_p - r_p int g_p H1_p (H1 = int h1, from the A's).
- Shell sums: E12 = 4 pi k^2 S (7A - B)/15, H = 4 pi k^2 S 2(B - A)/15. The rotation part of grad U drops out (tested).
## Exact checks
trio energy sum 8e-16; round coefficients = textbook EDQNM geometry (all printed digits); equipartition gives X = 0;
brute azimuth sum with random S, rotation, amplitudes = two-function form to 5e-16; kernel of h1 brute to 1e-13;
linear answer without X: 0.222222, 0.177778 (2/9, 8/45). T(k) = 0 at -5/3: 7e-10. Energy loss of the stirred state 1.00001 (fine).
Direct time march with the same kernels (coarse, C): 0.24268, 0.13310 against Laplace 0.24277, 0.13301.
Largest residual at any node: round < 5e-10, shear solve < 2e-14 (relative). All solves converged.
## A (coarse / fine / fine with wider range)
Ko 1.7218 / 1.7222 / 1.7222. Pure form C1 0.7539 / 0.7545 / 0.7545; C2 -0.1620 / -0.1623 / -0.1623 (A < 0, B > 0).
Unforced: real p nearest zero +0.1189 / 0.1184 / 0.1184, C2/C1 = -0.5761 / -0.5758. Only real root in -0.4..0.6. Complex p not searched.
## B, settled (medium / fine)
k/k_f        3               10              30              100             300             1000            3000
6e-5 C1  .5046/.5046   .3824/.3824   .3319/.3319   .2718/.2718   .2030/.2030
6e-5 C2  .0293/.0292   .0463/.0463   .0762/.0761   .1136/.1135   .1507/.1506
6e-6 C1  .5046/.5046   .3825/.3825   .3322/.3322   .2733/.2733   .2076/.2077   .1228/.1229   .0328/.0330
6e-6 C2  .0293/.0293   .0464/.0463   .0762/.0762   .1140/.1139   .1525/.1524   .2003/.2002   .2490/.2488
The settled answer depends on k/k_f and does not go to the pure form: C1 = 0.745 - 0.275 (k/k_f)^0.118, C2 = -0.162 + 0.160 (k/k_f)^0.118
fits k_f = 6e-6, k/k_f > 10, within 0.004 and 0.003 (two constants fitted, exponent from A). The deviation grows with k.
## C and D: means over k = 4..16 x 0.0043 (medium / fine; Stehfest 14; N = 12 differs by < 0.0007)
k_f    R_lambda   S t = 2: C1        C2              settled: C1       C2
0.006  287.1      .2427 / .2427   .1327 / .1327    .4072 / .4072   .0348 / .0348
0.004  380.6      .1458 / .1458   .1784 / .1783    .3779 / .3779   .0426 / .0426
0.009  215.7      .3628 / .3628   .0853 / .0853    .4542 / .4542   .0281 / .0280
C with lowest k = k_f/10 or k_f/100, or highest k = 2.2 instead of 3: changes < 0.0002. At k = 4 / 16 units, C: C1 .376/.183, C2 .119/.146.
At S t = 2 the answer is far from settled.
## Readings chosen
1. C and D start from the settled round state, with memories of T reaching to minus infinity; shear acts on legs born before t = 0 only after t = 0.
2. "State of each moment": h_k(s, s - t') uses R at s all along the leg. Inside h_k the page doesn't say which moment A_p(r) sees.
   Taken: the same present state. Other reading (its own past, t - r + r'): C gives .2427, .1326 (medium, N = 12) against .2429, .1325: no matter. Settled: identical.
3. Stirrers' own shear left out: A_p has neither tilting nor a moved wave p; h_p's lopsided part is kept in A_p.
4. xi uses e = 1 exactly. Energy = int E dk with E = 4 pi k^2 r, so the stirring's "total 1" is int F dk = 1.
No error found on the page.
## Not checked
Stability of the settled state and how long it takes to be reached; complex p; finite S; other
stirring widths or shapes; the page's (2), (5) as physics; S = 0.0319 as conversion of 0.5. geom.py is shared by A and B-D, so A and B
agree independently only in the time integrals, interpolation and tails; the geometry rests on the brute tests (test_geom.py).
