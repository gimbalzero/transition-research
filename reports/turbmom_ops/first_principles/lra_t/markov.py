"""Rival (a''): the Markovianised wall-grid LRA (DERIV_LRA_T section 9, assumption A6).
Every mode m has a scalar memory g_m(tau) = exp(-mu_m tau), with mu_m = |m| mu(phi_m) by similarity (A6, with the
exponential form of 9.3 at tau -> infinity). The one-time equation is then of Lyapunov form
    (L + Gam) R + R (L + Gam)^+ + N + N^+ = 0,
    Gam = sum_triads theta_kpq Gam(R_p, P_q),   N = sum_triads theta_kpq N(R_p, R_q),
    theta_kpq = 1 / (mu_k + mu_p + mu_q),
with triad_ops at one lag (Q = R, G = P).  The rates come from the closure's own response equation (S1, 8.5):
    mu_k = -Re tr(W P S1[R_q / mu_q] R_k) / tr(W R_k),
solved jointly with R.  Every mode is projected onto the dealiased solenoidal space (fp61)."""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov
from .grid import HalfLine
from .ops import Ops
from .field import Field
from .transfer import triad_ops, dmats
from .assemble import smooth_projector
from .quad import alpha_quadrature
from .response import s1_operator
from .solve import sol_basis_smooth, s1_quadrature


class MuField:
    """mu(phi) from its values at theta_j = pi j / Nt (period pi), trigonometric interpolation on the full circle."""
    def __init__(self, mu):
        self.mu = np.asarray(mu, float); self.Nt = len(self.mu)
        self.f = np.concatenate([self.mu, self.mu])

    def __call__(self, phi):
        M = 2 * self.Nt; th = 2 * np.pi * np.arange(M) / M; d = phi - th
        s = np.abs(np.sin(d / 2)) < 1e-13
        if s.any():
            return float(self.f[np.argmax(s)])
        w = np.sin(M * d / 2) / (M * np.tan(d / 2))
        return float(w @ self.f)

    def rate(self, m):
        return np.hypot(*m) * self(np.arctan2(m[1], m[0]) % (2 * np.pi))


class A6Modes:
    def __init__(self, g, r, M):
        self.g, self.M = g, M
        self.F = Field(g, None, r, np.zeros((len(r), 1, 1, 1)))
        self._c = {}

    def mode(self, m):
        key = (round(m[0], 13), round(m[1], 13))
        if key not in self._c:
            P = smooth_projector(self.g, m, self.M, weighted=True)
            R = P @ self.F.R(m) @ P.conj().T
            self._c[key] = dict(P=P, R=0.5 * (R + R.conj().T), D=dmats(self.g.D, m))
        return self._c[key]


def transfer_a6(modes, mu, theta, quad, lam=None, a=1.0):
    """(N, Gam, K) at k = e_theta: N the noise (3n x 3n, add N + N^+), Gam the damping operator.
    lam: frame-invariant triad cut, keep a triad only if max(|k|,|p|,|q|) / min(|k|,|p|,|q|) <= lam.  A cut on |p|
    alone (the alpha range) is not the same set of triads in the three frames of a triad: the frame of q keeps sweeping
    triads with |p| below the range, whose loss (in the frame of p) is cut, and the closure creates energy
    (NOTES 2026-12-14)."""
    k = (a * np.cos(theta), a * np.sin(theta)); n = modes.g.n          # a != 1: test of similarity covariance only
    K = modes.mode(k); mk = mu.rate(k)
    N = np.zeros((3 * n, 3 * n), complex); Gam = np.zeros((3 * n, 3 * n), complex)
    P, W = quad
    P = [(a * x[0], a * x[1]) for x in P]; W = np.asarray(W) * a * a
    for p, w in zip(P, W):
        q = (k[0] - p[0], k[1] - p[1])
        if lam is not None:
            ms = (a, np.hypot(*p), np.hypot(*q))
            if max(ms) / min(ms) > lam:
                continue
        th = 1.0 / (mk + mu.rate(p) + mu.rate(q))
        for x in ((p[0], p[1]), q):
            y = (k[0] - x[0], k[1] - x[1])
            A, B = modes.mode(x), modes.mode(y)
            nz, gm = triad_ops(n, K["D"], K["P"], K["P"][None], A["D"], A["R"][None], B["D"], B["P"], B["P"][None],
                               B["R"][None], np.array([w * th]))
            N += nz; Gam += gm[0]
    return N, Gam, K


