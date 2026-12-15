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


def s1_contribs(modes, theta, qq, Gs, shear=False):
    """(a_k(q) over the S1 nodes, eta_A7) at k = e_theta, unit time weight.  shear=True (DERIV 9.9, judge finding 1):
    also b_k(q), the contribution of the shear weight of the displacement, X_1 += U'(y) tau' u_2 (the frozen 8.9 "lag"
    weight of solve.response): C_bi = G(tau) R^T_bi + delta_b1 U'(y) H(tau) R^T_2i, H(tau) = int_0^tau tau' g dtau',
    U' = 1/xi in the frame |k| = 1.  Returns (a, b, eta_A7)."""
    g = modes.g; k = (np.cos(theta), np.sin(theta)); K = modes.mode(k); Wd = np.tile(g.w, 3)
    den = np.real(np.sum(Wd * np.diag(K["R"])))
    X = (K["R"] * Wd[None, :]) @ K["P"]                       # tr(W P S1 R) = tr(S1 (R W P))
    Q, Wq = qq; a = np.empty(len(Q)); b = np.empty(len(Q)); n = g.n
    inv = np.where(g.xi > 0, 1 / np.where(g.xi > 0, g.xi, 1.0), 0.0)
    for i, (q, w) in enumerate(zip(Q, Wq)):
        C = modes.mode(q)["R"].T
        S1 = s1_operator(g.D, k, [q], np.array([w]), [C])
        a[i] = -np.real(np.sum(S1 * X.T)) / den
        if shear:
            Csh = np.zeros_like(C); Csh[0:n, :] = inv[:, None] * C[n:2 * n, :]
            b[i] = -np.real(np.sum(s1_operator(g.D, k, [q], np.array([w]), [Csh]) * X.T)) / den
    ea7 = -np.real(np.sum(Wd * np.diag(Gs @ K["R"]))) / den
    return (a, b, ea7) if shear else (a, ea7)


def solve_g(A, EA7, Q, Nt, g0=None, s=S_GRID, tol=1e-9, maxit=1000, damp=0.5, B=None):
    """Self-consistent g tables (Nt x len(s)) for the contributions A (Nt x NQ) and A7 rates EA7 (Nt).
    B (Nt x NQ, optional): shear-weight contributions, entering as B @ H_q with H_q(tau) = H(phi_q; |q| tau) / |q|^2."""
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
        if B is not None:
            Ht = _trap_cum(gt * s[None, :], s); Hq = np.empty_like(Gq)
            for i in range(len(Q)):
                Hi = (1 - f[i]) * Ht[j0[i]] + f[i] * Ht[j1[i]]
                Hq[i] = np.interp(qm[i] * s, s, Hi, right=Hi[-1]) / qm[i] ** 2
            eta = eta + B @ Hq
        new = np.exp(-_trap_cum(eta, s))
        dg = np.abs(new - gt).max(); gt = (1 - damp) * gt + damp * new
        if dg < tol:
            break
    return gt, it + 1, dg


def transfer_mem(modes, mem, theta, quad):
    """(N, Gam, K) at k = e_theta with theta_kpq from the memory table (no triad cut)."""
    k = (np.cos(theta), np.sin(theta)); n = modes.g.n; K = modes.mode(k); keep = set(modes._c)
    N = np.zeros((3 * n, 3 * n), complex); Gam = np.zeros((3 * n, 3 * n), complex)
    P, W = quad
    for p, w in zip(P, W):
        for key in set(modes._c) - keep:          # the modes of earlier nodes are not met again: free them (n80 memory)
            del modes._c[key]
        p = (p[0], p[1]); q = (k[0] - p[0], k[1] - p[1])
        th = mem.theta(k, p, q)
        for x in (p, q):
            y = (k[0] - x[0], k[1] - x[1])
            A, B = modes.mode(x), modes.mode(y)
            nz, gm = triad_ops(n, K["D"], K["P"], K["P"][None], A["D"], A["R"][None], B["D"], B["P"], B["P"][None],
                               B["R"][None], np.array([w * th]))
            N += nz; Gam += gm[0]
    return N, Gam, K


def transfer_mem2(modes, mem, memG, theta, quad):
    """(N, Gam, K) at k = e_theta with two scalar memories (DERIV_LRA_T 9.19): correlation legs m (mem), response legs
    m^G (memG).  Noise into k: theta_k = int m^G_k m_p m_q.  Damping of k in the order (x, y): theta_y, the response at
    y, = int m_k m_x m^G_y.  memG = mem gives transfer_mem (to rounding)."""
    k = (np.cos(theta), np.sin(theta)); n = modes.g.n; K = modes.mode(k); keep = set(modes._c)
    N = np.zeros((3 * n, 3 * n), complex); Gam = np.zeros((3 * n, 3 * n), complex)
    P, W = quad; tau = mem.s
    trap = lambda f: float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(tau)))
    for p, w in zip(P, W):
        for key in set(modes._c) - keep:
            del modes._c[key]
        p = (p[0], p[1]); q = (k[0] - p[0], k[1] - p[1])
        lk, lp, lq = mem.leg(k, tau), mem.leg(p, tau), mem.leg(q, tau)
        th_k = trap(memG.leg(k, tau) * lp * lq)
        th_y = {0: trap(lk * lp * memG.leg(q, tau)), 1: trap(lk * memG.leg(p, tau) * lq)}
        for i, x in enumerate((p, q)):
            y = (k[0] - x[0], k[1] - x[1])
            A, B = modes.mode(x), modes.mode(y)
            nz, gm = triad_ops(n, K["D"], K["P"], K["P"][None], A["D"], A["R"][None], B["D"], B["P"], B["P"][None],
                               B["R"][None], np.array([w]))
            N += th_k * nz; Gam += th_y[i] * gm[0]
    return N, Gam, K

