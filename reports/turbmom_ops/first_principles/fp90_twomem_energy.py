"""fp90 (DERIV_LRA_T 9.19 answers item 2; minutes): per-triad energy conservation with two scalar memories,
Q_m = m(phi_m; |m| tau) R_m and G_m = mG(phi_m; |m| tau) P_m, so Q != G R.  The fp49 identity, by component: the
response leg is switched on at one member at a time (mG = 0 at the other two), so each of the three components of the
shared third moment (k-, p-, q-response) is tested on its own, then all together.  One triad k = e_0.4, p = (0.6, -0.5),
six ordered rates, physical tau nodes common to all members.  N: the background interpolated to grid N (as fp81).
Tables: m = the state's gtab, mG = gtab^GAM (GAM 0.7: a longer response memory, as fp81 WEIGHT=P suggests; any table
serves; GAM 1 is the single-memory closure).  Residual = sum W.(T + T^+) / sum W|diag T|."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
from lra_t.markov import A6Modes
from lra_t.memory import MemTable
from lra_t.transfer import triad_ops
from lra_t.assemble import smooth_projector

HERE = os.path.dirname(os.path.abspath(__file__))
d = np.load(os.environ.get("STATE", os.path.join(HERE, "states_a6", "smoke_a3_coarse.npz")))
r, gt = d["r"], d["gtab"]; n0 = r.shape[1] // 3; GAM = float(os.environ.get("GAM", 0.7))
n = int(os.environ.get("N", n0)); g = UniformLog(n, 0.01, 30.0); g.below = "zero"; Wd = np.tile(g.w, 3)
if n != n0:          # background interpolated in s and re-projected on the grid n (as fp81)
    g0 = UniformLog(n0, 0.01, 30.0); g0.below = "zero"; M = np.kron(np.eye(3), g0.interp_matrix(g.xi)); rr = []
    for j in range(r.shape[0]):
        t = np.pi * j / r.shape[0]; P = smooth_projector(g, (np.cos(t), np.sin(t)), None, weighted=True)
        R = P @ M @ r[j] @ M.conj().T @ P.conj().T; rr.append(0.5 * (R + R.conj().T))
    r = np.array(rr)
mQ, mG = MemTable(gt), MemTable(gt ** GAM)
u, wu = np.polynomial.legendre.leggauss(48); a_, b_ = np.log(1e-6), np.log(40.0)
TQ = np.exp(0.5 * (b_ - a_) * u + 0.5 * (b_ + a_)); WQ = 0.5 * (b_ - a_) * wu * TQ
modes = A6Modes(g, r, None); neg = lambda m: (-m[0], -m[1])
k = (np.cos(0.4), np.sin(0.4)); p = (0.6, -0.5); q = (k[0] - p[0], k[1] - p[1])


def key(m):
    return (round(m[0], 12), round(m[1], 12))


def residual(on):
    """on: the members (k, p, q, or their negatives) whose response leg is kept."""
    ons = {key(m) for m in on} | {key(neg(m)) for m in on}
    tot = mag = 0.0
    for out, x, y in ((k, p, q), (k, q, p), (p, k, neg(q)), (p, neg(q), k), (q, k, neg(p)), (q, neg(p), k)):
        O, A, B = modes.mode(out), modes.mode(x), modes.mode(y)
        lg = lambda tab, m: tab.leg(m, TQ)
        rG = lambda m: lg(mG, m) if key(m) in ons else 0 * TQ
        Go = rG(out)[:, None, None] * O["P"][None]
        Qx = lg(mQ, x)[:, None, None] * A["R"][None]
        Gy = rG(y)[:, None, None] * B["P"][None]; Qy = lg(mQ, y)[:, None, None] * B["R"][None]
        nz, Gam = triad_ops(n, O["D"], O["P"], Go, A["D"], Qx, B["D"], B["P"], Gy, Qy, WQ)
        T = nz + np.einsum("t,tab->ab", lg(mQ, out), Gam @ O["R"][None])     # damping: Q_out^+ = m_out R_out
        tot += np.real(np.sum(Wd * np.diag(T + T.conj().T))); mag += np.sum(Wd * np.abs(np.diag(T)))
    return tot / mag


print(f"fp90: three-weight energy identity, n {n}, mG = m^{GAM:g}, one triad, 48 tau nodes")
for name, on in (("k-response", [k]), ("p-response", [p]), ("q-response", [q]), ("all", [k, p, q])):
    print(f"   {name:11s}: residual / scale = {residual(on):+.1e}")
