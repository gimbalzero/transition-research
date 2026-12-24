"""Exploration, screen-grade, paper only: weak shear on round turbulence, one-time family against exact linear motion, all triads summed.  Page with the checks, pushed before the results:
reports/turbmom_ops/ideas/v2_timed_family_shear.md"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_v2_weak_shear as ws  # noqa: E402

proj = ws.proj


def e(spec, *x):
    return np.einsum(spec, *x, optimize="greedy")


length = lambda k: np.linalg.norm(k, axis=-1)
R0 = lambda k: length(k)[:, None, None] ** (-11 / 3) * proj(k)


def coefficients(k, p, q):
    """k = p + q.  Real rates of the three members, indices in the order k, p, q; their sum vanishes on fields without divergence"""
    m = lambda a, x, y: e("nj,nil->nijl", a, y) + e("nl,nij->nijl", a, x)            # a_j P_il + a_l P_ij, already projected on a and read on two other waves
    Pk, Pp, Pq = proj(k), proj(p), proj(q)
    clean = lambda t: e("nabc,nai,nbj,ncl->nijl", t, Pk, Pp, Pq)
    bk = clean(m(k, Pk, Pk))
    bp = -clean(m(p, Pp, Pp).transpose(0, 2, 1, 3))
    bq = -clean(m(q, Pq, Pq).transpose(0, 2, 3, 1))
    return bk, bp, bq


def moved(k, G, r):
    """wave and amplitude operator after the mean flow has acted for r (first order in r)"""
    n2 = (k * k).sum(1)[:, None, None]
    return k - r * k @ G, np.eye(3) - r * G + 2 * r * e("ni,nj->nij", k, k @ G) / n2


def source(b, R):
    return e("nabc,njb,nkc->najk", b[0], R[1], R[2]) + e("nabc,nia,nkc->nibk", b[1], R[0], R[2]) + e("nabc,nia,njb->nijc", b[2], R[0], R[1])


def read(b, M):
    out = [e("nabc,nibc->nai", b[0], M), e("nabc,najc->nbj", b[1], M), e("nabc,nabk->nck", b[2], M)]
    return [x + x.transpose(0, 2, 1) for x in out]


def onetime(x, y, R):
    """bilinear one-time exchange, symmetric in the two coefficient sets; equals read(b, source(b)) when they are the same"""
    def part(x, y):
        noise = [e("nabc,nbj,nck,nijk->nai", x[0], R[1], R[2], y[0]), e("nabc,nai,nck,nijk->nbj", x[1], R[0], R[2], y[1]), e("nabc,nai,nbj,nijk->nck", x[2], R[0], R[1], y[2])]
        drain = [e("nabc,nibl,nlc,nim->nam", x[0], y[1], R[2], R[0]) + e("nabc,nijc,njb,nim->nam", x[0], y[2], R[1], R[0]),
                 e("nabc,najl,nlc,njm->nbm", x[1], y[0], R[2], R[1]) + e("nabc,nijc,nia,njm->nbm", x[1], y[2], R[0], R[1]),
                 e("nabc,najl,njb,nlm->ncm", x[2], y[0], R[1], R[2]) + e("nabc,nibl,nia,nlm->ncm", x[2], y[1], R[0], R[2])]
        return [n + (d + d.transpose(0, 2, 1)) / 2 for n, d in zip(noise, drain)]
    return [a + b for a, b in zip(part(x, y), part(y, x))]


def turn(t, A):
    return e("nabc,nia,njb,nkc->nijk", t, *A)


def first_order(waves, G, d=1e-4):
    """d/dr of both exchanges at r = 0, per triad"""
    b, R = coefficients(*waves), [R0(k) for k in waves]
    exact, timed = [], []
    for s in (d, -d):
        back = [moved(k, G, -s)[0] for k in waves]                       # where the waves were
        A = [moved(k, G, s)[1] for k in back]
        exact.append(read(b, turn(source(coefficients(*back), [R0(k) for k in back]), A)))
        ahead = [moved(k, G, s) for k in waves]                          # adjoint motion on the coefficients of the moved triad, state read here
        c = [turn(t, [a[1].transpose(0, 2, 1) for a in ahead]) for t in coefficients(*[a[0] for a in ahead])]
        timed.append(onetime(b, c, R))
    return [[(u - v) / (2 * d) for u, v in zip(*x)] for x in (exact, timed)], [read(b, source(b, R)), onetime(b, b, R)]


SHAPES = {"axial": np.diag([-0.5, -0.5, 1.0]), "plane": np.diag([1.0, -1.0, 0.0]), "turning": np.array([[0, 0.3, -0.7], [-0.3, 0, 0.5], [0.7, -0.5, 0]])}


def summed(n, shape):
    p, w = ws.grid(n)
    k = np.tile([0, 0, 1.0], (len(p), 1))
    q = k - p
    th = 1 / (1 + length(p) ** (2 / 3) + length(q) ** (2 / 3))
    first, zero = first_order((k, p, q), SHAPES[shape])
    tot = [e("n,nab->ab", w * th ** 2, x[0]) for x in first]
    if shape == "axial":
        return [t[0, 0] + t[1, 1] for t in tot]
    if shape == "plane":
        return [t[0, 0] - t[1, 1] for t in tot]
    return [abs(t[:2, :2]).max() for t in tot]


def identities():
    rng = np.random.default_rng(2)
    p, q = rng.normal(size=(2, 300, 3))
    waves = (p + q, p, q)
    b = coefficients(*waves)
    big = abs(b[0]).max()
    G = rng.normal(size=(3, 3)); G -= np.eye(3) * np.trace(G) / 3
    first, zero = first_order(waves, G)
    size = lambda x: max(abs(t).max() for t in x)
    energy = max(abs(sum(np.trace(t, axis1=1, axis2=2) for t in x) / sum(abs(np.trace(t, axis1=1, axis2=2)) for t in x)).max() for x in (*first, *zero))
    return abs(sum(b)).max() / big, size([u - v for u, v in zip(*zero)]) / size(zero[0]), energy


if __name__ == "__main__":
    s, z, en = identities()
    print("coefficients add to %.0e; (1) zero order differs by %.0e, energy %.0e:" % (s, z, en), "holds" if z < 1e-10 and en < 1e-9 else "FAILS")
    jobs = [(n, name) for name in SHAPES for n in (32, 48)]
    with ProcessPoolExecutor(4) as ex:
        val = {(name, n): v for (n, name), v in zip(jobs, ex.map(summed, *zip(*jobs)))}
    for name in SHAPES:
        for n in (32, 48):
            print("%-8s grid %d: exact motion %10.5f   one-time, timed %10.5f" % (name, n, *val[name, n]))
    scale = max(abs(val[x, 48][0]) for x in ("axial", "plane"))
    print("(2) turning over stretching %.0e:" % (max(val["turning", 48]) / scale), "holds" if max(val["turning", 48]) < 1e-6 * scale else "FAILS")
    off = max(abs(val[x, 32][i] / val[x, 48][i] - 1) for x in ("axial", "plane") for i in (0, 1))
    print("(3) grids differ by %.1f%%:" % (100 * off), "holds" if off < 0.02 else "FAILS")
    miss = [val[x, 48][1] / val[x, 48][0] - 1 for x in ("axial", "plane")]
    print("(4) one-time against exact motion: axial %+.0f%%, plane %+.0f%%, asked within 10%%:" % tuple(100 * m for m in miss), "holds" if max(map(abs, miss)) < 0.1 else "FAILS")
