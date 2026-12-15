"""Assumption test of A6' (DERIV_LRA_T 9.6), after the frozen coarse pass gave kappa = 1.47.  A diagnostic, not evidence
for any law.  At the frozen coarse fixed point (R and mu held fixed) it solves the scalar response of 9.3 without the
exponential shortcut:
    dg_m/dtau = -eta_m(tau) g_m,   eta_k(tau) = eta_A7,k + sum_q a_k(q) G_q(tau),   G_q(tau) = int_0^tau g_q,
where a_k(q) is the S1 contribution of background mode q with unit time weight (so that the code's eta_k at
tau -> infinity is eta_A7 + sum_q a_k(q) / mu_q), and g_m(tau) = g(phi_m; |m| tau) by similarity.  It then compares the
triad memory theta_kpq = int g_k g_p g_q dtau with the exponential value 1 / (mu_k + mu_p + mu_q) used in the frozen run,
over the triads of the alpha quadrature, weighted by their share of the noise.
Ledger assumption tested: A6' (exponential memory at the asymptotic rate)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import MuField, A6Modes, subgrid_op, nu_subgrid, production_total
from lra_t.response import s1_operator
from lra_t.solve import s1_quadrature
from lra_t.quad import alpha_quadrature

HERE = os.path.dirname(os.path.abspath(__file__))
d = np.load(os.path.join(HERE, "states_a6", "coarse.npz")); r, mu = d["r"], d["mu"]
n, NR, NPSI, Cs, Nt = 32, 96, 8, 0.256, len(mu)
g = UniformLog(n, 0.01, 30.0); g.below = "zero"; LAM = 3000.0; Wd = np.tile(g.w, 3)
modes = A6Modes(g, r, None); mf = MuField(mu)
nu = nu_subgrid(g, production_total(g, r, Nt), Cs)

# per-angle S1 contributions a_k(q) with unit weight, and the A7 rate
ths = np.pi * np.arange(Nt) / Nt
Q, WQ = s1_quadrature(NR, NPSI, 1 / LAM, LAM)
A, EA7 = [], []
for th in ths:
    k = (np.cos(th), np.sin(th)); K = modes.mode(k); den = np.real(np.sum(Wd * np.diag(K["R"])))
    a = []
    for q, w in zip(Q, WQ):
        S1 = K["P"] @ s1_operator(g.D, k, [q], np.array([w]), [modes.mode(q)["R"].T])
        a.append(-np.real(np.sum(Wd * np.diag(S1 @ K["R"]))) / den)
    A.append(np.array(a))
    Gs = subgrid_op(Ops(g, th), K["P"], nu)
    EA7.append(-np.real(np.sum(Wd * np.diag(Gs @ K["R"]))) / den)
A, EA7 = np.array(A), np.array(EA7)
qmag = np.hypot(*np.array(Q).T); qang = np.arctan2(np.array(Q)[:, 1], np.array(Q)[:, 0]) % np.pi
eta_inf = EA7 + np.array([np.sum(A[j] / np.array([mf.rate(q) for q in Q])) for j in range(Nt)])
print("table mu (frozen fixed point):", np.round(mu, 3))
print("eta_inf from the exponential G (should equal mu):", np.round(eta_inf, 3))
print("A7 share of eta_inf:", np.round(EA7 / eta_inf, 3))

# self-consistent g(phi_j; s) on a log grid in s = |m| tau (unit |m|), iterated
s = np.concatenate([[0.0], np.geomspace(1e-4, 1e3, 700)])


def interp_ang(tab, ang):
    """periodic linear interpolation in angle (period pi) of tab[j, ...] at angles ang."""
    x = ang / (np.pi / Nt); j0 = np.floor(x).astype(int) % Nt; f = x - np.floor(x)
    return (1 - f)[:, None] * tab[j0] + f[:, None] * tab[(j0 + 1) % Nt]


gtab = np.exp(-mu[:, None] * s[None, :])
for it in range(200):
    Gtab = np.concatenate([np.zeros((Nt, 1)), np.cumsum(0.5 * (gtab[:, 1:] + gtab[:, :-1]) * np.diff(s), 1)], 1)
    Gq_unit = interp_ang(Gtab, qang)                                   # G(phi_q; s) for |q| = 1
    new = np.empty_like(gtab)
    for j in range(Nt):
        # G_q(tau) = (1/|q|) G_unit(phi_q; |q| tau); here tau = s (frame |k| = 1)
        Gq = np.array([np.interp(qmag[i] * s, s, Gq_unit[i], right=Gq_unit[i][-1]) / qmag[i] for i in range(len(Q))])
        eta = EA7[j] + A[j] @ Gq
        new[j] = np.exp(-np.concatenate([[0.0], np.cumsum(0.5 * (eta[1:] + eta[:-1]) * np.diff(s))]))
    dg = np.abs(new - gtab).max(); gtab = 0.5 * gtab + 0.5 * new
    if dg < 1e-8:
        break
print(f"self-consistent response: {it + 1} iterations, last change {dg:.1e}")
for j in range(Nt):
    half = s[np.argmin(np.abs(gtab[j] - 0.5))]
    print(f"  phi {ths[j]:.3f}: g at s = 0.1, 0.3, 1, 3: {np.round(np.interp([0.1, 0.3, 1, 3], s, gtab[j]), 3)}"
          f"   exp: {np.round(np.exp(-mu[j] * np.array([0.1, 0.3, 1, 3])), 3)}   half-life {half:.3f} vs {np.log(2) / mu[j]:.3f}")

# triad memory ratio over the alpha quadrature, weighted by |w| (a proxy of each triad's share)
num = den = 0.0; ratios = []
for j, th in enumerate(ths):
    k = (np.cos(th), np.sin(th)); P, W = alpha_quadrature(th, NPSI, NR, 1 / LAM, LAM)
    for p, w in zip(P, W):
        q = (k[0] - p[0], k[1] - p[1]); legs = [k, tuple(p), q]
        gg = np.ones_like(s)
        for m in legs:
            a_ = np.hypot(*m); ph = np.arctan2(m[1], m[0]) % np.pi
            gg = gg * np.interp(a_ * s, s, interp_ang(gtab, np.array([ph]))[0], right=0.0)
        th_true = np.sum(0.5 * (gg[1:] + gg[:-1]) * np.diff(s))
        th_exp = 1.0 / sum(mf.rate(m) for m in legs)
        ratios.append(th_true / th_exp); num += abs(w) * th_true; den += abs(w) * th_exp
ratios = np.array(ratios)
print(f"theta_true / theta_exp over {len(ratios)} triads: median {np.median(ratios):.3f}, "
      f"5-95% {np.percentile(ratios, 5):.3f}-{np.percentile(ratios, 95):.3f}, weighted mean {num / den:.3f}")
