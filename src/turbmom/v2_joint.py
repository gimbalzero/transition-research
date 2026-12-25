"""Form 1c (reports/turbmom_ops/pieces/exact_motion/page.md): survivors are changed as little as possible in energy so that no more is left of them than is there.
Research code, screen-grade.  One convex problem fixes the map, for matrices of any size:
    M minimises  tr(S M) + tr(R M^-1)  over 0 < M <= 1.
With F an orthonormal basis of the directions that are cut, S_F = F^H S F, R_F = F^H R F:  M = 1 - F (1 - T) F^H,  T S_F T = R_F."""
import numpy as np

from .v2_alive import dag
from .v2_capped import Capped, across

I2 = np.eye(2)


def geometric(R, S):
    """2 x 2: the positive T with T S T = R, no inverse of S"""
    dr, ds = (np.sqrt(np.maximum(np.linalg.det(x).real, 1e-300)) for x in (R, S))
    adj = np.stack([S[..., 1, 1], -S[..., 0, 1], -S[..., 1, 0], S[..., 0, 0]], -1).reshape(S.shape)
    Z = adj / ds[..., None, None] + R / dr[..., None, None]
    z = 2 + np.einsum("...ab,...ba->...", S, R).real / (dr * ds)
    return (np.sqrt(dr / ds) / np.sqrt(z))[..., None, None] * Z


def lowest(A):
    """unit eigenvector of the lower eigenvalue, 2 x 2"""
    return np.linalg.eigh(A)[1][..., 0]


def joint_map(R, S, floor):
    """2 x 2; R [wave], S [age, wave].  Nothing where S <= R; else one direction cut (a root in t = the factor left there), or both"""
    e, v = np.linalg.eigh(R)
    e = np.maximum(e, floor)
    R = np.broadcast_to((v * e[:, None]) @ dag(v), S.shape)
    b = (v / np.sqrt(e)[:, None]) @ dag(v)
    top = np.linalg.eigvalsh(b @ S @ b)[..., -1]
    M = np.broadcast_to(I2 + 0j, S.shape).copy()
    i = top > 1
    if i.any():
        r, s = R[i], S[i]
        val = lambda A, f: np.einsum("na,nab,nb->n", f.conj(), A, f).real
        lo, hi = np.full(len(r), -40.0), np.zeros(len(r))                 # log of t; F(t) = f.R f - t^2 f.S f with f the lowest direction of R - t S
        for _ in range(60):
            mid = (lo + hi) / 2
            t = np.exp(mid)
            f = lowest(r - t[:, None, None] * s)
            up = val(r, f) > t * t * val(s, f)
            lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
        t = np.exp((lo + hi) / 2)
        f = lowest(r - t[:, None, None] * s)
        g = np.stack([-f[:, 1].conj(), f[:, 0].conj()], 1)                # across f
        one = I2 - (1 - t)[:, None, None] * f[:, :, None] * f[:, None, :].conj()
        M[i] = np.where((val(r, g) >= val(s, g))[:, None, None], one, geometric(r, s))
    f = (abs(M) ** 2).sum((-1, -2))
    size = np.sqrt(f / 2 + np.sqrt(np.maximum(f ** 2 / 4 - abs(np.linalg.det(M)) ** 2, 0)))
    return M / np.maximum(size, 1)[..., None, None], top.max(), size.max()


def joint_any(R, S, steps=200000, tol=1e-11):
    """any size, one pair: accelerated ascent of the dual, M = (1 + Lam)^-1, Lam >= 0; stops on the gap between both problems.  Slow; a check, not a wall program"""
    n, c = len(R), 0.5 / np.linalg.norm(S, 2)
    Lam = Y = np.zeros((n, n), complex)
    q, scale = 1.0, np.trace(S).real
    I = np.eye(n)
    for i in range(steps):
        M = np.linalg.inv(I + Y)
        w, v = np.linalg.eigh(Y + c * (M @ S @ M - R))
        new = (v * np.maximum(w, 0)) @ dag(v)
        if np.vdot(Y - new, new - Lam).real > 0:
            q = 1.0                                                       # restart
        q1 = (1 + np.sqrt(1 + 4 * q * q)) / 2
        Y, Lam, q = new + (q - 1) / q1 * (new - Lam), new, q1
        if i % 200 == 0:
            M = np.linalg.inv(I + Lam)
            miss = M @ S @ M - R
            if max(np.linalg.eigvalsh(miss)[-1], abs(np.trace(Lam @ miss))) < tol * scale:
                break
    return np.linalg.inv(I + Lam), i


class Joint(Capped):
    """form 1b's class with the map of form 1c"""
    def cap(self, R, k):
        E = across(k)
        i, j = np.where(~self.flip)[0], np.where(self.flip)[0]
        e, Et = E[i], np.swapaxes(E[i], 1, 2)
        total = max(np.einsum("waa->", R).real, 1e-300)
        m, c, s = joint_map(Et @ (R[i] / total) @ e, Et @ (self.S[:, i] / total) @ e, 1e-15 / self.box.W)
        self.top, self.size = max(self.top, c), max(self.size, s)
        M = np.empty_like(self.S)
        M[:, i] = e @ m @ Et
        M[:, j] = M[:, self.box.mirror[j]].conj()
        return M
