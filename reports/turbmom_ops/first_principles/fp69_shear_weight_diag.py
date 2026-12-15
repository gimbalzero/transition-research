"""Size of the shear weight in the response (judge 9.8 finding 1), measured before it enters any frozen prediction
(lessons.md 2026-12-15).  A diagnostic, not evidence for any law.  At the frozen coarse a'' state (R held fixed):
 - a_k(q) and b_k(q) (lra_t/memory.s1_contribs, shear=True): b is the contribution of X_1 += U'(y) tau' u_2;
 - g without and with the shear weight (solve_g with B), from the same start;
 - the share of the shear weight in eta at s -> infinity, the half-lives, and theta(with) / theta(without) over the
   alpha-quadrature triads.
Prints no kappa, stress integral, production or energy."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import get_context
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import A6Modes, subgrid_op, nu_subgrid, production_total
from lra_t.memory import MemTable, s1_contribs, solve_g, S_GRID
from lra_t.solve import s1_quadrature
from lra_t.quad import alpha_quadrature

HERE = os.path.dirname(os.path.abspath(__file__))
d = np.load(os.path.join(HERE, "states_a6", "coarse.npz")); r, mu = d["r"], d["mu"]
n, NR, NPSI, Cs, Nt = 32, 96, 8, 0.256, len(mu)
g = UniformLog(n, 0.01, 30.0); g.below = "zero"; LAM = 3000.0
nu = nu_subgrid(g, production_total(g, r, Nt), Cs); QQ = s1_quadrature(NR, NPSI, 1 / LAM, LAM)
s = S_GRID


def work(j):
    th = np.pi * j / Nt; modes = A6Modes(g, r, None); K = modes.mode((np.cos(th), np.sin(th)))
    return s1_contribs(modes, th, QQ, subgrid_op(Ops(g, th), K["P"], nu), shear=True)


with get_context("fork").Pool(int(os.environ.get("NWORK", 1))) as p:
    out = p.map(work, range(Nt))
A = np.array([o[0] for o in out]); B = np.array([o[1] for o in out]); EA7 = np.array([o[2] for o in out])
print("sum_q a_k(q) per angle:", np.round(A.sum(1), 3))
print("sum_q b_k(q) per angle:", np.round(B.sum(1), 3))
g0 = np.exp(-np.outer(mu, s))
gA, itA, dA = solve_g(A, EA7, QQ[0], Nt, g0=g0, s=s)
with np.errstate(over="ignore", invalid="ignore"):
    gB, itB, dB = solve_g(A, EA7, QQ[0], Nt, g0=gA, s=s, B=B)
print(f"g without the shear weight: {itA} its (change {dA:.1e}); with: {itB} its (change {dB:.1e}); "
      f"finite: {np.isfinite(gB).all()}; max g with: {np.nanmax(gB):.3g}; g at s_max with: {np.nanmax(gB[:, -1]):.2e}")
mA, mB = MemTable(gA, s), MemTable(gB, s)
print("half-life without:", np.round(mA.half_life(), 3))
print("half-life with:   ", np.round(mB.half_life(), 3))
# shares in eta(inf) with the with-shear g
Gt = np.sum(0.5 * (gB[:, 1:] + gB[:, :-1]) * np.diff(s), 1); Ht = np.sum(0.5 * (gB[:, 1:] * s[1:] + gB[:, :-1] * s[:-1]) * np.diff(s), 1)
Qa = np.array(QQ[0]); qm = np.hypot(*Qa.T); qa = np.arctan2(Qa[:, 1], Qa[:, 0]) % np.pi
Gq = np.array([mB.ang(Gt[:, None], a_)[0] for a_ in qa]) / qm; Hq = np.array([mB.ang(Ht[:, None], a_)[0] for a_ in qa]) / qm ** 2
ea, eb = A @ Gq, B @ Hq
print("eta(inf) parts, with-shear g: A7", np.round(EA7, 3), " S1", np.round(ea, 3), " shear weight", np.round(eb, 3))
rat = []
for j in range(Nt):
    th = np.pi * j / Nt; k = (np.cos(th), np.sin(th))
    for p_, w in zip(*alpha_quadrature(th, NPSI, NR, 1 / LAM, LAM)):
        q = (k[0] - p_[0], k[1] - p_[1]); rat.append(mB.theta(k, tuple(p_), q) / mA.theta(k, tuple(p_), q))
rat = np.array(rat)
print(f"theta(with) / theta(without) over {len(rat)} triads: median {np.nanmedian(rat):.3f}, "
      f"5-95% {np.nanpercentile(rat, 5):.3f}-{np.nanpercentile(rat, 95):.3f}")
