"""DERIV 9.12, step 4 (the wall edge): is the growth in the eddy-damping operator S1 an edge effect like the A7
boundary flux (fp77), or interior?  A diagnostic (numerics test), not evidence for any law.

S1 at tau -> infinity with the a''' weights, S1(inf) = sum_q [G(phi_q; inf)/|q| S1[R_q^T] + H(phi_q; inf)/|q|^2 S1[C_sh,q]]
(the generator of fp72 at large tau), on the two a''' smoke states (xi_min = 0.01 at n = 32, 0.003 at n = 37), in the
reduced solenoidal basis, at theta = 0 and pi/2.  Eigenvalues of Sl (S1 + L + G7) S are also printed, with G7 in
the current form and in the zero-flux form of fp77.

Decision rule (fixed before the run):
- EDGE if at both states and both angles every eigenvalue of Sl S1 S with Re > 0.5 has >= 60% of its |v| below
  3 xi_min, and the largest Re scales by a factor >= 2 from xi_min = 0.01 to 0.003.
- INTERIOR if at either state some eigenvalue with Re > 0.5 has less than 30% of its |v| below 3 xi_min.
- MIXED otherwise.
EDGE makes a zero-flux discretisation of S1 the next step; INTERIOR means S1 itself has growing directions away from
the edge (backscatter or interior numerics), and that is the next question.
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

HERE = os.path.dirname(os.path.abspath(__file__))
s = S_GRID
ruling = {}
for tag, n, xmin in (("smoke_a3_coarse", 32, 0.01), ("smoke_a3_ximin003", 37, 0.003)):
    r = np.load(os.path.join(HERE, "states_a6", tag + ".npz"))["r"]; Nt = r.shape[0]
    g = UniformLog(n, xmin, 30.0); g.below = "zero"; LAM = 30.0 / xmin
    nu = nu_subgrid(g, production_total(g, r, Nt), 0.256); QQ = s1_quadrature(96, 8, 1 / LAM, LAM)
    modes = A6Modes(g, r, None)
    out = []
    for j in range(Nt):
        th = np.pi * j / Nt; K = modes.mode((np.cos(th), np.sin(th)))
        out.append(s1_contribs(modes, th, QQ, subgrid_op(Ops(g, th), K["P"], nu), shear=True))
    A = np.array([o[0] for o in out]); B = np.array([o[1] for o in out]); EA7 = np.array([o[2] for o in out])
    gt, its, dg = solve_g(A, EA7, QQ[0], Nt, s=s, B=B)
    mem = MemTable(gt, s); Gt = _trap_cum(gt, s); Ht = _trap_cum(gt * s[None, :], s)
    Q = np.array(QQ[0]); qm = np.hypot(*Q.T); qa = np.arctan2(Q[:, 1], Q[:, 0]) % np.pi
    Ginf = np.array([mem.ang(Gt, a)[-1] for a in qa]) / qm; Hinf = np.array([mem.ang(Ht, a)[-1] for a in qa]) / qm ** 2
    inv = np.where(g.xi > 0, 1 / g.xi, 0.0); W = g.w; D = g.D
    Asbp = -(D.conj().T * W[None, :]) @ (nu[:, None] * D) / W[:, None] - np.diag(nu)
    print(f"{tag} (n {n}, xi_min {xmin}): g solve {its} its (change {dg:.1e})")
    flags = []
    for th in (0.0, np.pi / 2):
        k = (np.cos(th), np.sin(th)); ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, None, weighted=True)
        P = smooth_projector(g, k, None, weighted=True)
        S1 = np.zeros((3 * n, 3 * n), complex)
        for i, (q, w) in enumerate(zip(*QQ)):
            C = modes.mode(q)["R"].T; Csh = np.zeros_like(C); Csh[0:n, :] = inv[:, None] * C[n:2 * n, :]
            S1 += Ginf[i] * s1_operator(D, k, [q], np.array([w]), [C]) + Hinf[i] * s1_operator(D, k, [q], np.array([w]), [Csh])
        w_, V = np.linalg.eig(Sl @ P @ S1 @ S)
        top = []
        for i in np.argsort(-w_.real):
            if w_.real[i] <= 0.5:
                break
            amp = np.abs((S @ V[:, i]).reshape(3, n)).sum(0); sh = amp[g.xi < 3 * xmin].sum() / amp.sum()
            top.append((w_.real[i], g.xi[np.argmax(amp)], sh)); flags.append(sh)
        tot = lambda M: np.linalg.eigvals(Sl @ M @ S).real.max()
        G7 = subgrid_op(ops, P, nu); G7s = P @ np.kron(np.eye(3), Asbp) @ P
        print(f"  theta {th:.2f}: S1(inf) eigenvalues with Re > 0.5 (Re, peak xi, share below 3 xi_min): "
              + "; ".join(f"{a:+.3f} {b:.3g} {c:.2f}" for a, b, c in top))
        print(f"    max Re of L + G7 + S1(inf): {tot(ops.L + G7 + P @ S1 @ P):+.3f};  with zero-flux G7: {tot(ops.L + G7s + P @ S1 @ P):+.3f}")
        ruling.setdefault(tag, []).append((max([t[0] for t in top], default=0.0), flags))
mx = {t: max(v[0] for v in ruling[t]) for t in ruling}
sh = [f for t in ruling for v in ruling[t] for f in v[1]]
ratio = mx["smoke_a3_ximin003"] / mx["smoke_a3_coarse"] if mx["smoke_a3_coarse"] > 0 else float("nan")
if sh and min(sh) < 0.30:
    verdict = "INTERIOR"
elif sh and min(sh) >= 0.60 and ratio >= 2:
    verdict = "EDGE"
else:
    verdict = "MIXED"
print(f"largest Re: xi_min 0.01 {mx['smoke_a3_coarse']:.3f}, xi_min 0.003 {mx['smoke_a3_ximin003']:.3f} (ratio {ratio:.2f}); "
      f"min edge share {min(sh) if sh else float('nan'):.2f} -> {verdict}")
