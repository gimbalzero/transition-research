"""Numerical check of the angle interpolation of g (DERIV 9.9 F5): g tables at Nt angles (the solver's) against 2 Nt
angles, both computed from the same R (A6Modes interpolates R in angle as everywhere else).  Quantity: median and 95th
percentile of |theta_2Nt / theta_Nt - 1| over the alpha-quadrature triads; threshold 2% (median).  Also prints the A7
share of eta(infinity) per angle (F5, A7' bound, threshold 1%).  args: state.npz n xi_min.  Prints no kappa, stress
integral, production or energy."""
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
A_ = sys.argv[1:] or [os.path.join(HERE, "states_a6", "smoke_a3_coarse.npz"), "32", "0.01"]   # default: the a''' coarse smoke
st, n, xmin = A_[0], int(A_[1]), float(A_[2])
r = np.load(st)["r"]; Nt = r.shape[0]; NR, NPSI, Cs = 96, 8, 0.256
g = UniformLog(n, xmin, 30.0); g.below = "zero"; LAM = 30.0 / xmin
nu = nu_subgrid(g, production_total(g, r, Nt), Cs); QQ = s1_quadrature(NR, NPSI, 1 / LAM, LAM)


def work(args):
    th, M = args; modes = A6Modes(g, r, None); K = modes.mode((np.cos(th), np.sin(th)))
    return s1_contribs(modes, th, QQ, subgrid_op(Ops(g, th), K["P"], nu), shear=True)


tabs = {}
for M in (Nt, 2 * Nt):
    with get_context("fork").Pool(int(os.environ.get("NWORK", 1))) as p:
        out = p.map(work, [(np.pi * j / M, M) for j in range(M)])
    A, B, E = (np.array([o[i] for o in out]) for i in range(3))
    gt, its, dg = solve_g(A, E, QQ[0], M, B=B)
    tabs[M] = MemTable(gt)
    if M == Nt:
        Gi = np.sum(0.5 * (gt[:, 1:] + gt[:, :-1]) * np.diff(S_GRID), 1); Hi = np.sum(0.5 * (gt[:, 1:] * S_GRID[1:] + gt[:, :-1] * S_GRID[:-1]) * np.diff(S_GRID), 1)
        Q = np.array(QQ[0]); qm = np.hypot(*Q.T); qa = np.arctan2(Q[:, 1], Q[:, 0]) % np.pi
        Gq = np.array([tabs[M].ang(Gi[:, None], a)[0] for a in qa]) / qm; Hq = np.array([tabs[M].ang(Hi[:, None], a)[0] for a in qa]) / qm ** 2
        share = E / (E + A @ Gq + B @ Hq)
        print(f"{os.path.basename(st)}: g solve {its} its (change {dg:.1e}); A7 share of eta(inf) per angle {np.round(share, 4)} "
              f"-> {'within 1%' if share.max() <= 0.01 else 'ABOVE 1%'}")
rel = []
for j in range(Nt):
    th = np.pi * j / Nt; k = (np.cos(th), np.sin(th))
    for p_, w in zip(*alpha_quadrature(th, NPSI, NR, 1 / LAM, LAM)):
        q = (k[0] - p_[0], k[1] - p_[1]); rel.append(abs(tabs[2 * Nt].theta(k, tuple(p_), q) / tabs[Nt].theta(k, tuple(p_), q) - 1))
rel = np.array(rel)
print(f"theta, g tables at {2 * Nt} vs {Nt} angles: median rel change {np.median(rel):.2e}, 95% {np.percentile(rel, 95):.2e} "
      f"-> {'within 2%' if np.median(rel) <= 0.02 else 'ABOVE 2%'}")
