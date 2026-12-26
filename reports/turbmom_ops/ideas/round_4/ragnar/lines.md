# Lines fixed before any number (Ragnar)
Made-up functions only; no flow, no mean profile, no linear flow operator.
## Check A: the cap's map by its few cut motions instead of a full-size convex solve
min over K>=1 of tr(S/K)+tr(RK), M=1/K, K = 1+V V^H, V n x p. n = 48 (one parity) and 96 (both), complex.
R: random unitary basis, energies falling smoothly from 1 to 1e-6. S = R^1/2 (1+E) R^1/2, E smooth Hermitian with
about n/8 positive directions; largest excess e = 0.05, 0.3, 1.0; two fall-offs; 2 seeds: 12 cases per n.
Certified (same rule as the archive's E0): lowest eigenvalue of R - M S M >= -1e-3 x 1e-6 x max R,
and tr[(R - M S M)(K-1)] <= 1e-3 x 1e-6 x max R x n.
PASS: at n = 48 at least 10 of 12 certified, median time <= 0.05 s on one core. SINK: median >= 0.3 s or fewer than 6
certified. Else between. Compare: 1.4 to 2 s at n about 90 in the archive, 1 core.
## Check B: how many waves per decade does a pair sum need at 1%?
R(kx,kz) made up, anisotropic, k^(-8/3)-like range with exponential tail; J(k) = int d2p (kx pz - kz px)^2/(k^2) R(p)[R(q) - R(k)] th,
q = k-p, th = 1/(k^2/3+p^2/3+q^2/3) type rate: gain and loss together, so large slow swirls cancel as in an exchange.
R known only on n x n nodes, even in asinh(k/k0), log R interpolated by cubic splines; quadrature refined apart.
Range: k from 0.3 to 50 (Re 180-like) and 0.3 to 1000 (Re 5000-like). Error: rms and largest of |J_n - J_exact| over 1% of...:
relative to rms over k of J inside each of 3 bands of k; the worst band counts.
PASS: worst band rms <= 1% with <= 7 nodes per decade in each direction, at both ranges. SINK: needs > 14. Else between.
