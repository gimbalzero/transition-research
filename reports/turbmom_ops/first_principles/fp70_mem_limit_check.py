"""Code check (judge 9.8 finding 6): lra_t/memory.transfer_mem with g = exp(-mu(phi) s) must reproduce
lra_t/markov.transfer_a6 (theta = 1 / sum mu) at the frozen coarse a'' state, up to the angle interpolation (linear
in g here, trigonometric in mu there) and the s grid.  Reports, per angle, the relative difference of the noise N and
of the damping Gam, and the net transfer over the noise (T/noise) with each, which tests that the memory-weighted
transfer conserves energy as the a'' one does (fp64).  Prints no kappa, stress integral, production or energy."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import get_context
from lra_t.grid import UniformLog
from lra_t.markov import MuField, A6Modes, transfer_a6
from lra_t.memory import MemTable, transfer_mem, S_GRID
from lra_t.quad import alpha_quadrature

HERE = os.path.dirname(os.path.abspath(__file__))
d = np.load(os.path.join(HERE, "states_a6", "coarse.npz")); r, mu = d["r"], d["mu"]
n, NR, NPSI, Nt = 32, 96, 8, len(mu)
g = UniformLog(n, 0.01, 30.0); g.below = "zero"; LAM = 3000.0; Wd = np.tile(g.w, 3)
NTI = 1


def work(j):
    th = np.pi * j / Nt; modes = A6Modes(g, r, None); quad = alpha_quadrature(th, NPSI, NR, 1 / LAM, LAM)
    mf = MuField(mu)
    ang = np.pi * np.arange(Nt * NTI) / (Nt * NTI)
    mem = MemTable(np.exp(-np.outer([mf(a) for a in ang], S_GRID)))
    N1, G1, K = transfer_a6(modes, mf, th, quad, lam=None); N2, G2, _ = transfer_mem(modes, mem, th, quad)
    R = K["R"]
    t = lambda N, G: np.real(np.sum(Wd * np.diag(N + N.conj().T + G @ R + R @ G.conj().T)))
    z = lambda N: np.real(np.sum(Wd * np.diag(N + N.conj().T)))
    return (np.abs(N2 - N1).max() / np.abs(N1).max(), np.abs(G2 - G1).max() / np.abs(G1).max(),
            t(N1, G1), z(N1), t(N2, G2), z(N2))


for NTI in (1, 4):          # angle-table refinement of the exp tables (1: the solver's own tables)
    with get_context("fork").Pool(int(os.environ.get("NWORK", 1))) as p:
        out = p.map(work, range(Nt))
    print(f"angle tables: {Nt * NTI} (refinement {NTI})")
    for j, o in enumerate(out):
        print(f"phi {np.pi * j / Nt:.3f}: rel diff N {o[0]:.2e}  Gam {o[1]:.2e}")
    print(f"T/noise: a'' transfer {sum(o[2] for o in out) / sum(o[3] for o in out):+.5f}   "
          f"memory transfer with exp g {sum(o[4] for o in out) / sum(o[5] for o in out):+.5f}")
