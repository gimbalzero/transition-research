# Question 2: the factor of two in the LRA response equation

Line D (theory), owner sandbox, 2026-12-13. Screen-grade. Frozen test: `LOOPD1_FREEZE.md` (6c345f9), run
`fpD1_lra_factor.py/.log` (862bb24), after-the-verdict kernel check `fpD1b_kernel_check.py/.log`, source search stored
verbatim in `agent_report_lra_factor_sources.md`.

## Answer
- **The response equation of the LRA has a factor 2 that equations (21) and (23) of Yoshida, Ishihara & Kaneda (2003)
  do not show as printed.** LOOP9's reduction of the printed equation was correct; the printed equation is short.
- **Correct values:** `I = integral of g d(xi) = 1.187` (in `xi = tau eps^(1/3) k^(2/3)`, with `K_o = 1.72`), and
  **`K_o = 1.72`** (my reduction gives 1.722; Gotoh & Kaneda 2023 give 1.73 from the same equations). Long-time decay
  rate of the response `g -> exp(-2.07 xi)`.
- LOOP13 was scored with `I = 1.187`, which is the right one. Its unscored variant `I = 1.679` should be dropped.

## Where the factor comes from (step by step)
Conventions (those of the 2003 paper): `<u_i u_j> = int d^3k Q_ij(k)`, isotropic `Q_ij = Q(k) P_ij(k)`,
`E(k) = 4 pi k^2 Q(k)`, triads `int d^3p d^3q delta(k-p-q)`, `p = k - q`.

Exact.
1. The LRA follows a fluid particle: `v(x,s|t)` is the velocity at time `t` of the particle that was at `x` at time
   `s`, `dv/dt = -grad p + nu lap u` at the particle. The correlation is `Q_ij(x,t;x',s) = P<v_i(x,s|t) u_j(x',s)>`
   with `P` the projection on solenoidal fields in `x`.
2. Inviscid, at `t = s`: the first time derivative is `P<(-grad p) u'> = 0`. The second derivative of `v` is
   `D(-grad p)/Dt = -grad(dp/dt) - u_m d_m grad p`; the first part is a gradient and is projected out:
   `d^2 Q_ij/dt^2 |_(t=s) = -P <u_m d_m d_i p (x) u_j(x')>`.
3. The pressure is quadratic: `p = -lap^(-1) d_a d_c (u_a u_c)`.

Lowest-order closure (Gaussian evaluation of the fourth moment).
4. `<u_m u_a u_c u_j>` with the pressure pair `(a, c)` has two non-vanishing pairings, `(m,a)(c,j)` and `(m,c)(a,j)`.
   They are equal because `u_a u_c` is symmetric. Result:
   `d^2 Q_ij(k)/dt^2 |_(t=s) = -2 int d^3q [k.Q(q).k] P_ib(k) (p_b p_c/p^2) Q_cj(k)`.
   **The 2 is the derivative of a square: `delta(u_a u_c) = 2 u_a delta u_c` in the pressure.**
5. The printed equations (15), (21), (23), (25) give `dQ/dt = -eta Q`,
   `eta_il = c int d^3q int_s^t ds' [k.Q(q,t,s').k] P_ib(k) p_b p_l/p^2` with `c = 1`, whose second derivative at
   `t = s` is half of step 4. A lowest-order renormalised expansion must reproduce the Gaussian short-time curvature,
   so `c = 2`.
6. Isotropic inertial range (`k.Q(q).k = Q k^2 (1 - mu^2)`; azimuthal mean of `P(k) q q P(k)` is
   `q^2 (1 - mu^2) P(k)/2`; `Q = (K_o/4 pi) eps^(2/3) q^(-11/3)`; `Q(q,t,s') = g Q(q)`):
   `g' = -h g`, `h(xi) = c (K_o/4) int_0^inf x^(-1/3) A(x) I(xi x^(2/3)) dx`,
   `A(x) = int_-1^1 (1 - mu^2)^2/(1 + x^2 - 2 x mu) dmu`, `I(z) = int_0^z g`.
   Scaling: `g(xi) = ghat((c K_o)^(1/2) xi)`, so `I = Ihat/(c K_o)^(1/2)` with `Ihat = 2.2023`.

