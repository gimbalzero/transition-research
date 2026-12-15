"""SKETCH (screen-grade; never a result or evidence). DERIV 9.12 step 4: where in S1 does the edge growth enter?
In G7 the edge growth was the non-adjoint outer derivative: D nu D -> -D* nu D removes it (fp77), D* = W^-1 D^H W.
S1's kernel is D_a D_b Lap_N^-1 D_i D_j (wall-normal entries D) Hadamard C.  Variants (wall-normal D only):
  base: as committed;  left: D_a, D_b -> -D*;  right: D_i, D_j -> -D*;  both.
Decision written before the run: a variant "removes the edge growth" if, at both a''' smoke states and theta = 0,
pi/2, no eigenvalue of Sl P S1(inf) P S with Re > 0.5 has >= 60% of |v| below 3 xi_min.  Which variant (if any) is
the right discretisation is a paper question; this sketch only locates the term.  Prints no kappa, stress or energy."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import lra_t.response as resp
from lra_t.transfer import dmats
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import A6Modes, subgrid_op, nu_subgrid, production_total
from lra_t.memory import s1_contribs, solve_g, S_GRID, _trap_cum, MemTable
from lra_t.solve import s1_quadrature, sol_basis_smooth
from lra_t.assemble import smooth_projector

HERE = os.path.dirname(os.path.abspath(__file__)); s = S_GRID


def make_pi(Dadj, mode):
    def pi_tensor(D, m):
        n = D.shape[0]; I = np.eye(n)
        H = D @ D - (m[0] ** 2 + m[1] ** 2) * I; H[0] = D[0]
        Z = I.copy(); Z[0, 0] = 0.0; Sol = np.linalg.solve(H, Z)
        Dl = dmats(D, m); Dr = dmats(D, m)
        if mode in ("left", "both"):
            Dl[1] = -Dadj
        if mode in ("right", "both"):
            Dr[1] = -Dadj
        Dl, Dr = np.array(Dl), np.array(Dr)
        left = Dl[:, None] @ Dl[None] @ Sol; right = Dr[:, None] @ Dr[None]
        return left[:, :, None, None] @ right[None, None]
    return pi_tensor


ORIG = resp.pi_tensor
for tag, n, xmin in (("smoke_a3_coarse", 32, 0.01), ("smoke_a3_ximin003", 37, 0.003)):
    r = np.load(os.path.join(HERE, "states_a6", tag + ".npz"))["r"]; Nt = r.shape[0]
    g = UniformLog(n, xmin, 30.0); g.below = "zero"; LAM = 30.0 / xmin
    nu = nu_subgrid(g, production_total(g, r, Nt), 0.256); QQ = s1_quadrature(96, 8, 1 / LAM, LAM)
    modes = A6Modes(g, r, None); resp.pi_tensor = ORIG
    out = []
    for j in range(Nt):
        th = np.pi * j / Nt; K = modes.mode((np.cos(th), np.sin(th)))
        out.append(s1_contribs(modes, th, QQ, subgrid_op(Ops(g, th), K["P"], nu), shear=True))
    A = np.array([o[0] for o in out]); B = np.array([o[1] for o in out]); EA7 = np.array([o[2] for o in out])
    gt, its, dg = solve_g(A, EA7, QQ[0], Nt, s=s, B=B)
    mem = MemTable(gt, s); Gt = _trap_cum(gt, s); Ht = _trap_cum(gt * s[None, :], s)
    Q = np.array(QQ[0]); qm = np.hypot(*Q.T); qa = np.arctan2(Q[:, 1], Q[:, 0]) % np.pi
    Ginf = np.array([mem.ang(Gt, a)[-1] for a in qa]) / qm; Hinf = np.array([mem.ang(Ht, a)[-1] for a in qa]) / qm ** 2
    inv = np.where(g.xi > 0, 1 / g.xi, 0.0); W = g.w; D = g.D; Dadj = (D.conj().T * W[None, :]) / W[:, None]
    Cs = [modes.mode(q)["R"].T for q in QQ[0]]
    Csh = []
    for C in Cs:
        X = np.zeros_like(C); X[0:n, :] = inv[:, None] * C[n:2 * n, :]; Csh.append(X)
    print(f"{tag} (n {n}, xi_min {xmin})")
    for mode in ("base", "left", "right", "both"):
        resp.pi_tensor = make_pi(Dadj, mode)
        row = []
        for th in (0.0, np.pi / 2):
            k = (np.cos(th), np.sin(th)); ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, None, weighted=True)
            P = smooth_projector(g, k, None, weighted=True)
            S1 = sum(Ginf[i] * resp.s1_operator(D, k, [q], np.array([w]), [Cs[i]])
                     + Hinf[i] * resp.s1_operator(D, k, [q], np.array([w]), [Csh[i]]) for i, (q, w) in enumerate(zip(*QQ)))
            w_, V = np.linalg.eig(Sl @ P @ S1 @ S); edge = []; inner = []
            for i in np.argsort(-w_.real):
                if w_.real[i] <= 0.5:
                    break
                amp = np.abs((S @ V[:, i]).reshape(3, n)).sum(0); sh = amp[g.xi < 3 * xmin].sum() / amp.sum()
                (edge if sh >= 0.6 else inner).append(f"{w_.real[i]:+.2f}@{g.xi[np.argmax(amp)]:.3g}")
            row.append(f"theta {th:.2f}: edge [{', '.join(edge)}] other [{', '.join(inner)}]")
        print(f"  {mode:5s}: " + " | ".join(row))
    resp.pi_tensor = ORIG
