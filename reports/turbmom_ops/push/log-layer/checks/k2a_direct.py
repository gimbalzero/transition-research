"""K2(a), my own second way: the tensors of single height pairs by a direct sum over partners (formulas at every point, two polar nets around p = 0 and q = 0, kernels of pressure written out) against the program's.
Shares with the program only the formulas of the averages.  The loss isn't compared here: the projector holds a delta function, which has no value at a point; K5 (energy) ties loss to gain.  usage: k2a_direct.py d step nt dp far"""
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

import k2a
from k2a import T3, TAU, Heights, Pairs  # noqa: F401
from made_up import cut, fade, fields, shares
from turbmom.loglayer import SYM, frames


def smooth(t):
    """factors on W_j that make the averages smooth across k_z = 0 and k_x = 0 (option `smooth`; not the problem of made_up.md)"""
    return np.array([np.sin(t), np.sin(2 * t), 1 + 0 * t, np.sin(2 * t)])


def avg(px, pz, y, yy, k, slopes):
    """R_p (or <d_i a_j d_m a_n*>) at (y, y') in the lab frame [.., p], cut included, no memory"""
    p, t = np.hypot(px, pz), np.arctan2(pz, px)
    neg = t < 0
    t = np.where(neg, t + np.pi, t)
    f, d = fields(p * y)
    g, e = fields(p * yy)
    Q = frames(t)[0]
    v = lambda f: np.einsum("pmc,jcp->jmp", Q, f)
    if not slopes:
        R = np.einsum("jp,jmp,jnp->mnp", shares(t), v(f), v(g).conj()) * cut(p / k) / p**2
    else:
        w = np.array([np.cos(t), 0 * t, np.sin(t)])
        s = lambda f, d: np.einsum("ip,jmp->jimp", 1j * w, v(f)) + np.einsum("i,jmp->jimp", [0, 1.0, 0], v(d))
        R = np.einsum("jp,jimp,jlnp->imlnp", shares(t), s(f, d), s(g, e).conj()) * cut(p / k)
    return np.where(neg, R.conj(), R), p


def green(q, y, yy, ders):
    """(-Laplace)^-1, zero gradient at the wall; derivatives: how often in y, in y'"""
    a, b = ders
    s = np.sign(y - yy)
    return ((-s) ** a * s**b * q ** (a + b) * np.exp(-q * abs(y - yy)) + (-1.0) ** (a + b) * q ** (a + b) * np.exp(-q * (y + yy))) / (2 * q)


def answer(qx, qz, y, yy):
    """u_a(y) of wave q after a unit symmetric flux (n l) at y', projector only, y and y' apart"""
    q = np.hypot(qx, qz)
    o = np.zeros((3, 6, len(q)), complex)
    fac = {0: 1j * qx, 2: 1j * qz}
    for a in range(3):
        for c, (n, l) in enumerate(SYM):
            z, m = (fac[a], 0) if a != 1 else (1, 1)
            mm = 0
            for j in (n, l):
                if j == 1:
                    mm += 1
                else:
                    z = z * np.conj(fac[j])
            o[a, c] = -z * green(q, y, yy, (m, mm))
    return o


def nets(kx, kz, n):
    """points and weights: polar around 0 and around k, shared by a smooth partition"""
    x, w = np.polynomial.legendre.leggauss(n)
    edges = np.linspace(np.log(1e-4), np.log(60), 9)
    l = np.concatenate([(a + b) / 2 + (b - a) / 2 * x for a, b in zip(edges[:-1], edges[1:])])
    wl = np.concatenate([(b - a) / 2 * w for a, b in zip(edges[:-1], edges[1:])])
    na = 12 * n
    t = 2 * np.pi * (np.arange(na) + 0.5) / na
    r, T = (a.ravel() for a in np.meshgrid(np.exp(l), t, indexing="ij"))
    W = (np.exp(2 * l) * wl)[:, None].repeat(na, 1).ravel() * 2 * np.pi / na
    x, z = r * np.cos(T), r * np.sin(T)
    share = lambda x, z: (((x - kx) ** 2 + (z - kz) ** 2) ** 2) / ((x**2 + z**2) ** 2 + ((x - kx) ** 2 + (z - kz) ** 2) ** 2)
    s = W * share(x, z)
    return np.r_[x, kx - x], np.r_[z, kz - z], np.r_[s, s]


