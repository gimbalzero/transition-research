"""The one-time triad sum on a tau quadrature with general legs (DERIV_LRA_T 9.22.6 item 2).  The same sums as
fp89_a6pp_gate.rates(kind "op"/"sn"), copied; returns the per-lag damping operators as well, for the cross-form solve.
legs(m, X): (G, Q) arrays over the tau nodes for the mode m with mode dict X (P, R).  Returns (N, Gam, Gk, Qk):
N the noise (add N + N^+), Gam[t] the weighted damping operators (damp = sum_t Gam[t] Q_k(t)^+), and k's own legs."""
import numpy as np
from .transfer import triad_ops


def transfer_tau(modes, legs, k, quad, WQ):
    n = modes.g.n; K = modes.mode(k); keep = set(modes._c)
    Gk, Qk = legs(k, K)
    N = np.zeros((3 * n, 3 * n), complex); Gam = np.zeros((len(WQ), 3 * n, 3 * n), complex)
    for p, w in zip(*quad):
        p = (p[0], p[1]); q = (k[0] - p[0], k[1] - p[1]); L = {}
        for x in (p, q):
            L[x] = legs(x, modes.mode(x))
        for x, y in ((p, q), (q, p)):
            A, B = modes.mode(x), modes.mode(y)
            nz, gm = triad_ops(n, K["D"], K["P"], Gk, A["D"], L[x][1], B["D"], B["P"], L[y][0], L[y][1], w * WQ)
            N += nz; Gam += gm
        for key in set(modes._c) - keep:
            del modes._c[key]
    return N, Gam, Gk, Qk


def damp_from(Gam, Qk):
    """damp = sum_t Gam_t Q_k(t)^+ (fp89's Dm)."""
    return np.einsum("tab,tcb->ac", Gam, Qk.conj())


def tau_nodes(ntau, tlo, tmax):
    """fp89's tau quadrature: Gauss-Legendre in ln tau on [tlo, tmax]; (TQ, WQ) with d tau = tau d ln tau."""
    u, wu = np.polynomial.legendre.leggauss(ntau); a_, b_ = np.log(tlo), np.log(tmax)
    TQ = np.exp(0.5 * (b_ - a_) * u + 0.5 * (b_ + a_)); WQ = 0.5 * (b_ - a_) * wu * TQ
    return TQ, WQ
