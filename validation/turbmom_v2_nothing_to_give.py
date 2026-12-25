"""Exploration, screen-grade, paper only: eighth form with its own fading, and no swirl gives away motion it doesn't have.  Page with the test, pushed before the results:
reports/turbmom_ops/ideas/v2_nothing_to_give.md.   Fading and age-by-age memory after the judge's own program (report judge/version2_equation_8_derivation.md, finding 3)."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.linalg import expm

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_v2_positivity as P  # noqa: E402

K, N, F, I2 = P.K, P.N, P.F, np.eye(2)
ti, tj, tl = P.TRI.T
q2 = ((K[:, None] + K[None]) ** 2).sum(-1)
W2 = np.where(q2 > 0, 2 / np.maximum(q2, 1e-9), 0)
pF, kF = np.einsum("pi,kia->kpa", K, F), np.einsum("ki,pia->kpa", K, F)
name = lambda t: min(tuple(sorted(t)), tuple(sorted(P.MIRROR[list(t)])))        # the same three waves, or their mirror images
GROUP = np.unique([name(t) for t in P.TRI], axis=0, return_inverse=True)[1].ravel()


def fading(R, n, ds):
    """h at the middle of each age step, from the present state; memory A from pressure alone"""
    A, h, out = np.broadcast_to(I2, (N, 2, 2)).copy(), np.zeros((N, 2, 2)), []
    for _ in range(n):
        w = W2 * np.einsum("kpa,pab,kpb->kp", kF, A @ R.real @ A.transpose(0, 2, 1), kF)
        d = ds * np.einsum("kp,kpa,kpb->kab", w, pF, pF)
        X = ds / 2 * (h + d / 2)
        out.append(h + d / 2); h = h + d
        A = np.linalg.solve(I2 + X / 2, A - X / 2 @ A)
    return np.array(out)


def exp2(X):
    t = (X[..., 0, 0] + X[..., 1, 1]) / 2
    Y = X - t[..., None, None] * I2
    d = np.sqrt((-np.linalg.det(Y)).astype(complex))
    s = np.where(abs(d) > 1e-8, np.sinh(d) / np.where(abs(d) > 1e-8, d, 1), 1)
    return (np.exp(t)[..., None, None] * (np.cosh(d)[..., None, None] * I2 + s[..., None, None] * Y)).real


source = lambda R: 2 * P.Closure.source(None, R).reshape(-1, 2, 2, 2)            # both orders of the pair


def push(G, T):
    T = np.einsum("nax,nxbc->nabc", G[ti], T)
    T = np.einsum("nby,nayc->nabc", G[tj], T)
    return np.einsum("ncz,nabz->nabc", G[tl], T)


def parts(T):
    d = np.einsum("nabc,ndbc->nad", T, P.B) * P.W[:, None, None]
    return d + d.conj().transpose(0, 2, 1)


def total(x):
    out = np.zeros((N, 2, 2), complex)
    np.add.at(out, ti, x)
    return out + out[P.MIRROR].conj()


def allowed(R, x, dt):
    """one factor per triad: takers along a direction that would run empty are turned down alike"""
    lam = np.ones(GROUP.max() + 1)
    size = np.linalg.norm(x, axis=(1, 2)).sum()
    for _ in range(500):
        y = lam[GROUP][:, None, None] * x
        w, v = np.linalg.eigh(R + dt * total(y))
        bad = (w[:, 0] < -1e-13)[ti]
        if not bad.any():
            break
        u = v[ti, :, 0]
        c = dt * np.einsum("na,nab,nb->n", u.conj(), y, u).real
        take, give = np.bincount(ti, np.where(c < 0, -c, 0), N), np.bincount(ti, np.where(c > 0, c, 0), N)
        has = np.einsum("ka,kab,kb->k", v[:, :, 0].conj(), R, v[:, :, 0]).real
        f = np.clip((has + give) / np.maximum(take, 1e-300), 0, 1) * (1 - 1e-9)
        cut = np.ones(len(lam))
        np.minimum.at(cut, GROUP[bad & (c < 0)], f[ti[bad & (c < 0)]])
        lam = lam * cut
    return y, 1 - np.linalg.norm(y, axis=(1, 2)).sum() / max(size, 1e-300)


def start(kind):
    if kind == "largest":
        R = np.array([np.eye(2, dtype=complex) * ((k @ k) <= 1.5) for k in K])
        return R / np.einsum("naa->", R).real
    if kind == "nearly largest":                                         # the judge's start: one-component, energy outside |k| = 1 smaller by 1e6
        R = P.start("one-component")
        R = R / np.einsum("naa->n", R).real[:, None, None] * np.where((K * K).sum(1) <= 1, 1, 1e-6)[:, None, None]
        return R / np.einsum("naa->", R).real
    return P.start(kind)


def run(job):
    kind, stretch, turn, ds, time, on = (*job, 5, True)[:6]
    n, L = int(round(10 / ds)), P.linear(stretch, turn)
    E = np.array([expm(l * ds / 2) for l in L])
    R, T = start(kind), np.zeros((n + 1, len(ti), 2, 2, 2), complex)
    low, energy, share, free = 0.0, 0.0, [], 0.0
    T[0] = source(R)
    for _ in range(int(round(time / ds))):
        x = parts(ds * (T.sum(0) - T[0] / 2 - T[-1] / 2))                # exchange now: all ages
        R = E @ R @ E.transpose(0, 2, 1)
        free = min(free, np.linalg.eigvalsh(R + ds * total(x)).min() * N)
        y, cut = allowed(R, x, ds) if on else (x, 0.0)
        energy = max(energy, abs(np.einsum("naa->", y).sum()) / max(np.linalg.norm(y, axis=(1, 2)).sum(), 1e-300))
        share.append(cut)
        G = exp2(ds * (L - fading(R, n, ds)))
        R = R + ds * total(y)
        R = E @ R @ E.transpose(0, 2, 1)
        for m in range(n, 0, -1):
            T[m] = push(G[m - 1], T[m - 1])
        g = np.einsum("naa->", R).real
        R, T = R / g, T / g ** 1.5
        T[0] = source(R)
        low = min(low, np.linalg.eigvalsh(R).min() * N)
    return low, energy, np.mean(share[len(share) // 2:]), max(share), free


CASES = [("round", 0, 0), ("round", 0, 3), ("round", 1, 3), ("one-component", 0, 3), ("one-component", 1, 3), ("largest", 0, 0)]

if __name__ == "__main__":
    jobs = [(*c, ds) for c in CASES for ds in (0.05, 0.1)]
    with ProcessPoolExecutor(4) as ex:
        out = dict(zip(jobs, ex.map(run, jobs)))
    ok = [True] * 4
    for c in CASES:
        a, b = out[(*c, 0.1)], out[(*c, 0.05)]
        print("%-13s %d/%d: lowest %8.1e %8.1e   share removed %5.1f%% %5.1f%%  (largest at one moment %5.1f%%)" % (*c, a[0], b[0], 100 * a[2], 100 * b[2], 100 * b[3]))
        ok[0] &= min(a[0], b[0]) > -1e-9 and max(a[1], b[1]) < 1e-12
        ok[1] &= c != ("round", 0, 0) or max(a[3], b[3]) == 0
        ok[2] &= max(a[2], b[2]) < 0.01 or abs(a[2] - b[2]) < 0.2 * max(a[2], b[2])
        ok[3] &= max(a[2], b[2]) < 0.1
    for n, (o, t) in enumerate(zip(ok, ("never negative, energy kept", "round without main flow untouched", "share settles with the step", "share removed below 10% in every case")), 1):
        print("(%d) %s:" % (n, t), "holds" if o else "FAILS")