def direct(eta, ratio, t, tau, n):
    """height pair (1, ratio), wave k = eta at angle t, age tau / k: gain, loss, fading in the lab frame"""
    kx, kz, y, yy = eta * np.cos(t), eta * np.sin(t), 1.0, ratio
    px, pz, w = nets(kx, kz, n)
    qx, qz = kx - px, kz - pz
    Cp, p = avg(px, pz, y, yy, eta, False)
    Cq, q = avg(qx, qz, y, yy, eta, False)
    ap, aq = fade(p * tau / eta), fade(q * tau / eta)
    F = np.array([[((Cp[m, n_] * Cq[a, b] + Cp[m, b] * Cq[a, n_]) * ap * aq * w).sum() for n_, b in SYM] for m, a in SYM])
    K = answer(qx, qz, y, yy) * aq
    from turbmom.loglayer import IDX
    S = np.array([[2 * sum(((Cp[m, l] * K[a, IDX[l, e]] + Cp[a, l] * K[m, IDX[l, e]]) * ap * w).sum() for l in range(3)) for e in range(3)] for m, a in SYM])
    D, p = avg(px, pz, y, yy, eta, True)
    J = (1 - np.exp(-0.6 * p * tau / eta)) / (0.6 * p)
    H = np.einsum("ijmnp,p->jimn", D, green(q, y, yy, (0, 0)) * J * w)          # slope (j i) of f; m n still of a
    return F, S, np.moveaxis(H, (0, 1, 2, 3), (0, 1, 3, 2))


if __name__ == "__main__":
    d, step, nt, dp, far = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
    h = Heights(0.02, 50.0, d, step)
    P = k2a.P = Pairs(h, nt, dp=dp, far=far, tout=T3, mirror=False, plow=1.5e-4)
    k2a.K0 = P.answer(np.broadcast_to(np.eye(h.n) + 0j, (len(P.tin), h.n, h.n)))
    Q, Q6 = frames(T3)
    print(f"net: d {d} step {step} nt {nt} dp {dp} far {far}.  Largest difference over the largest entry of the tensor")
    for eta in (0.05, 1.0, 8.0):
        i = np.argmin(abs(h.yr - eta))
        res = k2a.row(i)
        for ratio in (0.6, 1.0, 1.7):
            l = np.argmin(abs(P.ratio - ratio))
            for ti, t in ((0, T3[0]), (2, T3[2])):
                for m, tau in enumerate(TAU):
                    a, b = direct(h.yr[i], P.ratio[l], t, tau, 10), direct(h.yr[i], P.ratio[l], t, tau, 14)
                    b0 = b
                    F, S, H = (x[:, :, ti, l] for x in res[m])
                    F = Q6[ti] @ F @ Q6[ti].T / h.yr[i] ** 2
                    S = Q6[ti] @ S @ Q[ti].T * h.yr[i] ** 2
                    at = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]                       # slopes a wave k has, in its frame
                    G = np.einsum("abcd,ai,bj,cm,dn->ijmn", b[2], *[Q[ti]] * 4)
                    b = b[0], b[1], np.array([[G[s + r] for r in at] for s in at])
                    err = lambda x, z: abs(x - z).max() / abs(z).max()
                    e = [err(F, b[0]), 0, err(H, b[2])]
                    c = [err(a[0], b0[0]), err(a[2], b0[2])]
                    print(f"k y {h.yr[i]:7.3f} ratio {P.ratio[l]:.3f} t {t} age {tau}:  gain {e[0]:.1e} h {e[2]:.1e}   (direct, two nets: {c[0]:.0e} {c[1]:.0e})", flush=True)
