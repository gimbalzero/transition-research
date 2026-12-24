"""Exploration, screen-grade, paper only, no data.   Page: reports/turbmom_ops/ideas/v2_equation_3.md.
PART 1. The Kolmogorov constant of the size-change rate (ideas/v2_size_change.md), redone from an own closed formula instead of the inventor's vectors: with k = 1, q = k + p,
    sum over directions of |P_q[(k.a)u - (u.a)k]|^2 = 2 + s^2 - s^2 sq^2 - cq^2 (2 - s^2) - 2 c cq (p^.q^ - c cq),   c, s = cos, sin(k,p);  cq, sq = cos, sin(k,q),
halved for one swirl, times (ln q)^2, E(p)/(4 pi p^2) d3p and the joint memory 1/(h_k + h_p + h_q).  Demand: 2.07 (the inventor's) within 1%.
PART 2. An exact fact.  When nothing varies along the flow (all waves have k1 = 0), the cross-flow motion (v, w) obeys its own equation; the streamwise velocity u is carried along and can't act back, with
any shear dU/dy.  Demand: a field with energy in u only gives nothing to v, w, through the exchange  A^T B(A u, A u)  of a triad.  Tested for
    (a) plain memory, A = exp(-s h) with one rate per wave;   (b) memory with the exact shear in it, A = exp(s(L - h));
    (c) memory with the size-change rate, A = exp(-s H), H a matrix, surroundings with a shear stress (made-up moments uu 4, vv 1, ww 2, uv -0.8);  (d) as (c) without shear stress."""
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np  # noqa: E402
import scipy.linalg as sl  # noqa: E402

FLUX = 0.3433 / 1.3428 ** 2  # exact flux formula: energy passed down = FLUX Ko^2 / A (turbmom_v2_tearing_rate.py)


def ko(n):
    g, w = np.polynomial.legendre.leggauss(n)
    x, wx = (g + 1) / 2, w / 2
    tot = 0
    for inv in (False, True):
        t, dt = x ** 3, 3 * x ** 2 * wx
        p, dp = (1 / t, dt / t ** 2) if inv else (t, dt)
        c, dc = -1 + 2 * x ** 3, 6 * x ** 2 * wx
        P, C = np.meshgrid(p, c, indexing="ij")
        q = np.sqrt(1 + P * P + 2 * P * C)
        cq, pq, s2 = (1 + P * C) / q, (P + C) / q, 1 - C * C
        m = 2 + s2 - s2 * (1 - cq ** 2) - cq ** 2 * (2 - s2) - 2 * C * cq * (pq - C * cq)
        tot += (np.outer(dp, dc) / 2 * P ** (-5 / 3) * m / 2 * np.log(q) ** 2 / (1 + P ** (2 / 3) + q ** (2 / 3))).sum()
    # A = Ko tot / A and 1 = FLUX Ko^2 / A
    Ko = (tot / FLUX ** 2) ** (1 / 3)
    return Ko


K = [ko(n) for n in (64, 128)]
print("PART 1: Ko = %.3f (coarse %.3f), inventor's 2.07:" % (K[1], K[0]), "agrees" if abs(K[1] / 2.07 - 1) < 0.01 else "DISAGREES")

rng = np.random.default_rng(5)
P = lambda k: np.eye(3) - np.outer(k, k) / (k @ k)
ks = [np.array([0, 1.0, 2.0]), np.array([0, 1.5, -3.5])]
ks.append(-ks[0] - ks[1])


def exchange(A, us):
    """what each wave receives from the conjugates of the other two"""
    v = [a @ u for a, u in zip(A, us)]
    out = []
    for i in range(3):
        j, l = (i + 1) % 3, (i + 2) % 3
        kj, kl, vj, vl = -ks[j], -ks[l], v[j].conj(), v[l].conj()
        out.append(A[i].T @ (P(ks[i]) @ (-1j * ((vj @ kl) * vl + (vl @ kj) * vj))))
    return out


def size_rate(k, R, n=20000):
    """<C^T C> for stirring waves of the size of k, all directions, moments R projected; unit scale"""
    r = np.random.default_rng(6)
    p = r.normal(size=(n, 3))
    p *= np.linalg.norm(k) * np.exp(r.uniform(-1, 1, n))[:, None] / np.linalg.norm(p, axis=1)[:, None]
    H = np.zeros((3, 3))
    Lc = np.linalg.cholesky(R)
    a = np.einsum("nij,nj->ni", np.eye(3) - p[:, :, None] * p[:, None] / (p ** 2).sum(1)[:, None, None], r.normal(size=(n, 3)) @ Lc.T)
    q = k + p
    Pq = np.eye(3) - q[:, :, None] * q[:, None] / (q ** 2).sum(1)[:, None, None]
    M = (a @ k)[:, None, None] * np.eye(3) - k[None, :, None] * a[:, None, :]
    C = np.log(np.linalg.norm(q, axis=1) / np.linalg.norm(k))[:, None, None] * (Pq @ M @ P(k))
    H = np.einsum("nji,njl->il", C, C) / n
    return H / (np.trace(H) / 2)


def leak(A):
    us = [np.array([rng.normal() + 1j * rng.normal(), 0, 0]) for _ in ks]
    # one wave also carries cross-flow motion, otherwise u-only fields do nothing at all to each other; what u adds to the others' cross-flow motion is the leak
    e = np.cross(ks[0], [1, 0, 0]) / np.linalg.norm(ks[0])
    base = [e * (1 + 0.5j), 0 * e, 0 * e]
    full = exchange(A, [b + u for b, u in zip(base, us)])
    none = exchange(A, base)
    return max(np.abs((f - g)[1:]).max() for f, g in zip(full, none)) / max(np.abs(f[0]) for f in full)


S = 3.0
Lsh = np.zeros((3, 3))
Lsh[0, 1] = -S
R0 = np.diag([4.0, 1, 2])
R1 = R0.copy()
R1[0, 1] = R1[1, 0] = -0.8
s = 0.3
forms = {"(a) plain": [np.exp(-s * np.linalg.norm(k) ** (2 / 3)) * np.eye(3) for k in ks],
         "(b) exact shear in the memory": [sl.expm(s * (Lsh - np.linalg.norm(k) ** (2 / 3) * np.eye(3))) for k in ks],
         "(c) size change, sheared surroundings": [sl.expm(-s * size_rate(k, R1)) for k in ks],
         "(d) size change, no shear stress": [sl.expm(-s * size_rate(k, R0)) for k in ks]}
print("PART 2: what streaks feed into the cross-flow motion, over what they receive (exact: 0)")
for name, A in forms.items():
    v = leak(A)
    print("   %-40s %8.4f  %s" % (name, v, "holds" if v < 1e-10 else "FAILS" if v > 0.01 else "small, not zero"))
