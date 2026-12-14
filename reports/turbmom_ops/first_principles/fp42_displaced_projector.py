"""fp42 (seconds): is the LRA damping the averaged Leray projector seen through randomly displaced fluid particles?
A solenoidal perturbation f = c e^{i beta.z} (beta.c = 0) is carried by particles a = x + X(x); pressure makes the
Eulerian field solenoidal again, and the result is read back on the labels and projected (the LRA representative):
    h = P_label [ (P [f o a^-1]) o a ].
Evaluated exactly by grid quadrature (as fp41), one divergence-free displacement mode, Richardson in eps.
Predictions (mine, from the fp41 relabelling formula with r(k) = P(k)):
  first order:  P(K) h^(1) = 0 at K = alpha + beta    (the change lies along K and is removed by the label projection)
  second order, phase-averaged, at K = beta:
       h^(2) = - sum_{+-alpha} D_ab K_a K_b  P(K) Q Q^T P(K) c / Q^2,   Q = K - alpha,  D(alpha) = eps^2 A A^*,
  which is the LRA decay tensor [k.Q(q).k] P(k) p p P(k)/p^2 with q -> alpha (displacing mode) and p -> Q (source)."""
import numpy as np

N = 24
g1 = 2 * np.pi * np.arange(N) / N
Z = np.array(np.meshgrid(g1, g1, g1, indexing="ij"))


def Pm(k):
    k2 = k @ k
    return np.eye(3) - np.outer(k, k) / k2


def apply(eps, A, alpha, beta, c, phi, nmax=5):
    ph = np.tensordot(alpha, Z, 1) + phi
    X = eps * (A[:, None, None, None] * np.exp(1j * ph) + np.conj(A)[:, None, None, None] * np.exp(-1j * ph)).real
    a = Z + X
    f = c[:, None, None, None] * np.exp(1j * np.tensordot(beta, Z, 1))
    h = np.zeros((3,) + Z.shape[1:], complex)
    for n in range(-nmax, nmax + 1):
        k = beta + n * alpha
        e = np.exp(-1j * np.tensordot(k, a, 1))
        gk = np.array([np.mean(f[j] * e) for j in range(3)])
        h += (Pm(k) @ gk)[:, None, None, None] * np.exp(1j * np.tensordot(k, a, 1))
    out = {}
    for m in (0, 1):
        K = beta + m * alpha
        e = np.exp(-1j * np.tensordot(K, Z, 1))
        out[m] = Pm(K) @ np.array([np.mean(h[j] * e) for j in range(3)])
    return out


rng = np.random.default_rng(5)
alpha = np.array([1.0, -2.0, 1.0]); beta = np.array([2.0, 1.0, -1.0])
A = rng.normal(size=3) + 1j * rng.normal(size=3); A -= alpha * (alpha @ A) / (alpha @ alpha)
c = rng.normal(size=3) + 1j * rng.normal(size=3); c -= beta * (beta @ c) / (beta @ beta)

e1 = apply(1e-3, A, alpha, beta, c, 0.0)[1]; e2 = apply(2e-3, A, alpha, beta, c, 0.0)[1]
first = (8 * e1 - e2) / 6 / 1e-3
print(f"fp42 (1): first order, projected, |P(K) h1| / |c| = {np.abs(first).max() / np.abs(c).max():.1e}  (prediction 0)")

M = 16; phis = 2 * np.pi * np.arange(M) / M
vals = []
for eps in (2e-3, 4e-3):
    vals.append(np.mean([apply(eps, A, alpha, beta, c, p)[0] for p in phis], axis=0) - c)
exact2 = (16 * vals[0] - vals[1]) / 12 / 4e-6
K = beta; pred = np.zeros(3, complex)
for D, al in ((np.outer(A, np.conj(A)), alpha), (np.outer(np.conj(A), A), -alpha)):
    Q = K - al
    pred += -np.real(K @ D @ K) * (Pm(K) @ np.outer(Q, Q) @ Pm(K) @ c) / (Q @ Q)
print("fp42 (2): second order, phase-averaged, at K = beta")
print("   exact     ", np.round(exact2, 6))
print("   prediction", np.round(pred, 6), f"  max diff {np.abs(exact2 - pred).max():.1e}")
