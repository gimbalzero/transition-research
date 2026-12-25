"""Exploration, screen-grade: what does sound do to the shear stress?  Uniform shear S = 1, uniform density, linear inviscid motion of one size |k0| = 1, round start; pressure in balance with the swirls, or none.
Page with the marks, pushed before this file: reports/turbmom_ops/pieces/heat/sound.md.
With sound (speed c = 1/m):  u' = - u_y e_x - c^2 k q,  q' = k.u,  k_y(t) = k_y0 - k_x t.   Without: the usual projection."""
from concurrent.futures import ProcessPoolExecutor

import numpy as np


def directions(n, na):
    z, w = np.polynomial.legendre.leggauss(n)
    a = 2 * np.pi * (np.arange(na) + 0.5) / na
    Z, A = np.meshgrid(z, a, indexing="ij")
    s = np.sqrt(1 - Z * Z)
    return np.stack([s * np.cos(A), Z, s * np.sin(A)], -1).reshape(-1, 3), (np.repeat(w, na) / (2 * na))


def run(m, n=72, na=144, fine=1, balanced=True, times=(2, 4, 6)):
    k0, w = directions(n, na)
    half = (k0[:, 2] > 0) & (k0[:, 1] > 0)                                             # mirror z -> -z, and k -> -k
    k0, w = k0[half], 4 * w[half]
    dt = (0.02 if m == 0 else min(0.02, 0.03 * m)) / fine                              # fine against the sound period of the wave when stretched to |k| = 6
    N = int(np.ceil(2 / dt)); dt = 2 / N
    e = np.cross(k0, [0.0, 1.0, 0.0]); e /= np.sqrt((e * e).sum(1))[:, None]
    X = np.zeros((len(w), 4, 2)); X[:, :3, 0], X[:, :3, 1] = e, np.cross(k0, e)         # columns: the two solenoidal unit starts; R = X X^T
    if m and balanced:                                                                 # c^2 q = - 2 k_x u_y / k^2, and k.u = q'
        kx, ky, uy = k0[:, :1], k0[:, 1:2], X[:, 1].copy()
        X[:, 3] = -2 * m * m * kx * uy
        X[:, :3] += k0[:, :, None] * (-8 * m * m * kx * kx * ky * uy)[:, None, :]
    c2 = 0 if m == 0 else 1 / m ** 2

    def f(t, X):
        k = k0.copy(); k[:, 1] -= k[:, 0] * t
        D = np.zeros_like(X)
        D[:, 0] = -X[:, 1]
        if m == 0:
            D[:, :3] += 2 * (k * k[:, :1] / (k * k).sum(1)[:, None])[:, :, None] * X[:, 1:2]
        else:
            D[:, :3] -= c2 * k[:, :, None] * X[:, 3:4]
            D[:, 3] = np.einsum("nk,nkj->nj", k, X[:, :3])
        return D
    out, t = [], 0.0
    for T in times:
        for _ in range(N):
            a = f(t, X); b = f(t + dt / 2, X + dt / 2 * a); c = f(t + dt / 2, X + dt / 2 * b); d = f(t + dt, X + dt * c)
            X = X + dt / 6 * (a + 2 * b + 2 * c + d); t += dt
        R = np.einsum("n,nij,nkj->ik", w, X, X)
        out.append((-R[0, 1], (R[0, 0] + R[1, 1] + R[2, 2]) / 2))
    return np.array(out)


MS = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5]


def job(a):
    return a, run(*a[0], **dict(a[1]))


if __name__ == "__main__":
    grids = {"plain": dict(), "fine": dict(n=112, na=224, fine=1.4)}
    todo = [((m,), tuple({**g, "balanced": s}.items())) for m in [0, 0.01] + MS for s in (True, False) for g in grids.values() if m or s]
    with ProcessPoolExecutor(4) as ex:
        res = dict(ex.map(job, todo))
    get = lambda m, s, g: res[((m,), tuple({**grids[g], "balanced": s or not m}.items()))]
    ref = get(0, True, "fine")
    print("without sound: -uv %s, energy %s at St 2, 4, 6" % (ref[:, 0].round(4), ref[:, 1].round(4)))
    d = lambda m, s, g: 100 * (get(m, s, g) / get(0, True, g) - 1)
    print("(0) m = 0.01 against none: worst %.3f%%:" % np.abs(d(0.01, True, "fine")).max(), "holds" if np.abs(d(0.01, True, "fine")).max() < 0.1 else "FAILS")
    for s, name in ((True, "start in balance"), (False, "start without pressure")):
        print(name)
        err = {m: np.abs(d(m, s, "fine") - d(m, s, "plain"))[:, 0].max() for m in MS}
        for m in MS:
            v = d(m, s, "fine")
            print("  m %.2f  change of stress at St 2, 4, 6: %+6.2f %+6.2f %+6.2f %%   of energy: %+6.2f %+6.2f %+6.2f %%   grids %.2f%%" % ((m,) + tuple(v[:, 0]) + tuple(v[:, 1]) + (err[m],)))
        big = {m: np.abs(d(m, s, "fine")[:, 0]).max() for m in MS}
        print("  power of m in the largest change, 0.05 to 0.2: %.2f" % np.polyfit(np.log(MS[:4]), np.log([big[m] for m in MS[:4]]), 1)[0])
        for mach, lo, hi, lim in (("Mach 1.5", 0.1, 0.25, 1.0), ("Mach 3.0", 0.15, 0.5, 2.3)):
            r = [m for m in MS if lo <= m <= hi]
            v = [big[m] for m in r]
            print("  %s, m %.2f to %.2f: change of stress %.2f to %.2f%%, limit %.1f%%:" % (mach, lo, hi, min(v), max(v), lim),
                  "unconverged" if max(err[m] for m in r) > 0.2 else "may be left out" if max(v) < lim else "open" if min(v) < lim else "too large")
