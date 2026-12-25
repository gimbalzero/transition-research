"""Exploration, screen-grade, paper only: a relation of three swirls is worn only by the part of a kick its members do not share.
Page with equations, choices and predictions, pushed before the results: reports/turbmom_ops/ideas/round_3/anselm/equations.md.
Units: Ko = 1, eps = 1, tau_l = l^(-2/3); shapes k = 1 >= p >= q.  Then Ko = (kappa theta(1,1,1) / flux^2)^(1/3), kappa = tau_1/theta(1,1,1)."""
import sys
from multiprocessing import Pool

import numpy as np
from scipy.stats import qmc

I3 = np.eye(3)
grid = lambda a, b, low=3e-3: (np.geomspace(low, 0.97, a), np.linspace(0.03, 0.97, b))
QS, SS = grid(9, 5)
n2 = lambda k: np.sum(k * k, -1)
U = lambda k: n2(k) ** (-11 / 6) / (4 * np.pi)
proj = lambda k: I3 - k[..., :, None] * k[..., None, :] / n2(k)[..., None, None]


def source(k, p, q):
    """i sigma: Gaussian source of <u_i(k) u_j(p) u_m(q)>, k+p+q=0"""
    P, u = [proj(x) for x in (k, p, q)], [U(x)[..., None, None, None] for x in (k, p, q)]

    def leg(K, Pk, Pa, Pb):  # P_iab(K) Pa_aj Pb_bm
        return np.einsum("...ij,...m->...ijm", Pk @ Pa, (K[..., None, :] @ Pb)[..., 0, :]) + np.einsum("...im,...j->...ijm", Pk @ Pb, (K[..., None, :] @ Pa)[..., 0, :])
    return (leg(k, P[0], P[1], P[2]) * u[1] * u[2] + np.einsum("...jim->...ijm", leg(p, P[1], P[0], P[2])) * u[0] * u[2]
            + np.einsum("...mij->...ijm", leg(q, P[2], P[0], P[1])) * u[0] * u[1])


def given(T, k):
    """energy received by the first member per unit time: P_iab T_iab / 2"""
    return (np.einsum("...iab,...b,...ia->...", T, k, proj(k)) + np.einsum("...iab,...a,...ib->...", T, k, proj(k))) / 2


def shape_coords(k, p, q):
    a = np.sort(np.stack([np.sqrt(n2(x)) for x in (k, p, q)], -1), -1)
    big, y, x = a[..., 2], a[..., 0] / a[..., 2], a[..., 1] / a[..., 2]
    lo = np.maximum(y, 1 - y)
    return big, y, np.clip((x - lo) / np.maximum(1 - lo, 1e-12), 0, 1)


def corners(k, p, q):
    """interpolation in (ln q, position in p): node numbers, weights, and the size factor"""
    big, y, s = shape_coords(k, p, q)
    a = np.clip((np.log(np.maximum(y, 1e-12)) - np.log(QS[0])) / np.log(QS[1] / QS[0]), 0, len(QS) - 1 - 1e-9)
    b = np.clip(np.interp(s, SS, np.arange(len(SS))), 0, len(SS) - 1 - 1e-9)
    i, j = a.astype(int), b.astype(int)
    a, b, n = a - i, b - j, len(SS)
    node = np.stack([i * n + j, (i + 1) * n + j, i * n + j + 1, (i + 1) * n + j + 1])
    return node, np.stack([(1 - a) * (1 - b), a * (1 - b), (1 - a) * b, a * b]), big ** (-2 / 3)


def theta(table, k, p, q):
    node, w, size = corners(k, p, q)
    return np.sum(table.ravel()[node] * w, 0) * size


def triad(p, q):
    c = (1 + p * p - q * q) / (2 * p)
    k, pv = np.array([0, 0, 1.0]), -p * np.array([np.sqrt(max(1 - c * c, 0)), 0, c])
    return k, pv, -k - pv


