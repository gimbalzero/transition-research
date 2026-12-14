"""fp48 (seconds): LRA-T similarity layer test. Tables built from an exactly self-similar analytic family; the
Field object must reproduce the analytic R(m) and G(m; tau) at arbitrary wavevectors (angle, magnitude, lag
interpolation), at two resolutions.
Family: r(phi; x, x') = f(x) f(x')^T (x) M(phi), M(phi) = [[2 + cos 2phi, i sin phi, 0.3], [-i sin phi, 1, 0],
[0.3, 0, 1 + 0.5 cos 2phi]] (Hermitian, M(phi + pi) = M(phi)^*); g(phi; x, x'; t) = h(x) h(x')^T e^{-(1+0.3 cos2phi) t}
(x) I3 as a kernel. f = x e^{-x}, h = e^{-x}."""
import numpy as np
from lra_t.grid import HalfLine
from lra_t.field import Field

f = lambda x: x * np.exp(-x); h = lambda x: np.exp(-x)
M = lambda p: np.array([[2 + np.cos(2 * p), 1j * np.sin(p), 0.3], [-1j * np.sin(p), 1, 0], [0.3, 0, 1 + 0.5 * np.cos(2 * p)]])
rate = lambda p: 1 + 0.3 * np.cos(2 * p)
print("fp48: similarity layer (analytic self-similar family)")
for n, Nt, ntau in ((32, 8, 16), (48, 12, 24)):
    g = HalfLine(n); tg = HalfLine(ntau, L=1.0)
    th = np.pi * np.arange(Nt) / Nt
    r = [np.kron(M(t), np.outer(f(g.xi), f(g.xi))) for t in th]
    gop = [[np.kron(np.eye(3), np.outer(h(g.xi), h(g.xi)) * g.w[None, :]) * np.exp(-rate(t) * tt) for tt in tg.xi] for t in th]
    F = Field(g, tg, r, gop)
    rng = np.random.default_rng(1)
    eR = eG = 0.0
    for _ in range(6):
        a = np.exp(rng.uniform(np.log(0.3), np.log(3))); p = rng.uniform(0, 2 * np.pi)
        m = (a * np.cos(p), a * np.sin(p))
        Rex = np.kron(M(p), np.outer(f(a * g.xi), f(a * g.xi))) / a**2
        eR = max(eR, np.abs(F.R(m) - Rex).max() / np.abs(Rex).max())
        taus = [0.2, 1.3]
        Gm = F.Gop(m, taus)
        for l, t in enumerate(taus):
            Gex = np.kron(np.eye(3), a * np.outer(h(a * g.xi), h(a * g.xi)) * g.w[None, :]) * np.exp(-rate(p) * a * t)
            # compare operator action on a smooth test vector (operators carry quadrature weights)
            v = np.tile(np.exp(-0.5 * g.xi) * (1 + g.xi), 3)
            eG = max(eG, np.abs(Gm[l] @ v - Gex @ v).max() / np.abs(Gex @ v).max())
    print(f"   n = {n}, N_theta = {Nt}, N_tau = {ntau}: R error {eR:.1e}   G error {eG:.1e}")
