"""Rival (a'''): the A6 closure with the closure's own memory (DERIV_LRA_T 9.8).  A6' is removed.
In the frame |k| = 1, g_m(tau) = g(phi_m; |m| tau) and G(phi; s) = int_0^s g:
    dg(phi_k; s)/ds = -eta(phi_k; s) g,   eta(phi_k; s) = eta_A7(phi_k) + sum_q a_k(q) G(phi_q; |q| s) / |q|,
    a_k(q) = -w_q Re tr(W P_k S1[R_q] R_k) / tr(W R_k)   (unit time weight),
    theta_kpq = int_0^inf g(phi_k; tau) g(phi_p; |p| tau) g(phi_q; |q| tau) dtau.
The tables hold g at the angles pi j / Nt (period pi), interpolated linearly in angle (which keeps g > 0) and in s."""
import numpy as np
from .transfer import triad_ops
from .response import s1_operator

S_GRID = np.concatenate([[0.0], np.geomspace(1e-7, 1e4, 1100)])


def _trap_cum(y, s):
    return np.concatenate([np.zeros(y.shape[:-1] + (1,)), np.cumsum(0.5 * (y[..., 1:] + y[..., :-1]) * np.diff(s), -1)], -1)


class MemTable:
    def __init__(self, gtab, s=S_GRID):
        self.g = np.asarray(gtab, float); self.s = s; self.Nt = len(self.g)

    def ang(self, tab, phi):
        """linear periodic interpolation (period pi) of tab[j, :] at one angle phi."""
        x = (phi % np.pi) / (np.pi / self.Nt); j0 = int(np.floor(x)) % self.Nt; f = x - np.floor(x)
        return (1 - f) * tab[j0] + f * tab[(j0 + 1) % self.Nt]

    def leg(self, m, tau):
        a = np.hypot(*m)
        return np.interp(a * tau, self.s, self.ang(self.g, np.arctan2(m[1], m[0])), right=0.0)

    def theta(self, k, p, q):
        tau = self.s; gg = self.leg(k, tau) * self.leg(p, tau) * self.leg(q, tau)
        return float(np.sum(0.5 * (gg[1:] + gg[:-1]) * np.diff(tau)))

    def half_life(self):
        return np.array([self.s[np.argmin(np.abs(row - 0.5))] for row in self.g])


def s1_contribs(modes, theta, qq, Gs):
    """(a_k(q) over the S1 nodes, eta_A7) at k = e_theta, unit time weight."""
    g = modes.g; k = (np.cos(theta), np.sin(theta)); K = modes.mode(k); Wd = np.tile(g.w, 3)
    den = np.real(np.sum(Wd * np.diag(K["R"])))
    X = (K["R"] * Wd[None, :]) @ K["P"]                       # tr(W P S1 R) = tr(S1 (R W P))
    Q, Wq = qq; a = np.empty(len(Q))
    for i, (q, w) in enumerate(zip(Q, Wq)):
        S1 = s1_operator(g.D, k, [q], np.array([w]), [modes.mode(q)["R"].T])
        a[i] = -np.real(np.sum(S1 * X.T)) / den
    ea7 = -np.real(np.sum(Wd * np.diag(Gs @ K["R"]))) / den
    return a, ea7


def solve_g(A, EA7, Q, Nt, g0=None, s=S_GRID, tol=1e-9, maxit=1000, damp=0.5):
    """Self-consistent g tables (Nt x len(s)) for the contributions A (Nt x NQ) and A7 rates EA7 (Nt)."""
    Q = np.asarray(Q); qm = np.hypot(Q[:, 0], Q[:, 1]); qa = np.arctan2(Q[:, 1], Q[:, 0]) % np.pi
    x = qa / (np.pi / Nt); j0 = np.floor(x).astype(int) % Nt; f = x - np.floor(x); j1 = (j0 + 1) % Nt
    gt = np.exp(-np.outer(np.maximum(EA7 + A.sum(1), 1e-3), s)) if g0 is None else np.array(g0)
    for it in range(maxit):
        Gt = _trap_cum(gt, s)
        Gq = np.empty((len(Q), len(s)))
        for i in range(len(Q)):
            Gi = (1 - f[i]) * Gt[j0[i]] + f[i] * Gt[j1[i]]
            Gq[i] = np.interp(qm[i] * s, s, Gi, right=Gi[-1]) / qm[i]
        eta = EA7[:, None] + A @ Gq
        new = np.exp(-_trap_cum(eta, s))
        dg = np.abs(new - gt).max(); gt = (1 - damp) * gt + damp * new
        if dg < tol:
            break
    return gt, it + 1, dg


def transfer_mem(modes, mem, theta, quad):
    """(N, Gam, K) at k = e_theta with theta_kpq from the memory table (no triad cut)."""
    k = (np.cos(theta), np.sin(theta)); n = modes.g.n; K = modes.mode(k)
    N = np.zeros((3 * n, 3 * n), complex); Gam = np.zeros((3 * n, 3 * n), complex)
    P, W = quad
    for p, w in zip(P, W):
        p = (p[0], p[1]); q = (k[0] - p[0], k[1] - p[1])
        th = mem.theta(k, p, q)
        for x in (p, q):
            y = (k[0] - x[0], k[1] - x[1])
            A, B = modes.mode(x), modes.mode(y)
            nz, gm = triad_ops(n, K["D"], K["P"], K["P"][None], A["D"], A["R"][None], B["D"], B["P"], B["P"][None],
                               B["R"][None], np.array([w * th]))
            N += nz; Gam += gm[0]
    return N, Gam, K