def points(ks, m, lo, seed):
    """directions and log radii around 0 and +-k_i; returns l and weight (mixture importance sampling)"""
    cen = np.array([0 * ks[0]] + [s * k for k in ks for s in (1, -1)])
    rad = np.array([1.0] + [np.linalg.norm(k) for k in ks for _ in (0, 1)])
    r0, r1 = lo * rad, 300 * np.ones(7)
    x = qmc.Sobol(4, seed=seed).random_base2(m)
    c = np.minimum((x[:, 0] * 7).astype(int), 6)
    r = r0[c] * (r1[c] / r0[c]) ** x[:, 1]
    z, f = 2 * x[:, 2] - 1, 2 * np.pi * x[:, 3]
    n = np.stack([np.sqrt(1 - z * z) * np.cos(f), np.sqrt(1 - z * z) * np.sin(f), z], -1)
    l = cen[c] + r[:, None] * n
    dens = 0
    for a in range(7):
        d = np.sqrt(n2(l - cen[a]))
        dens = dens + ((d > r0[a]) & (d < r1[a])) / (7 * 4 * np.pi * d ** 3 * np.log(r1[a] / r0[a]))
    return l, 1 / dens / len(l)


def kick(k, w, full):
    """matrix of the member k hit by w: P_k [(w.k) + full * w k^T]"""
    return proj(k) @ (np.sum(w * k, -1)[..., None, None] * I3 + full * w[..., :, None] * k[..., None, :])


def wear(args):
    """one row of the wear operator: <sigma| M[theta sigma]> / |sigma|^2 = sum over nodes of row * theta(node); also the members' own part"""
    global QS, SS
    p, q, full, m, lo, seed, (QS, SS) = args
    ks = triad(p, q)
    s0 = source(*[x[None] for x in ks])[0]
    N = np.sum(s0 * s0)
    l0, wt = points(ks, m, lo, seed)
    row, own, size = np.zeros(len(QS) * len(SS)), 0, 1.0
    home = corners(*[x[None] for x in ks])
    for sgn in (1, -1):
        l = sgn * l0
        g = wt * U(l) * n2(l) ** (-1 / 3) / 2 / N
        e1 = np.cross(l, np.array([0.36, 0.48, 0.8]))
        e1 /= np.sqrt(n2(e1))[:, None]
        e2 = np.cross(l, e1) / np.sqrt(n2(l))[:, None]
        for w in (e1, e2):
            K = [kick(k, w, full) for k in ks]
            for i in range(3):
                s = np.moveaxis(s0, i, 0).reshape(3, 9)
                own += np.sum(g[:, None, None] * (K[i] @ kick(ks[i] - l, w, full)) * (s @ s.T))
            for i, j, r in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
                k3 = ks[i] - l, ks[j] + l, np.broadcast_to(ks[r], l.shape)
                S = np.einsum("nia,ijm->najm", K[i], np.transpose(s0, (i, j, r)))
                S = np.einsum("njb,najm->nabm", K[j], S)
                node, wn, size = corners(*k3)
                x = 2 * g * size * np.sum(source(*k3) * S, (1, 2, 3))
                np.add.at(row, node, wn * x)
    np.add.at(row, home[0][:, 0], home[1][:, 0] * home[2][0] * own)
    return row, own


def shapes():
    return [(max(q, 1 - q) + s * (1 - max(q, 1 - q)), q) for q in QS for s in SS]


