"""After the independent check: averages with structure in kx finer than the first wave (very long streaks). Same waves in kz; kx spaced on a finer scale."""
from s3 import *
import s3
STREAK = lambda x0: (lambda x, z: (1 + (x / x0)**2)**-1.5 * np.exp(-(np.log((z**2 + .05) / 36) / 1.2)**2) * np.exp(-((x**2 + z**2) / 22**2)**2))
def direct_fine(R, ks, nx, nz):
    """tensor Gauss points, graded in px about 0 and kx, in pz about 0 and kz"""
    def line(c, m, s0):
        x, w = np.polynomial.legendre.leggauss(m); T = np.arcsinh(75 / s0); u = (x + 1) / 2 * T; a, b = s0 * np.sinh(u), w / 2 * T * s0 * np.cosh(u); mid = c / 2; out = []
        for o, sg in ((0, -1), (c, 1)): out.append((o + sg * a, b))
        if c > 0:
            T = np.arcsinh(mid / s0); u = (x + 1) / 2 * T; a, b = s0 * np.sinh(u), w / 2 * T * s0 * np.cosh(u); out += [(a, b), (c - a, b)]
        return np.concatenate([p for p, _ in out]), np.concatenate([q for _, q in out])
    res = []
    for kx, kz in ks:
        px, wx = line(kx, nx, .1); pz, wz = line(kz, nz, .5); X, Z = np.meshgrid(px, pz, indexing="ij"); c = np.outer(wx, wz) * (kx * Z - kz * X)**2 / (kx**2 + kz**2); Rp, Rq, Wq = R(X, Z), R(kx - X, kz - Z), end(kx - X, kz - Z)
        res.append([fade(kx, kz, t) * np.sum(c * Rp * fade(X, Z, t) * fade(kx - X, kz - Z, t) * (Rq * end(kx, kz) - R(kx, kz) * Wq)) for t in TAUS])
    return np.array(res).T
for nx, sc, r in ((14, 1., 28), (16, .5, 32), (18, .3, 36)):
    x, z = Axis(nx, KMAX, r, scale=sc), Axis(14, KMAX, 28); I, J = np.meshgrid(range(nx), range(14), indexing="ij"); m = np.hypot(x.k[I], z.k[J]); ok = (m > .3) & (m < 25); at = np.c_[I[ok], J[ok]][np.random.default_rng(3).permutation(ok.sum())[:36]]; ks = np.c_[x.k[at[:, 0]], z.k[at[:, 1]]]; band = thirds(np.hypot(*ks.T), .3, 25); S = lambda j: (LW[:, None] * j).sum(0); txt = []
    for x0 in (.3, .45, .8):
        R = STREAK(x0); ref, half = direct_fine(R, ks, 40, 40), direct_fine(R, ks, 30, 30); txt.append(f"width {x0}: {misses(S(fast(PairSum(x, z), R, at)), S(ref), band).max():.2f}% (reference {misses(S(half), S(ref), band).max():.3f})")
    print(f"kx: {nx} waves, scale {sc}, first wave {x.k[1]:.2f}, {r} points | " + ", ".join(txt), flush=True)
