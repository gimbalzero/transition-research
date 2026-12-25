# Dragan: forms and predictions, pushed before computing

Read after `core.md`. **Core A is not new here:** [v2_size_change.md](../../v2_size_change.md) (Rafael) already says "a swirl fades as fast as its size is changed", with the rate `H = <C^T C> x time`,
`C = [ln Lambda, M_a]`, and finds a Kolmogorov constant of 2.07 (joint memory). What differs here: the rate is the size-change rate **itself** (no "variance x time"), from kinematics of the swirl's wave vector.
The sharp-cut eddy-damped rate `lambda (int_0^k p^2 E)^(1/2)` is published (Pouquet et al. 1975, recall), with `lambda` near 0.36 set by hand. A web search found no derivation of it as `sqrt(2/15)`; that is not proof there is none.

All forms give only the **fading rate mu** of a swirl, used in an eddy-damped exchange with lifetime `1/(mu_k+mu_p+mu_q)`, plus `nu k^2` from viscosity. They do not give the exchange structure in a mean flow.

- **A1, frozen neighbours:** `mu^2 = (n.S.n)^2 + sum_{p<k} (n.p)^2 n.Phi(p).n` (isotropic: `(2/15) int_0^k p^2 E`), `n = k/|k|`, `Phi` the spectrum tensor. Closed in the two-point stresses.
- **A2, changing neighbours:** the neighbours' strain fades at their own rate `mu_p`; memory time `theta` is where the variance of `ln k` reaches 1: `Var = 2 sum dsigma^2_p [theta/mu_p - (1-e^(-mu_p theta))/mu_p^2]`, `mu = 1/theta`.
- **B1, lasting separation (frozen):** `mu = <max(0, largest real part of the eigenvalues of (mean gradient + neighbours' gradient))>`, neighbours Gaussian, isotropic.

## Predictions (box turbulence first). `K` = Kolmogorov constant, measured about 1.5 to 1.7 (known beforehand)
1. **A1:** `lambda = sqrt(2/15) = 0.365`, so `K` = 1.40 to 1.43: **below measured, a miss I expect.** Counts against the program, not the form: `K(0.36)` not reproducing 1.397.
2. **A2:** slower than A1 (`Var <= sigma^2 t^2` gives longer times), so `K` lower still, 1.2 to 1.4. A value above A1 would mean an error.
3. **B1:** rotation of the neighbours undoes some stretching. I guess `lambda` = 0.4 to 0.6 and `K` = 1.5 to 1.9. Against: `K` outside 1.5 to 1.7.
4. **Weak shear:** in A1 and B1 the mean flow enters `mu` only at second order, so first-order behaviour is whatever structure `mu` sits in. In a one-time structure that fails (archive: [one or two times](../../v2_one_or_two_times.md)).
5. **Weakest point, said now:** the cut "larger swirls only, p < k" is a choice. Cutting at `c k` multiplies `K` by `c^(4/9)`: a factor 2 in `c` moves `K` by 36%.