def flux(th, n=140):
    """energy handed down per unit time, and the exchange-weighted mean of theta over triads that hold the wave 1"""
    x, wx = np.polynomial.legendre.leggauss(n)
    lq, wq = (x - 1) / 2 * np.log(1e4), wx / 2 * np.log(1e4)
    tot = num = den = 0
    for a, wa in zip(np.exp(lq), wq):
        lo = max(a, 1 - a)
        p = lo + (1 - lo) * (x + 1) / 2
        w = wa * a * wx * (1 - lo) / 2 * 16 * np.pi ** 2 * p * a
        v = np.array([triad(b, a) for b in p])
        k = [v[:, i] for i in range(3)]
        T = source(*k) * th(*k)[:, None, None, None]
        t = [given(T, k[0]), given(np.transpose(T, (0, 2, 1, 3)), k[1]), given(np.transpose(T, (0, 3, 1, 2)), k[2])]
        tot += np.sum(w * (t[1] * np.log(p) + t[2] * np.log(a)))
        size = w * sum(abs(y) for y in t)
        for z in (np.ones_like(p), p, a * np.ones_like(p)):  # triad rescaled so that this member has size 1; exchange per ln(size) is scale-free
            num += np.sum(size * th(*k) * z ** (2 / 3))
            den += np.sum(size)
    return tot, num / den


def solve(full, pool, m, lo=1e-3, seed=1):
    out = pool.map(wear, [(p, q, full, m, lo, seed, (QS, SS)) for p, q in shapes()], chunksize=1)
    M = np.array([r for r, _ in out])
    return np.linalg.solve(M, np.ones(len(M))).reshape(len(QS), len(SS)), M.sum(1).reshape(len(QS), len(SS))


if __name__ == "__main__":
    full_run = "quick" not in sys.argv
    v = triad(0.8, 0.5)
    T = source(*[x[None] for x in v])
    t = [given(np.transpose(T, o), x)[0] for o, x in zip(((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)), v)]
    print(f"energy of one triad, sum over members / largest: {abs(sum(t)) / max(map(abs, t)):.0e}")
    mu = lambda *k: 1 / sum(np.sqrt(0.75) * n2(x) ** (1 / 3) for x in k)
    f, _ = flux(mu)
    print(f"check a: published triad time, lambda / Ko^(3/2) = {f:.4f}  (published 0.218)")
    with Pool(4) as pool:
        for lo, sd in ((1e-3, 3), (1e-3, 4), (1e-4, 3)):
            r = pool.map(wear, [(p, q, a, 15, lo, sd, (QS, SS)) for a in (0, 1) for p, q in ((0.99, 0.95), (0.8, 0.5), (0.98, 0.05))])
            print(f"check b: smallest l {lo:g}, draw {sd}: own wear " + " ".join(f"{x[1]:8.0f}" for x in r) + " | shared part taken off " + " ".join(f"{x[0].sum():7.3f}" for x in r))
        for full, name in ((0, "A, carrying"), (1, "B, carrying and stretching")):
            for m, sd, g in (((16, 1, (9, 5)), (16, 2, (9, 5)), (17, 3, (9, 5)), (16, 1, (13, 7)), (16, 1, (11, 5, 6e-4))) if full_run else ((12, 1, (9, 5)), (12, 2, (9, 5)))):
                QS, SS = grid(*g)
                table, W = solve(full, pool, m, seed=sd)
                print(f"form {name}, 2^{m} points, draw {sd}, shapes {g}: wear with equal theta {W.min():.3f} to {W.max():.3f} ({int((W <= 0).sum())} of {W.size} shapes <= 0); "
                      f"theta {table.min():.4f} to {table.max():.4f} ({int((table <= 0).sum())} <= 0)")
                th = lambda *k: theta(table, *k)
                f, mean = flux(th)
                t1 = th(*[x[None] for x in triad(1.0, 1.0)])[0]
                if "table" in sys.argv:
                    print(np.array2string(table, precision=3, suppress_small=True))
                print(f"   theta(1,1,1) {t1:.4f}, flux {f:.4f}, exchange-weighted mean {mean:.4f};  Ko: " + ", ".join(
                    f"{v} {np.cbrt(kap * t1 / f ** 2):.3f}" for v, kap in (("V1", 1.0), ("V2", 3.0), ("V3", mean / t1))))
