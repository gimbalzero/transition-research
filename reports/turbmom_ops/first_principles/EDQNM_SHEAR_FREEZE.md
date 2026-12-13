# Freeze: homogeneous shear from a renormalised two-point closure with no adjustable constant (owner sandbox, screen-grade)

Written and pushed before any code for it exists. Prior art (`PRIORART_LRA_shear.md`): no Lagrangian renormalised
closure has been carried into the energy-containing range of homogeneous shear and compared with DNS; EDQNM has
(Mons, Cambon & Sagaut 2016), with a calibrated eddy-damping constant. Novelty N2 (medium confidence).

## Why this test
Every exact route in `NOTES.md` ends at one unknown: the nonlinear (triadic) transfer between scales. The linear model
with white forcing failed because the transfer is not white. A renormalised closure computes the transfer from the
spectrum itself. If it gets the energy-containing statistics of the simplest shear flow right with nothing tuned, the
transfer is computable; if not, the assumption that breaks is named below.

## The equations
Fluctuations in uniform shear `U = S y`, on a Fourier lattice that moves with the mean flow (Rogallo), box 2 pi,
`N` points per direction, spherical truncation. Exact second-moment equation for `Q_ij(k) = <u_i(k) u_j(k)*>`:
`dQ_ij/dt = L_im Q_mj + Q_im L_jm - 2 nu k^2 Q_ij + T_ij + T_ji*`, with `L_im = -S d_m2 (d_i1 - 2 k_i k_1 / k^2)`
(production and rapid pressure, exact), and `T_ij(k) = <N_i(k) u_j(k)*>` the nonlinear transfer, which contains the
third moment `<u(p) u(q) u(-k)>`.

Closure (the content being tested):
- C1 quasi-normal: in the third-moment equation the fourth moment is replaced by its Gaussian value (products of `Q`).
- C2 Markovian eddy damping: the third moment relaxes at `eta(k) + eta(p) + eta(q)`, with
  `eta(k) = nu k^2 + lam (int_0^k p^2 E(p) dp)^(1/2)`, `E` the shell-averaged energy spectrum. The mean shear is
  left out of the third-moment relaxation.
- C3 the one constant `lam` is fixed by the Kolmogorov constant of the Lagrangian renormalised approximation,
  `K_o = 1.72` (Kaneda 1986; reproduced by line D, LOOPD1), through the isotropic version of the same closure
  (stage 1). No shear data enter it.
The resulting transfer is the standard EDQNM transfer, evaluated here without isotropy assumptions, as a sum over all
lattice triads (convolutions done with FFTs; the damping factor written as an exponential sum).

## Case and inputs
Rogers & Moin (1987) run C128U (`data/homogeneous_shear_rogers_moin1987/hom23uU.dat`). Inputs from its St = 0 row
only: isotropic start with `S q^2/eps = 4.73` and `Re_lambda = 29.8`; spectrum shape `E ~ k^4 exp(-2 (k/kp)^2)`
(a choice, disclosed), `kp = 4`. Base lattice `N = 32`.

## Scored (values of rows St 8 to 14 averaged; these rows have been seen, so the test is constant-free but not blind)
Measured averages over St 8, 10, 12, 14 against the model's: `b12` within 15%; `b11` and `b22` within 20%; `b33`
within 30%; `P/eps` within 15%; `S q^2/eps` within 20%. **PASS only if all six hold** and the self-checks pass.

## Self-checks (each must pass, else FAIL)
1. Stage 1, isotropic one-dimensional EDQNM: the computed relation `K_o(lam)` scales as `lam^(2/3)`, and gives
   `K_o` within 10% of 1.4 at `lam = 0.36` (Andre & Lesieur 1977, from memory, unverified).
2. The three-dimensional transfer conserves energy: `|sum_k T_ii| / sum_k |T_ii| < 1e-8`.
3. For an isotropic spectrum the shell-averaged three-dimensional transfer agrees with the one-dimensional EDQNM
   kernel within 5% for shells `k >= 3` where `|T| > 5%` of its maximum.
4. Rapid limit: with the transfer and viscosity switched off, `d b12 / d(St)` at St = 0 equals `-2/15` within 1%.
5. Convergence: `N = 32` against `N = 40` and the time step halved: all six scored quantities within 2%; the damping
   factor's exponential sum against one with twice the nodes within 0.5%.

## What has been seen
The C128U rows (St 0 to 16) above; Tavoularis-Corrsin and Tavoularis-Karnik stress fractions were used by earlier
sandbox loops. Nothing from this closure has been computed.
