"""DERIV 9.12, step 1 (A6 to paper): are the growing directions of the operator response physical or numerical?
A diagnostic (numerics test), not evidence for any law.
(i) L + G7 alone, at n = 24, 32, 40, 48 on the window [0.01, 30] (G7 with the coarse a'' production, which is a
    number, interpolation-free): max Re eig and the location (xi) and grid-scale content of its eigenvector.
    A physical growth rate converges with n; a numerical one grows with n or sits at the grid scale.
(ii) S1 at tau -> infinity (a'' weights) at n = 32, the coarse a'' state: for each eigenvalue with Re > 0, the
    eigenvector's grid-scale content (share of |v|^2 in the upper half of the discrete s-spectrum) and where it peaks.
Prints no kappa, stress, production or energy (the production is used inside nu only)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import A6Modes, MuField, subgrid_op, nu_subgrid, production_total
from lra_t.response import s1_operator
from lra_t.solve import s1_quadrature, sol_basis_smooth
from lra_t.assemble import smooth_projector

HERE = os.path.dirname(os.path.abspath(__file__))
d = np.load(os.path.join(HERE, "states_a6", "coarse.npz")); r, mu = d["r"], d["mu"]
g32 = UniformLog(32, 0.01, 30.0); g32.below = "zero"; Pt = production_total(g32, r, 8)


def gridscale(v, n):
    """share of |v|^2 (summed over the three components) in the upper half of the DCT spectrum in s."""
    from scipy.fft import dct
    V = v.reshape(3, n)
    sp = np.abs(dct(V.real, norm="ortho", axis=1)) ** 2 + np.abs(dct(V.imag, norm="ortho", axis=1)) ** 2
    return sp[:, n // 2:].sum() / sp.sum()


print("(i) L + G7 alone")
for n in (24, 32, 40, 48):
    g = UniformLog(n, 0.01, 30.0); g.below = "zero"; nu = nu_subgrid(g, Pt, 0.256)
    for th in (0.0, np.pi / 2):
        ops = Ops(g, th); P = smooth_projector(g, (np.cos(th), np.sin(th)), None, weighted=True)
        S, Sl = sol_basis_smooth(ops, None, weighted=True)
        w, V = np.linalg.eig(Sl @ (ops.L + subgrid_op(ops, P, nu)) @ S); i = np.argmax(w.real); v = S @ V[:, i]
        amp = np.abs(v.reshape(3, n)).sum(0)
        print(f"  n {n} theta {th:.2f}: max Re {w.real[i]:+.4f} (Im {w.imag[i]:+.3f}); eigvec peaks at xi {g.xi[np.argmax(amp)]:.3g}; "
              f"grid-scale share {gridscale(v, n):.2f}; #Re>0 {int((w.real > 1e-9).sum())}")
print("(ii) S1 at tau -> infinity, n = 32, coarse a'' state")
QQ = s1_quadrature(96, 8, 1 / 3000, 3000); mf = MuField(mu)
for th in (0.0, np.pi / 2):
    ops = Ops(g32, th); modes = A6Modes(g32, r, None); k = (np.cos(th), np.sin(th))
    S, Sl = sol_basis_smooth(ops, None, weighted=True)
    S1 = s1_operator(g32.D, k, QQ[0], np.array([w / mf.rate(q) for q, w in zip(*QQ)]), [modes.mode(q)["R"].T for q in QQ[0]])
    w, V = np.linalg.eig(Sl @ S1 @ S)
    for i in np.argsort(-w.real)[:4]:
        v = S @ V[:, i]; amp = np.abs(v.reshape(3, 32)).sum(0)
        print(f"  theta {th:.2f}: eig {w[i].real:+8.3f}{w[i].imag:+8.3f}i; peaks at xi {g32.xi[np.argmax(amp)]:.3g}; grid-scale share {gridscale(v, 32):.2f}")
print("(iii) L + G7 alone, the lower window edge moved (Delta s kept): does the growing mode follow xi_min?")
for n, xmin in ((27, 0.03), (32, 0.01), (37, 0.003)):
    g = UniformLog(n, xmin, 30.0); g.below = "zero"; nu = nu_subgrid(g, Pt, 0.256)
    for th in (0.0, np.pi / 2):
        ops = Ops(g, th); P = smooth_projector(g, (np.cos(th), np.sin(th)), None, weighted=True)
        S, Sl = sol_basis_smooth(ops, None, weighted=True)
        w, V = np.linalg.eig(Sl @ (ops.L + subgrid_op(ops, P, nu)) @ S); i = np.argmax(w.real); v = S @ V[:, i]
        amp = np.abs(v.reshape(3, n)).sum(0)
        print(f"  xi_min {xmin} (n {n}) theta {th:.2f}: max Re {w.real[i]:+.4f}; eigvec peaks at xi {g.xi[np.argmax(amp)]:.3g}; "
              f"share of |v| below 3 xi_min {amp[g.xi < 3 * xmin].sum() / amp.sum():.2f}")