def s1_rate(modes, mu, theta, qq):
    """eta_k = -Re tr(W P_k S1[R_q / mu_q] R_k) / tr(W R_k) at k = e_theta (A6, tau -> infinity)."""
    g = modes.g; k = (np.cos(theta), np.sin(theta)); K = modes.mode(k)
    Q, Wq = qq
    Cs = [modes.mode(q)["R"].T for q in Q]
    wq = np.array([w / mu.rate(q) for q, w in zip(Q, Wq)])
    S1 = K["P"] @ s1_operator(g.D, k, Q, wq, Cs)
    Wd = np.tile(g.w, 3)
    return -np.real(np.sum(Wd * np.diag(S1 @ K["R"]))) / np.real(np.sum(Wd * np.diag(K["R"])))


def solve_lyap(ops, S, Sl, N, Gam):
    """R = S X S^+ with B X + X B^+ = -(Sl (N + N^+) Sl^+), B = Sl (L + Gam) S; also max Re eig(B)."""
    B = Sl @ (ops.L + Gam) @ S
    F = Sl @ (N + N.conj().T) @ Sl.conj().T
    F = 0.5 * (F + F.conj().T)
    X = solve_continuous_lyapunov(B, -F)
    X = 0.5 * (X + X.conj().T)
    return S @ X @ S.conj().T, np.linalg.eigvals(B).real.max()


def production_total(g, rs, Nt):
    """P_tot = int dphi int dxi p(xi) over the full circle (conjugate symmetry: 2 pi / Nt times the sum over [0, pi)),
    p the diagonal of L R + R L^+ summed over components: by similarity the production at height y is P_tot / y, and
    with no transport divergence (similarity) the dissipation is the same."""
    W = np.tile(g.w, 3); tot = 0.0
    for j, R in enumerate(rs):
        ops = Ops(g, np.pi * j / Nt)
        tot += np.real(np.sum(W * np.diag(ops.L @ R + R @ ops.L.conj().T)))
    return 2 * np.pi / Nt * tot


def subgrid_op(ops, P, nu):
    """A7 [ASSUMPTION]: the scales beyond the table (|m| y > xi_max) are an isotropic inertial range; their effect on a
    resolved mode is the distant-interaction eddy viscosity in conservative form,
    Gam_sub = P [D nu D - nu |k|^2] (each velocity component), nu(y) = C_s eps(y)^{1/3} K_c(y)^{-4/3}."""
    g = ops.g; n = g.n; D = g.D
    A = D @ (nu[:, None] * D) - np.diag(nu)          # |k| = 1
    return P @ np.kron(np.eye(3), A) @ P


def nu_subgrid(g, Ptot, Cs):
    """nu(y) = Cs (P_tot / y)^{1/3} (y / xi_max)^{4/3} = Cs P_tot^{1/3} xi_max^{-4/3} y (k = 1 frame, y = xi)."""
    return Cs * max(Ptot, 0.0) ** (1 / 3) * g.xi_max ** (-4 / 3) * g.xi


def sbp4_pair(n, h):
    """4th-order diagonal-norm SBP first derivative (interior 4th, boundary 2nd order) and its norm on a uniform grid
    of spacing h (Mattsson & Nordstrom 2004; H boundary weights 17/48, 59/48, 43/48, 49/48).  fp82 checks the SBP
    identity H D + (H D)^T = diag(-1, 0..0, 1) and the consistency of the operator below."""
    D = np.zeros((n, n))
    for i in range(n):
        for k, c in zip((-2, -1, 1, 2), (1 / 12, -2 / 3, 2 / 3, -1 / 12)):
            if 0 <= i + k < n:
                D[i, i + k] = c
    B = np.array([[-24 / 17, 59 / 34, -4 / 17, -3 / 34, 0, 0], [-1 / 2, 0, 1 / 2, 0, 0, 0],
                  [4 / 43, -59 / 86, 0, 59 / 86, -4 / 43, 0], [3 / 98, 0, -59 / 98, 0, 32 / 49, -4 / 49]])
    D[:4] = 0; D[:4, :6] = B; D[-4:] = 0; D[-4:, -6:] = -B[::-1, ::-1]
    Hd = np.ones(n); Hd[:4] = [17 / 48, 59 / 48, 43 / 48, 49 / 48]; Hd[-4:] = Hd[:4][::-1]
    return D / h, Hd * h


def subgrid_op_sbp4(ops, P, nu):
    """A7 with the zero-flux boundary choice (DERIV_LRA_T 9.12 step 5'): P [-Wd^-1 Dxi^T Wd nu Dxi - nu] P per
    component, Dxi = (1/xi) D_s^SBP4, Wd = H xi; nu f' = 0 imposed weakly at both window ends.  UniformLog only."""
    g = ops.g
    Ds, Hd = sbp4_pair(g.n, g.h); Dxi = Ds / g.xi[:, None]; Wd = Hd * g.xi
    A = -(Dxi.T * Wd[None, :]) @ (nu[:, None] * Dxi) / Wd[:, None] - np.diag(nu)
    return P @ np.kron(np.eye(3), A) @ P
