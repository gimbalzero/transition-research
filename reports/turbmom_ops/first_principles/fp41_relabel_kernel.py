"""fp41 (building-block test, seconds): the shear-distortion pieces of the outside derivation, checked against a direct
evaluation of the exact relabelling.  Homogeneous shear U = S y (the reply's own limit (150)-(152)).

The rapid-pressure term in the equation for the Lagrangian velocity v is R_i = 2S d_i Lap^-1 d_1 u_2, evaluated at the
particle position a(x) = x + X(x), with u = v o a^-1.  For a Fourier multiplier r(k) this is
    h(x) = sum_k r(k) g(k) exp(i k.a(x)),   g(k) = < f(z) exp(-i k.(z + X(z))) >_z   (volume-preserving a).
Evaluated here by grid quadrature on a periodic box (spectrally exact for these trigonometric fields), with a single
divergence-free displacement mode X = eps (A e^{i(alpha.x + phi)} + c.c.) and a single source mode f = e^{i beta.z}.

(1) First order in eps, deterministic phase: compare with my commutator form
       dR_i(K) = 2iS X_b(alpha) beta_b [beta_i beta_1/beta^2 - K_i K_1/K^2],  K = alpha + beta,
    and, after the projector P(K), with the reply's (150) term 1, 2iS q_x X_a P_im Q_a Q_m / Q^2  (Q = beta).
(2) Second order, averaged over the phase phi (the reply's 'trajectory diffusion', local part of (110)/(151)):
       mine:  dr_i(K) = -sum_{+-alpha} D_ab(alpha) K_a K_b [K_i K_1/K^2 - Q_i Q_1/Q^2],  Q = K - alpha
       reply: dr_i(K) = +2 i S k_x sum D_ab [K_a K_b K_i/K^2 - Q_a Q_b Q_i/Q^2]   (sign moved to the right-hand side)
    with D_ab(alpha) = eps^2 A_a A_b^*,  D(-alpha) = conj."""
import numpy as np

S = 1.0
N = 24
g1 = 2 * np.pi * np.arange(N) / N
Z = np.array(np.meshgrid(g1, g1, g1, indexing="ij"))          # 3 x N x N x N


def r_sym(k, i):
    k2 = k @ k
    return 0.0 if k2 == 0 else 2 * S * k[i] * k[0] / k2


def apply(eps, A, alpha, beta, phi, i, nmax=5):
    """Exact relabelled operator applied to f = e^{i beta.z}; returns the Fourier coefficient at K = beta + m alpha."""
    ph = np.tensordot(alpha, Z, 1) + phi
    X = eps * (A[:, None, None, None] * np.exp(1j * ph) + np.conj(A)[:, None, None, None] * np.exp(-1j * ph)).real
    a = Z + X
    f = np.exp(1j * np.tensordot(beta, Z, 1))
    h = np.zeros(Z.shape[1:], complex)
    for n in range(-nmax, nmax + 1):
        k = beta + n * alpha
        gk = np.mean(f * np.exp(-1j * np.tensordot(k, a, 1)))
        h += r_sym(k, i) * gk * np.exp(1j * np.tensordot(k, a, 1))
    out = {}
    for m in (-1, 0, 1):
        K = beta + m * alpha
        out[m] = np.mean(h * np.exp(-1j * np.tensordot(K, Z, 1)))
    return out


rng = np.random.default_rng(3)
alpha = np.array([1.0, 2.0, -1.0])
beta = np.array([2.0, -1.0, 1.0])
A = rng.normal(size=3) + 1j * rng.normal(size=3)
A = A - alpha * (alpha @ A) / (alpha @ alpha)               # divergence-free displacement mode
K = alpha + beta
PK = np.eye(3) - np.outer(K, K) / (K @ K)

print("fp41 (1): first-order kernel, K = alpha + beta, coefficient of eps")
mine, exact = np.zeros(3, complex), np.zeros(3, complex)
for i in range(3):
    e1 = apply(1e-3, A, alpha, beta, 0.0, i)[1]
    e2 = apply(2e-3, A, alpha, beta, 0.0, i)[1]
    exact[i] = (8 * e1 - e2) / 6 / 1e-3                        # Richardson: only odd powers at K = alpha + beta
    mine[i] = 2j * S * (A @ beta) * (beta[i] * beta[0] / (beta @ beta) - K[i] * K[0] / (K @ K))
reply = 2j * S * beta[0] * (PK @ beta) * (A @ beta) / (beta @ beta)
print("   exact      ", np.round(exact, 6))
print("   mine       ", np.round(mine, 6), "  max diff", f"{np.abs(exact - mine).max():.1e}")
print("   P(K) exact ", np.round(PK @ exact, 6))
print("   reply (150)", np.round(reply, 6), "  max diff after projection", f"{np.abs(PK @ exact - reply).max():.1e}")

print("fp41 (2): second order, phase-averaged (trajectory diffusion), coefficient of eps^2 at K = beta")
M = 16
phis = 2 * np.pi * np.arange(M) / M
Kb = beta
Dp = np.outer(A, np.conj(A)); Dm = np.conj(Dp)
for i in range(3):
    vals = []
    for eps in (2e-3, 4e-3):
        vals.append(np.mean([apply(eps, A, alpha, beta, p, i)[0] for p in phis]) - r_sym(Kb, i))
    exact2 = (16 * vals[0] - vals[1]) / 12 / 4e-6                # Richardson in eps^2, eps^4
    mine2 = 0.0; reply2 = 0.0
    for D, al in ((Dp, alpha), (Dm, -alpha)):
        Q = Kb - al
        KK = np.real(Kb @ D @ Kb)
        mine2 += -KK * (Kb[i] * Kb[0] / (Kb @ Kb) - Q[i] * Q[0] / (Q @ Q))
        reply2 += 2j * S * Kb[0] * (KK * Kb[i] / (Kb @ Kb) - np.real(Q @ D @ Q) * Q[i] / (Q @ Q))
    mine2 *= 2 * S
    print(f"   i = {i + 1}: exact {exact2:.6f}   mine {mine2:.6f}   reply (151) {reply2:.6f}")
