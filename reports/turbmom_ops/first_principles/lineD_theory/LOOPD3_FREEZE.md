# LOOPD3 freeze: the direction factor that follows from the LRA response equation, on straight shear and the S-bend

Line D (theory), owner sandbox, 2026-12-13. Screen-grade. Written and pushed before `fpD3_*.py` exist.
NOT blind: the S-bend stresses (`fp17_sbend_compare.log`), the Rogers-Moin medians and the Tavoularis-Corrsin values
have all been seen. LOOPD1 (factor 2, PASS) has been seen; it does not enter here (the factor is normalised).

## Derivation
Conventions as in LOOPD1. Exact step (LOOPD1 step 4, no isotropy assumed): for Gaussian statistics the Lagrangian
correlation of mode `k` has curvature `-2 int d^3q [k.Q(q).k] P(k) pp P(k)/p^2`, `p = k - q`; the LRA response
equation (YIK eq. 23) has the same tensor: decay-rate tensor
`eta_il(k) = c int d^3q int ds' [k.Q(q,t,s').k] P_ib(k) p_b p_l / p^2`.
What this says, with no modelling:
- (a) the other eddies enter through `k.Q(q).k`, the spectrum of their velocity component along `k`. This is the
  contraction LOOP4 guessed. Integrated with equal weight over all `q` it would be `k^2 n.R.n`.
- (b) the weight is not equal: `|P(k) p|^2/p^2 = q^2 sin^2(k,q)/|k - q|^2`. It vanishes as `q^2/k^2` for `q << k`
  (a uniform sweep does not decorrelate a Lagrangian mode: no sweeping term) and vanishes for `q` parallel to `k`.
- (c) the rate is a tensor on the polarisation plane: the component of the mode's velocity along `P(k) q` decays.
- (d) the Eulerian direct-interaction equation has instead `[k.Q(q).k] (P - P pp P/p^2)`, whose `q << k` limit is
  `k^2 n.R.n` times a time: pure sweeping, giving a rate `k (n.R.n)^(1/2)`, not `n.R.n`, and no energy transfer.
  EDQNM uses an isotropic rate. So `3 n.R.n/q^2` is not the rate of any of these closures; it is (a) without (b), (c).

Closure assumptions needed to turn this into a factor for the lumped model (which carries directions, not sizes):
- B1. Every direction `m` of the straining mode has the same radial spectrum and the same correlation time as in the
  inertial range (`Q ~ q^(-11/3)`, time `~ q^(-2/3)`, long-time limit of the time integral), so the size integral can
  be done in closed form: `int_0^inf x^(-1/3) dx/(1 + x^2 - 2 x mu) = J(mu) = (2 pi/sqrt 3) sin((pi - phi)/3)/sin(phi)`,
  `mu = cos(phi) = n.m` (standard integral; checked numerically in the script).
- B2. Polarisation-averaged scalar rate (half the trace of `eta`), as the replacement event is scalar.
- B3. Replacement by an isotropic mode, energy-conserving, time scale `1/S` times one number `s` (as LOOP4).
Then the rate of a mode with direction `n` is `s S f(n)`,

    f(n) = N^-1 int dOmega_m [n.Phi(m).n] w(n.m),   w(mu) = (1 - mu^2) [J(mu) + J(-mu)]/2,

with `Phi(m)` the model's own stress tensor per unit solid angle of wave-vector direction (`int Phi dOmega = R`),
symmetrised in `m -> -m` (real field), and `N` such that `f = 1` for isotropic turbulence
(`Phi = q^2 P(m)/(8 pi)`). LOOP4's factor is the same expression with `w = const`. Closed form:
`w(mu) = (pi/sqrt 3) sin(phi) cos((pi - 2 phi)/6)`.
Variant reported, not scored: the large- and small-`q` limits of the kernel both give `w = 1 - mu^2`
(`f` proportional to `n.R.n - n n n n : M`, `M_ijkl = int m_i m_j Phi_kl dOmega`).

## Method
`fp15_curved_transient.Population` is subclassed (imported, not changed); only the hazard is replaced. Each step the
modes' covariances are binned on an equal-area grid of directions (`nb x 2nb` cells in `mu` and azimuth), `f` is
evaluated at cell centres and each mode takes the value of its cell. Because the model is inviscid, the growth rate in
straight shear is `lambda = 2 (-uv/q^2)` (LOOPD2 step 2), read from the state after spin-up.
- Straight shear: spin-up for total shear 40 at `s` = 0.2, 0.3, ..., 1.2 (12 x 24 directions, step 0.05, `nb` = 12);
  `s_D` = maximum of the parabola through the best grid point and its neighbours, rounded to 0.01 (the LOOP4 rule,
  so that the only change from LOOP12 is the factor). If the best point is an end of the grid, the grid is extended
  once by five steps; if it is still at an end, FAIL (no interior maximum).
- S-bend: exactly the LOOP12 run (`fp16`): 17 x 34 directions, step 0.05, `G = 1.6`, same segments, with `s_D` and
  `nb` = 16; plus half step, and `nb` = 24.

## Self-checks frozen in advance
- K1. `J(mu)` closed form against numerical quadrature at five `mu`: 1e-6.
- K2. Isotropic population: `f` within 2% of 1 on every cell.
- K3. Machinery: with `w = const` the subclass reproduces the LOOP4 spin-up state (0.511, 0.182, 0.306, 0.127) within 2%.
- K4. Scored S-bend values change by less than 2% at half step and by less than 2% from `nb` = 16 to 24; the
  straight-shear state at `s_D` changes by less than 2% from 12 x 24 to 17 x 34 directions.

## Frozen criterion (the same numbers as LOOP4, LOOP10, LOOP12)
- Straight shear at `s_D`: all four ratios within 25% of the Rogers-Moin medians (0.552, 0.160, 0.280, 0.156) and
  `uu/q^2`, `vv/q^2`, `ww/q^2` and the correlation coefficient within 15% of Tavoularis-Corrsin (0.526, 0.188, 0.287, 0.444).
- S-bend: mean absolute error over the 27 stations at most 15% for each of the four quantities, and both changes in
  `-uv/q^2` (destabilising bend, stabilising bend) reproduced in sign and within a factor 0.5 to 2.
PASS only if all of these and K1-K4 hold. Reported with the verdict, not scored: the same errors for LOOP12's factor
(3.0, 10.1, 3.0, 13.7%) side by side, the `1 - mu^2` variant, and the uniform rate. The question the test answers:
does the factor that follows from the response equation do as well as the guessed one? "Better" is claimed only if
every one of the four S-bend errors is lower; otherwise the two are reported as not separated.
No paper prediction of the sign of the change is made: the weight removes straining modes near `+-n` and the net effect
on the shear stress is not obvious on paper.
