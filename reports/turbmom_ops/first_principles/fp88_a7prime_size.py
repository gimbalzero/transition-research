"""A7' size check (DERIV_LRA_T 9.13 finding 6; lessons.md: no shortcut frozen with an unknown size).  A diagnostic.
A7' : the sub-table (A7) rate acts at full strength from tau = 0.  Fuller version, derived from the same Kolmogorov
range that defines nu = Cs eps^(1/3) l_c^(4/3) (markov.nu_subgrid, l_c = y / xi_max, eps = P_tot / y): each
sub-table band q > k_c contributes E(q) int_0^tau g_q, with E ~ q^(-5/3) and g_q = exp(-tau / tau_q),
tau_q = tau_c (q / k_c)^(-2/3), tau_c = l_c^(2/3) eps^(-1/3).  So, at each height,
    nu(tau) = nu f(tau / tau_c),  f(x) = int_1^inf u^(-7/3) (1 - exp(-x u^(2/3))) du / int_1^inf u^(-7/3) du,
and the A7 rate of the g solve becomes eta_A7(phi; tau) = sum_i nu_i f(tau / tau_c,i) e_i(phi) (linear in nu).
The exponential band memory and the O(1) constant in tau_c are themselves estimates: TCF scales tau_c (default 1;
run also at 3 and 1/3).  Compared with A7' at the same state: the self-consistent g, and theta_kpq over the S1 nodes.
Env: STATE (default the a''' coarse smoke, n 32), N, XMIN, TCF, NWORK.  Prints no kappa, I, P_tot or E."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import get_context
from scipy.integrate import quad
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import A6Modes, subgrid_op_sbp4, nu_subgrid, production_total
from lra_t.memory import MemTable, s1_contribs, solve_g, S_GRID, _trap_cum
from lra_t.solve import s1_quadrature

HERE = os.path.dirname(os.path.abspath(__file__))
st = os.environ.get("STATE", os.path.join(HERE, "states_a6", "smoke_a3_coarse.npz")); d0 = np.load(st)
r = d0["r"]; Nt = r.shape[0]; n = int(os.environ.get("N", 32)); xmin = float(os.environ.get("XMIN", 0.01))
TCF = float(os.environ.get("TCF", 1.0)); NR, NPSI, Cs = 96, 8, 0.256
g = UniformLog(n, xmin, 30.0); g.below = "zero"; LAM = 30.0 / xmin; s = S_GRID
P = production_total(g, r, Nt); nu = nu_subgrid(g, P, Cs); QQ = s1_quadrature(NR, NPSI, 1 / LAM, LAM)
tauc = TCF * (g.xi / g.xi_max) ** (2 / 3) * (max(P, 1e-300) / g.xi) ** (-1 / 3)
_x = np.concatenate([[0.0], np.geomspace(1e-6, 1e6, 400)])
_f = np.array([quad(lambda u: u ** (-7 / 3) * (1 - np.exp(-x * u ** (2 / 3))), 1, np.inf, limit=200)[0] / 0.75 for x in _x])
fr = lambda x: np.interp(x, _x, _f, right=1.0)


def work(j):
    th = np.pi * j / Nt; ops = Ops(g, th); modes = A6Modes(g, r, None); K = modes.mode((np.cos(th), np.sin(th)))
    a, b, ea7 = s1_contribs(modes, th, QQ, subgrid_op_sbp4(ops, K["P"], nu), shear=True)
    Wd = np.tile(g.w, 3); den = np.real(np.sum(Wd * np.diag(K["R"]))); e = np.empty(n)
    for i in range(n):
        u = np.zeros(n); u[i] = 1.0
        e[i] = -np.real(np.sum(Wd * np.diag(subgrid_op_sbp4(ops, K["P"], u) @ K["R"]))) / den
    return a, b, ea7, e


with get_context("fork").Pool(int(os.environ.get("NWORK", 4))) as pool:
    out = pool.map(work, range(Nt))
A = np.array([o[0] for o in out]); B = np.array([o[1] for o in out]); EA7 = np.array([o[2] for o in out])
E = np.array([o[3] for o in out]); lin = np.abs(E @ nu - EA7).max() / np.abs(EA7).max()
EA7s = (E * nu[None, :]) @ fr(s[None, :] / tauc[:, None])          # Nt x len(s)


def solve_ramp(A, EA7s, Q, Nt, g0, B, tol=1e-9, maxit=1000, damp=0.5):
    """memory.solve_g with a time-dependent A7 rate (same update, same quadratures)."""
    Q = np.asarray(Q); qm = np.hypot(Q[:, 0], Q[:, 1]); qa = np.arctan2(Q[:, 1], Q[:, 0]) % np.pi
    x = qa / (np.pi / Nt); j0 = np.floor(x).astype(int) % Nt; f = x - np.floor(x); j1 = (j0 + 1) % Nt; gt = np.array(g0)
    for it in range(maxit):
        Gt = _trap_cum(gt, s); Ht = _trap_cum(gt * s[None, :], s); Gq = np.empty((len(Q), len(s))); Hq = np.empty_like(Gq)
        for i in range(len(Q)):
            Gi = (1 - f[i]) * Gt[j0[i]] + f[i] * Gt[j1[i]]; Hi = (1 - f[i]) * Ht[j0[i]] + f[i] * Ht[j1[i]]
            Gq[i] = np.interp(qm[i] * s, s, Gi, right=Gi[-1]) / qm[i]; Hq[i] = np.interp(qm[i] * s, s, Hi, right=Hi[-1]) / qm[i] ** 2
        new = np.exp(-_trap_cum(EA7s + A @ Gq + B @ Hq, s)); dg = np.abs(new - gt).max(); gt = (1 - damp) * gt + damp * new
        if dg < tol:
            break
    return gt, it + 1, dg


g_a, ia, da = solve_g(A, EA7, QQ[0], Nt, g0=d0["gtab"] if "gtab" in d0 else None, B=B)
g_f, i_f, df = solve_ramp(A, EA7s, QQ[0], Nt, g_a, B)
Ia = np.sum(0.5 * (g_a[:, 1:] + g_a[:, :-1]) * np.diff(s), 1); If = np.sum(0.5 * (g_f[:, 1:] + g_f[:, :-1]) * np.diff(s), 1)
ma, mf = MemTable(g_a), MemTable(g_f); rel = []
for j in range(Nt):
    th = np.pi * j / Nt; k = (np.cos(th), np.sin(th))
    for p in QQ[0]:
        q = (k[0] - p[0], k[1] - p[1]); ta = ma.theta(k, tuple(p), q)
        if ta > 0:
            rel.append(mf.theta(k, tuple(p), q) / ta - 1)
rel = np.array(rel)
print(f"STATE {os.path.basename(st)} n {n} xi_min {xmin} TCF {TCF}; A7 rate linear in nu to {lin:.1e}; "
      f"g solves {ia}/{i_f} its (change {da:.0e}/{df:.0e})")
print(f"tau_c / g half-life: min {tauc.min() / ma.half_life().min():.2e} max {tauc.max() / ma.half_life().min():.2e}")
print(f"int g: fuller / A7' - 1 per angle {np.round(If / Ia - 1, 4)}")
print(f"theta_kpq over the S1 nodes: fuller / A7' - 1 median {np.median(rel):+.4f}, max |.| {np.abs(rel).max():.4f}")
print(f"max |g fuller - g A7'| {np.abs(g_f - g_a).max():.3e}  (reading: lessons.md rule, 10% removal threshold; 9.15)")
