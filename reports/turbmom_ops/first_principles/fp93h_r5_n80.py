"""fp93h (DERIV_LRA_T 9.22.3 R5 at the converged a5 n80 state; coordinator decision 2026-12-16 00:40): the two-time kernel test of
the operator legs Q = G R.  State states_a6/smoke_a5_n80_t40.npz from claude/frozen-run-cs015 at 5485367 (converged:
iteration 48, dr 8.44e-6).  NSTEP5 2000 only (n64 showed NSTEP5 4000 identical to 3 digits; memory at n80).  phi = 0 and pi/2.  Artefact checks: the
LRA response time step NSTEP5 2000 against 4000 (TMAX5 40), and the lag sampling Delta 0.25 (M 64) against 0.125 (M 128).
NTAU does not enter R5 (the legs are read at uniform lags), so the time step stands in for the quadrature check.
Rule (9.22.3 R5, unchanged): mu < -1e-4 is INVALID; [-1e-4, -1e-6] needs the Delta-halved repeat.
Information only, screen-grade; no kappa, I, P_tot or E."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from multiprocessing import get_context
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import A6Modes, nu_subgrid, production_total, subgrid_op_sbp4
from lra_t.memory import S_GRID
from lra_t.solve import s1_quadrature, sol_basis_smooth
from lra_t.opmem import operator_memory
from lra_t.optables import OpTables
from lra_t.crossform import kernel_gram_min

STATE = os.path.join(HERE, "states_a6", "smoke_a5_n80_t40.npz"); d0 = np.load(STATE); r, gtab = d0["r"], d0["gtab"]
Nt = r.shape[0]; n = r.shape[1] // 3; g = UniformLog(n, 0.01, 30.0); g.below = "zero"; LAM = 3000.0
nu = nu_subgrid(g, production_total(g, r, Nt), 0.256); QQ = s1_quadrature(96, 8, 1 / LAM, LAM); Wd = np.tile(g.w, 3)
JOBS = [(j, ns) for j in (0, Nt // 2) for ns in (2000,)]


CK = os.path.join(HERE, "states_a6", "fp89_ckpt_a5n80_r5"); os.makedirs(CK, exist_ok=True)   # git-ignored; restart-safe


def snap(job):
    j, ns = job; TAU = np.linspace(0, 40.0, ns + 1)
    f = os.path.join(CK, f"r5_{j}_{ns}.npy")
    if os.path.exists(f):
        return list(np.load(f))
    _, _, rho = operator_memory(g, r, nu, QQ, j, Nt, gtab, S_GRID, TAU, subgrid_op_sbp4, galerkin=True, keep=range(ns + 1))
    th = np.pi * j / Nt; ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, None, weighted=True)
    K = A6Modes(g, r, None).mode((np.cos(th), np.sin(th)))

    class Zero:                       # the k-legs sit on table angle j; the neighbour enters with weight 0
        def __getitem__(self, i):
            return np.zeros_like(rho[0])
    tabs = [rho if i == j else Zero() for i in range(Nt)]
    OT = OpTables(g, tabs, TAU); out = []
    for delta, M in ((0.25, 64), (0.125, 128)):
        G = OT.G((np.cos(th), np.sin(th)), K["P"], delta * np.arange(M))
        out.append(kernel_gram_min(G, K["R"], S, Sl, Wd))
    np.save(f + ".tmp.npy", np.array(out)); os.replace(f + ".tmp.npy", f)
    return out


if __name__ == "__main__":
    print(f"fp93h: R5 at the converged a5 n80 state (iteration 48, dr 8.44e-6), n {n}, Nt {Nt}")
    with get_context("fork").Pool(1) as p:      # 1 worker: the 2-worker run died with a container restart (memory)
        res = p.map(snap, JOBS)
    for (j, ns), (m64, m128) in zip(JOBS, res):
        v = "INVALID" if min(m64, m128) < -1e-4 else ("PASS" if min(m64, m128) >= -1e-6 else "sampling-limited")
        print(f"   phi = {np.pi * j / Nt:.3f}, NSTEP5 {ns}: mu (Delta 0.25, M 64) {m64:+.3e}; (Delta 0.125, M 128) {m128:+.3e} -> {v}")