## Three independent confirmations
1. **The Kolmogorov constant (frozen test LOOPD1, PASS).** The single-time equation of the paper has the standard
   direct-interaction coefficients, so constant flux gives `K_o(c) = c^(1/3) Fhat^(-2/3)` with `Fhat` a pure number
   computed from `ghat`. Exactly one of `K_o(1)`, `K_o(2)` can be the published 1.72, since they differ by
   `2^(1/3)`. Computed: `Fhat = 0.62572` (two resolutions agree to five figures), **`K_o(2) = 1.722`,
   `K_o(1) = 1.367`**. Self-checks all pass: the tensor contraction of (23) against the reduced kernel (2e-14);
   detailed conservation of the triad function (4e-16); the flux code reproduces the EDQNM relation
   `K_o = 2.76 lambda^(2/3)` as 2.746 (0.5%). This prediction was made before any Kolmogorov constant was computed.
2. **The published kernel.** Gotoh & Kaneda (2023, eqs. 36-40, read from the page) print the three-dimensional
   response equation as `mu = int dp k p J_3(p/k) int G E ds'`, `J_3 = (8/15) x F(1, -3/2; 7/2; x^2)`. In the same
   variables my reduced kernel is `(c/4) x A(x)`. `fpD1b`: the ratio gives `c = 2.00000000` at seven values of `x`
   on both sides of 1. The same paper states (p. 7) that the damping factor printed in Kaneda's 1987
   two-dimensional paper "is too small by a factor of 2", so this slip has a precedent that the author himself
   corrected in print. (That sentence is about the 1987 paper, not about the 2003 one.)
3. **The published curve.** With `c = 2`, `K_o = 1.72`: `g = 0.815, 0.511, 0.274, 0.133, 0.060, 0.026` at
   `xi = 0.52 ... 3.02`; figure 1 of the 2003 paper read at 400 dpi: `0.817, 0.513, 0.273, 0.132, 0.058, 0.025`.
   (This match had been seen in LOOP9 and is not blind.)

## Limits, stated plainly
- Kaneda (1981), Kaneda (1986), Kida & Goto (1997) and Kaneda's 2007 review were **not obtained** (no lawful open
  copy found). The statement "the 2003 paper omits the factor" rests on the printed page of the open repository copy,
  on the argument of steps 1-5, on the Kolmogorov constant and on the 2023 kernel. I have not seen the 1981 derivation.
  It remains possible that the 2003 paper carries the factor in a convention I did not identify; the numbers above do
  not depend on which.
- The same factor is missing in Gotoh & Kaneda (1988, RIMS Kokyuroku 661, eq. 14-15) as read by the subagent from a
  scan; I did not re-read that scan.
- The Gaussian step 4 is the lowest order of the expansion, not an exact statement about turbulence.
- The transfer function used for the flux is the classical isotropic form, written from memory and validated only by
  its conservation property and the EDQNM benchmark (0.5% from the published 2.76).
- `I` is an inertial-range number. Using it at the energy-containing sizes (LOOP9, LOOP13) is a separate assumption.

## Consequence for the notes
- NOTES (LOOP9): "short by a factor of exactly 2 ... I have not found where" is now answered: the printed equation.
- The one-point numbers of LOOP9 under the correct reading: `a_i = 2.17`, `a_ii = 4.35`, interval [1.74, 5.43]; the
  calibrated 1.806 is inside, at the lower end. Still only a consistency check.
- LOOP13's remark that `sigma/S = 0.32` "with the other `I`" matches LOOP2 is void: that `I` is wrong. See Q1 for
  what the 0.45 does and does not mean.

## Sources
Yoshida, Ishihara & Kaneda (2003) Phys. Fluids 15, 2385 (open: Tsukuba repository; pp. 2387-2389 read as page
images). Gotoh & Kaneda (2023) Atmosphere 14, 1053 (open access; p. 6 read as page image, p. 7 quotation checked in
the text). Wanted, not read: Kaneda (1981) J. Fluid Mech. 107, 131; Kaneda (1986) Phys. Fluids 29, 701; Kaneda
(1987) Phys. Fluids 30, 2672; Kida & Goto (1997) J. Fluid Mech. 345, 307; Kaneda (2007) Fluid Dyn. Res. 39, 526;
Kaneda, Ishihara & Gotoh (1999) Phys. Fluids 11, 2154. Andre & Lesieur (1977) J. Fluid Mech. 81, 187 (the 2.76,
quoted from memory, not read).
