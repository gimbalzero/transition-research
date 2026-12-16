"""fp93e (DERIV_LRA_T 9.22.7, check D1 on n64; judge 9.22 finding 7): the phase-0 triad (k = e_0.4, p = (0.6, -0.5))
on the latest committed a5 n64 state (states_a6/smoke_a5_n64_t40_run.npz; TMAX5 40, NSTEP5 2000; snapshots by fp89's
phase 1 into states_a6/fp89_ckpt_a5n64), operator legs against scalar legs, through lra_t (fp93d's phase0).
Rule (committed before the run): |op - scalar| <= 0.2 |scalar|.  The n64 residual itself is recorded as the grid's
own (information).  No kappa, I, P_tot or E."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ["STATE"] = os.path.join(HERE, "states_a6", "smoke_a5_n64_t40_run.npz")
os.environ["TMAX5"] = "40"; os.environ["NSTEP5"] = "2000"; os.environ["XMIN"] = "0.01"; os.environ["XMAX"] = "30"
os.environ["CKPTDIR"] = os.path.join(HERE, "states_a6", "fp89_ckpt_a5n64")
import numpy as np
from multiprocessing import get_context
import fp89_a6pp_gate as f89
from lra_t.optables import OpTables
from lra_t.triad_tau import damp_from, tau_nodes
from lra_t.transfer import triad_ops
from lra_t.markov import A6Modes
from lra_t.memory import MemTable

g, r, Nt, n, TAU5 = f89.g, f89.r, f89.Nt, f89.n, f89.TAU5
if not all(os.path.exists(os.path.join(f89.CK, f"p1_{j}.npz")) for j in range(Nt)):
    with get_context("fork").Pool(4) as p:
        p.map(f89.phase1, range(Nt))
OT = OpTables(g, f89.OpTables().rho, TAU5); mem = MemTable(f89.gtab); Wd = np.tile(g.w, 3)
TQ, WQ = tau_nodes(48, 1e-6, TAU5[-1]); H = lambda X: X + X.conj().T


def legs_op(m, X):
    G = OT.G(m, X["P"], TQ); return G, G @ X["R"][None]


def legs_sc(m, X):
    a = np.hypot(*m); gm = np.where(a * TQ < TAU5[-1], mem.leg(m, TQ), 0.0)
    return gm[:, None, None] * X["P"][None], gm[:, None, None] * X["R"][None]


def phase0(legs):
    modes = A6Modes(g, r, None); neg = lambda m: (-m[0], -m[1])
    k = (np.cos(0.4), np.sin(0.4)); p = (0.6, -0.5); q = (k[0] - p[0], k[1] - p[1]); tot = mag = 0.0
    for out, x, y in ((k, p, q), (k, q, p), (p, k, neg(q)), (p, neg(q), k), (q, k, neg(p)), (q, neg(p), k)):
        O, A, B = modes.mode(out), modes.mode(x), modes.mode(y)
        Go, Qo = legs(out, O); Gx, Qx = legs(x, A); Gy, Qy = legs(y, B)
        nz, Gam = triad_ops(n, O["D"], O["P"], Go, A["D"], Qx, B["D"], B["P"], Gy, Qy, WQ)
        T = nz + damp_from(Gam, Qo); tot += np.real(np.sum(Wd * np.diag(H(T)))); mag += np.sum(Wd * np.abs(np.diag(T)))
    return tot / mag


rop, rsn = phase0(legs_op), phase0(legs_sc)
ok = abs(rop - rsn) <= 0.2 * abs(rsn)
print(f"D1 n64 ({os.path.basename(os.environ['STATE'])}, n {n}): phase-0 residual/scale op {rop:.3e}, scalar {rsn:.3e}; "
      f"|op - scalar| / |scalar| {abs(rop - rsn) / abs(rsn):.3f} -> {'PASS' if ok else 'FAIL'}")
