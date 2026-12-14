"""fp49 (seconds): energy conservation of one triad (k, p, q) with every field supplied by the similarity layer and
converted to Eulerian two-time form by the mean-advection phases. Exact identity:
  sum over the three members of W.(T + T^dagger)_ii = 0  (each member's transfer from the other two, both orders).
Tables: random fields built from solenoidal bases (v = 0 at the wall); the cache re-projects every interpolated mode."""
import numpy as np
from lra_t.grid import HalfLine
from lra_t.field import Field
from lra_t.assemble import ModeCache, triad_rate
from lra_t.ops import Ops

print("fp49: single-triad energy conservation through the similarity layer and advection phases")
for n in (24, 32, 40):
    g = HalfLine(n); tg = HalfLine(8)
    Nt = 6
    rng = np.random.default_rng(4)
    th = np.pi * np.arange(Nt) / Nt
    def sol_basis(t):
        o = Ops(g, t); cols = []
        for j in (1, 2, 3):
            vv = g.xi**(j + 1) * np.exp(-g.xi); ee = g.xi**j * np.exp(-0.8 * g.xi)
            cols.append(o.solenoidal(vv, 0 * ee)); cols.append(o.solenoidal(0 * vv, ee))
        return np.array(cols).T                               # 3n x 6, solenoidal, v(0) = 0
    r, gop = [], []
    for t0 in th:
        B = sol_basis(t0)
        C = rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))
        r.append(B @ (C @ C.conj().T) @ B.conj().T)
        gl = []
        for t in tg.xi:
            C2 = rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6))
            gl.append(B @ C2 @ B.conj().T * np.tile(g.w, 3)[None, :] * np.exp(-t))
        gop.append(gl)
    F = Field(g, tg, r, gop)
    taus = tg.xi[:6]; wt = tg.w[:6]
    cache = ModeCache(F, taus)
    k = (np.cos(0.4), np.sin(0.4)); p = (0.6, -0.5); q = (k[0] - p[0], k[1] - p[1])
    W3 = np.tile(g.w, 3)
    tot, mag = 0.0, 0.0
    neg = lambda m: (-m[0], -m[1])
    for out, x, y in ((k, p, q), (k, q, p), (p, k, neg(q)), (p, neg(q), k), (q, k, neg(p)), (q, neg(p), k)):
        nz, dp = triad_rate(cache, out, x, wt)
        Tm = nz + dp
        tot += np.real(np.sum(W3 * np.diag(Tm + Tm.conj().T)))
        mag += np.sum(W3 * np.abs(np.diag(Tm)))
    print(f"   n = {n}: triad energy rate / scale = {tot / mag:.1e}")
