# The scrambling rate from a parameter-free theory (Kaneda's LRA): frozen before computing (owner sandbox, 2026-12-13)

Screen-grade. Not a law, not a result, not scoreboard evidence. Committed before `fp13_lra_rate.py` exists.
Source: Yoshida, Ishihara & Kaneda (2003), Phys. Fluids 15, 2385, equations (16), (17), (23), (25), (27)-(29) and
figure 1, read from the paper's pages. The Kolmogorov constant `Ko = 1.72` is taken from the paper (its eq. 29),
not recomputed.

## Derivation (isotropic, inertial range)

The Lagrangian response of a mode, `G(k, tau)`, obeys eq. (23). With isotropic `Q(q) = (Ko/4 pi) eps^(2/3)
q^(-11/3)`, `Q(q, tau) = G(q, tau) Q(q)` (eq. 25) and `p = k - q`, the contraction in eq. (23) reduces to

    dG(k, tau)/d tau = -eta(k, tau) G(k, tau),
    eta = pi k^2 * integral_0^inf dq q^4 Q(q) A(q/k)/k^2 * integral_0^tau G(q, tau') d tau',
    A(x) = integral_-1^1 (1 - mu^2)^2 / (1 + x^2 - 2 x mu) d mu.

(`k . P(q) . k = k^2 (1 - mu^2)`; the azimuthal average of `P(k) q q P(k)` is `q^2 (1 - mu^2) P(k)/2`.) The
integral converges at both ends, so no sweeping divergence and no cutoff. With `G = g(xi)`,
`xi = tau eps^(1/3) k^(2/3)`:

    g'(xi) = -h(xi) g(xi),   h(xi) = (Ko/4) integral_0^inf x^(-1/3) A(x) I(xi x^(2/3)) dx,   I(z) = integral_0^z g.

## Self-check frozen in advance (tests my reading of the equations)

The computed `g` must match figure 1 of the paper, read by eye before computing: `g(1)` in [0.55, 0.68],
`g(2)` in [0.10, 0.20], `g(3)` below 0.05, monotonic. If not, my reduction is wrong and nothing below counts.

## What is derived, and the frozen comparison

Scrambling rate of an eddy of wavenumber `k`: `sigma(k) = eps^(1/3) k^(2/3) / I_inf`, with `I_inf` the integral
time of `g` (a pure number). The one-point number of LOOP7, `a = sigma q^2/(2 eps)`, then depends on which eddies
carry the anisotropy. For the simplest spectrum, an inertial range with a sharp low-wavenumber cut at `k0`
(`q^2/2 = (3/2) Ko eps^(2/3) k0^(-2/3)`), two bounding choices are fixed now:
- (i) the rate at the energy peak `k0`: `a_i = (3 Ko/2)/I_inf`;
- (ii) the rate weighted by a `k^(-7/3)` shear-stress cospectrum: `a_ii = 2 a_i`.

Statement tested: the number calibrated on straight shear in LOOP7, `a = 1.806`, lies in `[a_i/1.25, 1.25 a_ii]`.
If it does, the calibrated number is consistent with the parameter-free theory and the next step is to carry eddy
size in the model. If it does not, tying the scrambling rate to this theory's response time is wrong for the
energy-containing eddies.
Limits stated in advance: the range is wide by construction (a factor 2 between the bounds, plus 25%); real
spectra have no sharp cut; the theory's response time is an inertial-range result applied at the energy peak.
