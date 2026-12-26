"""S4: made-up averages and memories on 24 heights. Gain and loss cancel only after the products over heights. No flow."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../src"))
from turbmom.pair_sum import Axis, PairSum
from s3 import TAUS, LW, thirds, misses
KMAX, H = 50., int(sys.argv[3]) if len(sys.argv) > 3 else 24
Y = (np.arange(H) + .5) / H; DY = 1 / H; D = Y[:, None] - Y; TILT = 1.5

def level(x, z, y):
    L = .3 + y; a, b = (x * L)**2, (z * L)**2                      # sizes and strength change with height
    return np.sqrt(L**2 / (1 + a + b / 9)**(4 / 3) * (1 + 3 * np.exp(-a / 1.3 - (np.log((b + .05) / 6) / 1.5)**2)) * np.exp(-np.sqrt(x**2 + z**2) * 8 / KMAX * (.6 + .4 * y)))

def C_of(x, z, t):
    """(points, H, H): positive for every wave, tilted, fading"""
    x, z = np.atleast_1d(x)[:, None], np.atleast_1d(z)[:, None]; p2 = x**2 + z**2; s = level(x, z, Y) * np.exp(-t * ((1 + p2)**(1 / 3) / (.3 + Y)**.67 + .045 * p2)) * np.exp(1j * TILT * x * Y / (1 + .2 * np.sqrt(p2)))
    m = np.sqrt(p2 + 9)[..., None] * abs(D); return s[:, :, None] * np.conj(s[:, None]) * (1 + m) * np.exp(-m)

def G_of(x, z, t):
    x, z = np.atleast_1d(x)[:, None], np.atleast_1d(z)[:, None]; p2 = x**2 + z**2; w = .03**2 + .08 * t
    f = np.exp(-t * ((1 + p2)**(1 / 3) / (.3 + Y)**.67 + .045 * p2) / 2) * np.exp(1j * TILT * t * x * Y / (1 + .2 * np.sqrt(p2)))
    return f[:, :, None] * np.conj(f[:, None]) * np.exp(-D**2 / w) / np.sqrt(np.pi * w) * np.exp(-(p2 / (.75 * KMAX)**2)**4)[..., None]

def close(gain, loss, Gk, Ck):
    """net at (y, y): over heights y', gain(y,y') G_k(y,y')^* - loss(y,y') C_k(y',y); C_k(y',y) = C_k(y,y')^*"""
    g, l = (gain * np.conj(Gk)).sum(-1).real * DY, (loss * np.conj(Ck)).sum(-1).real * DY; return g - l, g

def brute(ks, t, nr, na, block=1024):
    x, w = np.polynomial.legendre.leggauss(nr); T = np.arcsinh(1.5 * KMAX / .3); s = (x + 1) / 2 * T; rho = .3 * np.sinh(s); wr = w / 2 * T * .3 * np.cosh(s) * rho
    ph = (np.arange(na) + .5) * 2 * np.pi / na; cx, cz = (rho[:, None] * np.cos(ph)).ravel(), (rho[:, None] * np.sin(ph)).ravel(); wt = np.repeat(wr * 2 * np.pi / na, na)
    gain, loss = np.zeros((2, len(ks), H, H), complex)
    for a in range(0, len(cx), block):
        px, pz, w_ = cx[a:a + block], cz[a:a + block], wt[a:a + block]; Cp, Gp = C_of(px, pz, t), G_of(px, pz, t)
        for i, (kx, kz) in enumerate(ks):
            qx, qz = kx - px, kz - pz; p4, q4 = (px**2 + pz**2)**2, (qx**2 + qz**2)**2; c = w_ * q4 / (p4 + q4 + 1e-300) * (kx * pz - kz * px)**2 / (kx**2 + kz**2); u = c > 1e-13 * c.max()
            Cq, Gq = C_of(qx[u], qz[u], t), G_of(qx[u], qz[u], t)
            gain[i] += 2 * np.einsum("p,pab,pab->ab", c[u], Cp[u], Cq); loss[i] += np.einsum("p,pab,pab->ab", c[u], Cp[u], Gq) + np.einsum("p,pab,pab->ab", c[u], Cq, Gp[u])
    return gain, loss

def fast(ps, t, at):
    k = ps.ax.k; n = len(k); KX, KZ = (q[:, None, :] for q in np.meshgrid(k, k, indexing="ij")); nodes = lambda f: f(np.repeat(k, n), np.tile(k, n), t).reshape(n, n, H * H).transpose(0, 2, 1)
    C, G = nodes(C_of), nodes(G_of); k2 = KX**2 + KZ**2 + 1e-300; res = []
    c = [ps.forward(KZ**2 * C, "C"), ps.forward(KX**2 * C, "C"), ps.forward(KX * KZ * C, "C", -1)]
    for X, kind in ((C, "C"), (G, "G")):
        x = ps.forward(X, kind); res.append((KX**2 * ps.backward(c[0] * x, kind) + KZ**2 * ps.backward(c[1] * x, kind) - 2 * KX * KZ * ps.backward(c[2] * x, kind, -1)) / k2)
    i, j = at.T; return res[0][i, :, j].reshape(-1, H, H), res[1][i, :, j].reshape(-1, H, H)

if __name__ == "__main__":
    n, rs = int(sys.argv[1]), [int(r) for r in sys.argv[2].split(",")]; T0 = time.time(); axes = [Axis(n, KMAX, r) for r in rs]; k = axes[0].k
    I, J = np.meshgrid(range(n), range(n), indexing="ij"); m = np.hypot(k[I], k[J]); ok = (m > 0) & (m < KMAX / 2); at = np.c_[I[ok], J[ok]][np.random.default_rng(5).permutation(ok.sum())]; b = thirds(m[at[:, 0], at[:, 1]], .3, KMAX / 2); at = np.concatenate([at[b == q][:5] for q in range(3)]); ks = k[at]; band = np.repeat(range(3), 5)
    tri = lambda v: [v[:, q].T for q in np.array_split(range(H), 3)]   # thirds of heights
    tot = {}
    for t, lw in zip(TAUS, LW):
        Ck, Gk = C_of(*ks.T, 0 * t), G_of(*ks.T, t); Ck = C_of(*ks.T, t)
        for nm, (g, l) in [("ref", brute(ks, t, 64, 72)), ("half", brute(ks, t, 48, 56))] + [((ax.r, d), fast(PairSum(ax, dtype=d), t, at)) for ax in axes for d in (np.float64, np.float32)]:
            net, gr = close(g, l, Gk, Ck); tot.setdefault(nm, [0, 0]); tot[nm][0] = tot[nm][0] + lw * net; tot[nm][1] = tot[nm][1] + lw * gr
    R = tri(tot["ref"][0]); size = lambda v: np.array([[np.sqrt(np.mean(v[h][:, band == b]**2)) for b in range(3)] for h in range(3)])
    print(f"n {n}, {H} heights, net summed over ages; rows: thirds of heights from the wall, columns: small to large waves\ngain over net\n", np.round(size(tri(tot["ref"][1])) / size(R), 1))
    for nm, v in tot.items():
        if nm != "ref": e = 100 * size([a - b for a, b in zip(tri(v[0]), R)]) / size(R); print("reference against itself" if nm == "half" else f"r {nm[0]} {nm[1].__name__}", "worst %.3f%%" % e.max(), np.round(e, 3).tolist())
    print("wall %.0f s" % (time.time() - T0))
