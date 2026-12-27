"""The nudge of every window, made again from its seed, and what exact linear motion alone does to *that* nudge.
srun.py draws a window's nudge from default_rng([seed, window]) and the stored `spec`; `specd` is its stored spectrum and checks the remaking. No answer of the box is needed.
Use: the turning reading of a random nudge scatters because the nudge isn't exactly round. That part is known for each nudge and has a known mean (exact linear motion: zero at first order), so it is taken out.
This can't move the mean, whatever its weight; it only narrows the interval."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "memory-sheared"))
PLANES = ((0, 1), (1, 2), (2, 0)); BANDS = ((2.5, 5.0), (5.0, 8.0), (8.0, 12.7)); COL = (1, 2, 3)      # columns of G in srun.ED


def remake(b, seed, w, spec):
    """as srun.main: b = SBox(N, nu), spec = the window's stored energy by squared label"""
    iw = np.rint(b.k20).astype(int); cnt = np.maximum(np.bincount(iw.ravel(), (b.w * b.keep).ravel()), 1); sp = np.zeros(iw.max() + 1); sp[:len(spec)] = spec
    z = b.random(np.random.default_rng([seed, w]), lambda k: k**2) * b.rt(b.N**1.5); return (z * np.sqrt(sp / cnt)[iw]).astype(b.ct)


def pick(b):
    """indices of the stored half with 2.5 <= |k| < 12.7, their waves, weights, band"""
    kk = np.sqrt(b.k20); o = np.nonzero(b.keep & (kk >= 2.5) & (kk < 12.7)); k = b.k0[(slice(None),) + o].astype(float); s = np.sqrt((k * k).sum(0)); return o, k, np.where(k[0] == 0, 1.0, 2.0), np.digitize(s, [2.5, 5.0, 8.0, 12.7]) - 1


def carry(d, k0, S, a, c, nu, t, sub=4):
    """exact linear motion (fourth order, `sub` steps a lag) of vectors d[..., 3, wave] at every age in t"""
    def f(x, s):
        k = k0.copy(); k[c] = k0[c] - S * s * k0[a]; k2 = (k * k).sum(0); v = S * x[..., c, :]; r = 2 * k * (k[a] * v / k2)[..., None, :] - nu * k2 * x; r[..., a, :] -= v; return r
    out = [d]; x = d
    for s0, s1 in zip(t[:-1], t[1:]):
        h = (s1 - s0) / sub
        for i in range(sub): s = s0 + i * h; p = f(x, s); q = f(x + h / 2 * p, s + h / 2); u = f(x + h / 2 * q, s + h / 2); y = f(x + h * u, s + h); x = x + h / 6 * (p + 2 * q + 2 * u + y)
        out.append(x)
    return np.array(out)


def readings(dl, D, k0, w, j, a, c):
    """[lag, (trace, direction, xy, turning), band] as in srun.window, from vectors on the picked waves"""
    r = lambda x, y: (np.conj(x) * y).real; tr = r(dl, D).sum(-2); x, y = r(dl[a], D[..., c, :]), r(dl[c], D[..., a, :]); w2 = 2 * k0[a] * k0[c] / (k0**2).sum(0)
    return np.stack([np.stack([q[..., j == i] @ w[j == i] for i in range(3)], -1) for q in (tr, tr * w2, x + y, y - x)], -2)


def linear(d, geo, plane, S, nu, t):
    """first-order readings of one nudge under exact linear motion, and its unsheared viscous trace"""
    o, k0, w, j = geo; dl = d[(slice(None),) + o].astype(np.complex128); p, m = (readings(dl, carry(dl, k0, s, *plane, nu, t), k0, w, j, *plane) for s in (S, -S)); v = readings(dl, carry(dl, k0, 0.0, *plane, nu, t), k0, w, j, *plane)
    return (p - m) / (2 * S), v[:, 0]


def expected(spec_mean, b, geo, S, nu, t):
    """the same for a perfectly round nudge with energy spec_mean / cnt a wave (cubic rest and finite S included); same normalisation as linear"""
    o, k0, w, j = geo; iw = np.rint(b.k20).astype(int); cnt = np.maximum(np.bincount(iw.ravel(), (b.w * b.keep).ravel()), 1); q = np.rint((k0**2).sum(0)).astype(int); U = spec_mean[q] / cnt[q]; P = np.eye(3)[:, :, None] - k0[:, None] * k0[None] / (k0**2).sum(0); a, c = 0, 1; out = []
    for s in (S, -S): D = carry(np.moveaxis(P, 1, 0), k0, s, a, c, nu, t); out.append(sum(readings(np.eye(3)[i][:, None] * np.ones(len(q)), D[:, i], k0, w * U, j, a, c) for i in range(3)))
    v = sum(readings(np.eye(3)[i][:, None] * np.ones(len(q)), carry(np.moveaxis(P, 1, 0), k0, 0.0, a, c, nu, t)[:, i], k0, w * U, j, a, c) for i in range(3)); return (out[0] - out[1]) / (2 * S), v[:, 0]
