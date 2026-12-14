"""fp52 (seconds): module 4, the S1 operator on the wall grid.
(1) Exact pairing identity: for a finite-rank Gaussian background X = sum_r z_r x_r, u = sum_r z_r u_r (z_r unit
    complex Gaussians), the mean <X_b^* d_b Pi_a (u_i du_j)> computed realisation by realisation (one basis pair at a
    time) must equal the Hadamard formula with C = sum_r conj(x_r) u_r^T.
(2) Homogeneous limit: windowed plane waves far from the wall, X = x e^{i q_y y} w, u = u e^{i q_y y} w,
    du = d e^{i p_y y} w', w Gaussian of width sigma centred at y0. At y0 the operator must approach the closed form
    -2 (K'.c.K') K' (K'.d)/K'^2 (3D K' = p + q including the y components), error falling like sigma^-2."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import HalfLine
from lra_t.transfer import dmats
from lra_t.response import pi_tensor, s1_operator

print("fp52: S1 on the wall grid")
rng = np.random.default_rng(52)
n = 20; g = HalfLine(n); D = g.D
p, q = (1.0, 0.2), (0.5, -0.7)
xs = [rng.normal(size=3 * n) + 1j * rng.normal(size=3 * n) for _ in range(3)]
us = [rng.normal(size=3 * n) + 1j * rng.normal(size=3 * n) for _ in range(3)]
du = rng.normal(size=3 * n) + 1j * rng.normal(size=3 * n)
C = sum(np.outer(x.conj(), u) for x, u in zip(xs, us))
S = s1_operator(D, p, [q], [1.0], [C])
Pi = pi_tensor(D, (p[0] + q[0], p[1] + q[1]))
direct = np.zeros(3 * n, complex)
for x, u in zip(xs, us):
    X, U, d = x.reshape(3, n), u.reshape(3, n), du.reshape(3, n)
    for a in range(3):
        for b in range(3):
            for i in range(3):
                for j in range(3):
                    direct[a * n:(a + 1) * n] += 2 * X[b].conj() * (Pi[a, b, i, j] @ (U[i] * d[j]))
err = np.abs(S @ du - direct).max() / np.abs(direct).max()
print(f"  (1) pairing identity: rel diff {err:.1e}")
assert err < 1e-11

py, qy = 0.4, 0.7
d3 = np.array([0.3, 0.8, 0.0]); pv = np.array([p[0], py, p[1]]); d3[2] = -(pv[:2] @ d3[:2]) / pv[2]   # p.d = 0
x3 = np.array([0.2 + 0.1j, -0.4, 0.5j]); u3 = np.array([0.7, 0.3 - 0.2j, -0.1])
K = np.array([p[0] + q[0], py + qy, p[1] + q[1]])
c = np.outer(x3.conj(), u3)
exact = -2 * (K @ c @ K) * K * (K @ d3) / (K @ K)
y0 = 40.0
for sig in (4.0, 6.0, 9.0):
    g = HalfLine(320, L=y0); y = g.xi
    w = np.exp(-((y - y0) / sig)**2 / 2); wd = np.exp(-((y - y0) / (2 * sig))**2 / 2)
    Xf = np.concatenate([x3[b] * np.exp(1j * qy * y) * w for b in range(3)])
    Uf = np.concatenate([u3[i] * np.exp(1j * qy * y) * w for i in range(3)])
    Cf = np.outer(Xf.conj(), Uf)
    df = np.concatenate([d3[j] * np.exp(1j * py * y) * wd for j in range(3)])
    out = (s1_operator(g.D, p, [q], [1.0], [Cf]) @ df).reshape(3, -1)
    j0 = np.argmin(np.abs(y - y0))
    val = out[:, j0] * np.exp(-1j * py * y[j0]) / (w[j0]**2 * wd[j0])
    print(f"  (2) sigma = {sig:4.0f}: y = {y[j0]:.2f}, rel error vs homogeneous closed form "
          f"{np.abs(val - exact).max() / np.abs(exact).max():.1e}")

from lra_t.response import s1_all_lags
n = 20; g = HalfLine(n)
Cs = np.array([rng.normal(size=(3 * n, 3 * n)) + 1j * rng.normal(size=(3 * n, 3 * n)) for _ in range(3)])
A = s1_all_lags(g.D, p, q, 0.7, Cs)
e = max(np.abs(A[l] - s1_operator(g.D, p, [q], [0.7], [Cs[l]])).max() / np.abs(A[l]).max() for l in range(3))
print(f"  (3) all-lags form equals the single-lag operator: rel diff {e:.1e}")
assert e < 1e-12
