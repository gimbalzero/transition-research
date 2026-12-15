"""DERIV 9.12 step 4c: does the edge growth of S1 converge under grid refinement (a property of the closed-window S1)
or grow (numerical)?  A diagnostic (numerics test), not evidence for any law.

Fixed window [0.01, 30] and fixed background: the a''' coarse smoke R (n = 32) interpolated in s (interp_matrix,
order 6) to n = 32, 48, 64 and re-projected (dealiased solenoidal projector of the new grid); the a''' g solved on
each grid.  S1(inf) as fp78.  For theta = 0 and pi/2: the largest Re among eigenvalues of Sl P S1(inf) P S whose
eigenvector has >= 60% of |v| below 3 xi_min ("edge"), and the largest Re among the others ("interior").
Decision rule (fixed before the run), on the edge value at each angle:
- CONVERGES if |e64 - e48| < 0.10 e64 and |e64 - e48| < |e48 - e32|;
- GROWS if e48 > 1.2 e32 and e64 > 1.2 e48;
- UNCLEAR otherwise.
GROWS at either angle: the edge growth is numerical, and a resolved edge treatment is owed.  CONVERGES at both: it is
a property of the closed-window S1 (the A1 reading).  Prints no kappa, stress, production or energy."""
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
r0 = np.load(os.path.join(HERE, "states_a6", "smoke_a3_coarse.npz"))["r"]; Nt = r0.shape[0]
g0 = UniformLog(32, 0.01, 30.0); g0.below = "zero"
res = {}
for n in (32, 48, 64):
    g = UniformLog(n, 0.01, 30.0); g.below = "zero"; LAM = 3000.0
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
            if amp[g.xi < 0.03].sum() / amp.sum() >= 0.6:
                e = max(e, w_.real[i])
            else:
                o = max(o, w_.real[i])
        res[(n, th)] = e; line.append(f"theta {th:.2f}: edge max Re {e:+.3f}, interior max Re {o:+.3f}")
    print(f"n {n} (g solve {its} its, change {dg:.1e}): " + " | ".join(line))
for th in (0.0, np.pi / 2):
    e32, e48, e64 = (res[(n, th)] for n in (32, 48, 64))
    if abs(e64 - e48) < 0.10 * abs(e64) and abs(e64 - e48) < abs(e48 - e32):
        v = "CONVERGES"
    elif e48 > 1.2 * e32 and e64 > 1.2 * e48:
        v = "GROWS"
    else:
        v = "UNCLEAR"
    print(f"theta {th:.2f}: edge {e32:+.3f} -> {e48:+.3f} -> {e64:+.3f}: {v}")
