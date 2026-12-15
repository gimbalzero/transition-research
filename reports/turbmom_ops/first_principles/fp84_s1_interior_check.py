"""Operator audit item 3 (NOTES 2026-12-15): the interior growing direction of S1 (fp78: +1.985 at xi 0.835, theta =
pi/2, a‴ ximin003 smoke state).  A numerics check, not evidence for any law.  Same construction as fp80, on the
window [0.003, 30]: the a‴ ximin003 smoke R (n0 = 37) interpolated to n = 37, 56, 74 (same refinement ratios as
fp80: 1, 1.5, 2), re-projected, the a‴ g re-solved on each grid; S1(inf) eigenvalues at theta = 0 and pi/2.
"interior" = eigenvectors with < 60% of |v| below 3 xi_min.
Decision rule (fixed before the run), on the interior max Re i(n) at each angle:
- NUMERICAL if i(74) <= 0 at both angles (the direction disappears under refinement);
- PERSISTS if i(74) > 0.5 at either angle and |i(74) - i(56)| < 0.2 i(74) (converged positive: a growing direction
  of the closed-window S1, physical backscatter or the A1 truncation, to be examined on paper);
- UNCLEAR otherwise.
Prints no kappa, stress, production or energy."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import A6Modes, subgrid_op, nu_subgrid, production_total
from lra_t.memory import s1_contribs, solve_g, S_GRID, _trap_cum, MemTable
from lra_t.response import s1_operator
from lra_t.solve import s1_quadrature, sol_basis_smooth
from lra_t.assemble import smooth_projector

HERE = os.path.dirname(os.path.abspath(__file__)); s = S_GRID
r0 = np.load(os.path.join(HERE, "states_a6", "smoke_a3_ximin003.npz"))["r"]; Nt = r0.shape[0]
g0 = UniformLog(37, 0.003, 30.0); g0.below = "zero"
res = {}
for n in (37, 56, 74):
    g = UniformLog(n, 0.003, 30.0); g.below = "zero"; LAM = 10000.0
    M = np.kron(np.eye(3), g0.interp_matrix(g.xi))
    r = []
    for j in range(Nt):
        th = np.pi * j / Nt; P = smooth_projector(g, (np.cos(th), np.sin(th)), None, weighted=True)
        R = P @ M @ r0[j] @ M.conj().T @ P.conj().T; r.append(0.5 * (R + R.conj().T))
    r = np.array(r)
    nu = nu_subgrid(g, production_total(g, r, Nt), 0.256); QQ = s1_quadrature(96, 8, 1 / LAM, LAM)
    modes = A6Modes(g, r, None); out = []
    for j in range(Nt):
        th = np.pi * j / Nt; K = modes.mode((np.cos(th), np.sin(th)))
        out.append(s1_contribs(modes, th, QQ, subgrid_op(Ops(g, th), K["P"], nu), shear=True))
    A = np.array([o[0] for o in out]); B = np.array([o[1] for o in out]); EA7 = np.array([o[2] for o in out])
    gt, its, dg = solve_g(A, EA7, QQ[0], Nt, s=s, B=B)
    mem = MemTable(gt, s); Gt = _trap_cum(gt, s); Ht = _trap_cum(gt * s[None, :], s)
    Q = np.array(QQ[0]); qm = np.hypot(*Q.T); qa = np.arctan2(Q[:, 1], Q[:, 0]) % np.pi
    Ginf = np.array([mem.ang(Gt, a)[-1] for a in qa]) / qm; Hinf = np.array([mem.ang(Ht, a)[-1] for a in qa]) / qm ** 2
    inv = 1 / g.xi; D = g.D
    line = []
    for th in (0.0, np.pi / 2):
        k = (np.cos(th), np.sin(th)); ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, None, weighted=True)
        P = smooth_projector(g, k, None, weighted=True); S1 = np.zeros((3 * n, 3 * n), complex)
        for i, (q, w) in enumerate(zip(*QQ)):
            C = modes.mode(q)["R"].T; Csh = np.zeros_like(C); Csh[0:n, :] = inv[:, None] * C[n:2 * n, :]
            S1 += Ginf[i] * s1_operator(D, k, [q], np.array([w]), [C]) + Hinf[i] * s1_operator(D, k, [q], np.array([w]), [Csh])
        w_, V = np.linalg.eig(Sl @ P @ S1 @ S); e, o = -np.inf, -np.inf
        for i in range(len(w_)):
            amp = np.abs((S @ V[:, i]).reshape(3, n)).sum(0)
            if amp[g.xi < 0.009].sum() / amp.sum() >= 0.6:
                e = max(e, w_.real[i])
            else:
                o = max(o, w_.real[i])
        res[(n, th)] = (e, o); line.append(f"theta {th:.2f}: edge max Re {e:+.3f}, interior max Re {o:+.3f}")
    print(f"n {n} (g solve {its} its, change {dg:.1e}): " + " | ".join(line))
I = {th: [res[(n, th)][1] for n in (37, 56, 74)] for th in (0.0, np.pi / 2)}
for th in I:
    print(f"theta {th:.2f}: interior max Re " + " -> ".join(f"{x:+.3f}" for x in I[th]))
if all(I[th][2] <= 0 for th in I):
    v = "NUMERICAL"
elif any(I[th][2] > 0.5 and abs(I[th][2] - I[th][1]) < 0.2 * I[th][2] for th in I):
    v = "PERSISTS"
else:
    v = "UNCLEAR"
print(v)
