"""Code check for lra_t/memory.py (DERIV_LRA_T 9.8, owed item 1).  At the frozen coarse a'' state it must reproduce the
fp66 numbers (median theta ratio 5.253 on fp66's s grid), and theta must be converged in the s grid (two grids,
median relative change < 1e-3).  Prints no kappa, stress integral or production."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import get_context
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import MuField, A6Modes, subgrid_op, nu_subgrid, production_total
from lra_t.memory import MemTable, s1_contribs, solve_g, S_GRID
from lra_t.solve import s1_quadrature
from lra_t.quad import alpha_quadrature

HERE = os.path.dirname(os.path.abspath(__file__))
d = np.load(os.path.join(HERE, "states_a6", "coarse.npz")); r, mu = d["r"], d["mu"]
n, NR, NPSI, Cs, Nt = 32, 96, 8, 0.256, len(mu)
g = UniformLog(n, 0.01, 30.0); g.below = "zero"; LAM = 3000.0
nu = nu_subgrid(g, production_total(g, r, Nt), Cs); QQ = s1_quadrature(NR, NPSI, 1 / LAM, LAM)


def work(j):
    th = np.pi * j / Nt; modes = A6Modes(g, r, None); K = modes.mode((np.cos(th), np.sin(th)))
    return s1_contribs(modes, th, QQ, subgrid_op(Ops(g, th), K["P"], nu))


with get_context("fork").Pool(int(os.environ.get("NWORK", 4))) as p:
    out = p.map(work, range(Nt))
A = np.array([o[0] for o in out]); EA7 = np.array([o[1] for o in out]); mf = MuField(mu)
eta_inf = EA7 + A @ np.array([1 / mf.rate(q) for q in QQ[0]])
print("eta_inf with the exponential G (fp66: equals mu):", np.round(eta_inf, 3), " mu:", np.round(mu, 3))
grids = {"fp66 grid": np.concatenate([[0.0], np.geomspace(1e-4, 1e3, 700)]), "S_GRID": S_GRID,
         "fine grid": np.concatenate([[0.0], np.geomspace(1e-8, 1e5, 2200)])}
TH = {}
for name, s in grids.items():
    gt, its, dg = solve_g(A, EA7, QQ[0], Nt, g0=np.exp(-np.outer(mu, s)), s=s)
    mem = MemTable(gt, s); rat, ths = [], []
    for j in range(Nt):
        th = np.pi * j / Nt; k = (np.cos(th), np.sin(th))
        for p, w in zip(*alpha_quadrature(th, NPSI, NR, 1 / LAM, LAM)):
            q = (k[0] - p[0], k[1] - p[1]); t = mem.theta(k, tuple(p), q); ths.append(t)
            rat.append(t * (mf.rate(k) + mf.rate(p) + mf.rate(q)))
    TH[name] = np.array(ths); rat = np.array(rat)
    print(f"{name}: g solve {its} its (last change {dg:.1e}); half-lives {np.round(mem.half_life(), 3)}; "
          f"theta ratio median {np.median(rat):.3f}, 5-95% {np.percentile(rat, 5):.3f}-{np.percentile(rat, 95):.3f}")
for a, b in (("S_GRID", "fine grid"),):
    rel = np.abs(TH[a] / TH[b] - 1)
    print(f"theta {a} vs {b}: median rel change {np.median(rel):.1e}, max {rel.max():.1e} -> "
          f"{'PASS' if np.median(rel) < 1e-3 else 'FAIL'} (median < 1e-3)")
