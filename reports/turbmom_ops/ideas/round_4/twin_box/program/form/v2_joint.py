"""Form 1c (reports/turbmom_ops/pieces/exact_motion/page.md): survivors are changed as little as possible in energy so that no more is left of them than is there.
Research code, screen-grade.  One convex problem fixes the map, for matrices of any size:
    M minimises  tr(S M) + tr(R M^-1)  over 0 < M <= 1.
With F an orthonormal basis of the directions that are cut, S_F = F^H S F, R_F = F^H R F:  M = 1 - F (1 - T) F^H,  T S_F T = R_F."""
import numpy as np

from .v2_alive import dag, proj
from .v2_capped import Capped, across

I2 = np.eye(2)


def geometric(R, S):
    """2 x 2: the positive T with T S T = R, no inverse of S"""
    dr, ds = (np.sqrt(np.maximum(np.linalg.det(x).real, 1e-300)) for x in (R, S))
    adj = np.stack([S[..., 1, 1], -S[..., 0, 1], -S[..., 1, 0], S[..., 0, 0]], -1).reshape(S.shape)
    Z = adj / ds[..., None, None] + R / dr[..., None, None]
    z = 2 + np.einsum("...ab,...ba->...", S, R).real / (dr * ds)
    return (np.sqrt(dr / ds) / np.sqrt(z))[..., None, None] * Z


def parts(A):
    """2 x 2: A = (a0 + a . sigma), as real numbers"""
    return (A[..., 0, 0].real + A[..., 1, 1].real) / 2, np.stack([A[..., 1, 0].real, A[..., 1, 0].imag, (A[..., 0, 0].real - A[..., 1, 1].real) / 2], -1)


def one_cut(r, s):
    """the direction f and factor t with f the lowest direction of r - t s and f.r f = t^2 f.s f.  Root in log t: false position, halving when it stalls.
    Returns t, f f^H, and whether r - s leaves room across f"""
    (r0, rv), (s0, sv) = parts(r), parts(s)

    def at(x):
        t = np.exp(x)
        a = rv - t[:, None] * sv
        n = -a / np.maximum(np.sqrt((a * a).sum(1)), 1e-300)[:, None]     # f f^H = (1 + n . sigma)/2
        fr, fs = r0 + (rv * n).sum(1), s0 + (sv * n).sum(1)
        return np.log(np.maximum(fr, 1e-300) / np.maximum(fs, 1e-300)) / 2 - x, n
    lo, hi = np.full(len(r), -40.0), np.zeros(len(r))
    flo, fhi = at(lo)[0], at(hi)[0]
    x = hi
    for i in range(80):
        x = (lo * fhi - hi * flo) / np.where(fhi != flo, fhi - flo, 1)
        x = np.where((x > lo) & (x < hi) & (i % 3 < 2), x, (lo + hi) / 2)
        f, n = at(x)
        up = f > 0
        lo, flo, hi, fhi = np.where(up, x, lo), np.where(up, f, flo), np.where(up, hi, x), np.where(up, fhi, f)
        if (np.minimum(abs(f), hi - lo) < 1e-14).all():
            break
    P = np.empty(r.shape, complex)
    P[:, 0, 0], P[:, 1, 1] = (1 + n[:, 2]) / 2, (1 - n[:, 2]) / 2
    P[:, 1, 0] = (n[:, 0] + 1j * n[:, 1]) / 2
    P[:, 0, 1] = P[:, 1, 0].conj()
    room = r0 - (rv * n).sum(1) >= s0 - (sv * n).sum(1)
    return np.exp(x), P, room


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
        t, P, room = one_cut(r, s)
        M[i] = np.where(room[:, None, None], I2 - (1 - t)[:, None, None] * P, geometric(r, s))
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


def classes(box, k):
    """streaks with |k| <= 1.5, streaks above, other waves with |k| <= 1.5, others above: [4, wave]"""
    streak, large = box.k0[:, 0] == 0, (k * k).sum(1) <= 2.25 + 1e-9
    return np.array([streak & large, streak & ~large, ~streak & large, ~streak & ~large])


def look(form, R, k):
    """at the averages R: [energy, exchange with the cap, without it, survivors the cap takes (sum over ages times step)] by class and uu, vv, ww: [4, 4, 3]"""
    b, B, M = form.box, form.box.coef(k), form.cap(R, k)
    new = 0.5 * b.source(B, R)
    X = [b.receive(B, form.dt * (new + T.sum(0))) for T in (form.legs(M, form.T), form.legs(proj(k)[None] + 0j, form.free.sum(0)[None]))]
    P = proj(k)
    took = form.dt * (P @ form.S @ P - M @ form.S @ dag(M)).sum(0)
    c = classes(b, k)
    return np.array([[np.einsum("waa->wa", x).real[q].sum(0) for q in c] for x in (R, *X, took)])


class Watched(Joint):
    """form 1c with a record of what the cap does, one entry per step"""
    def begin(self, box, dt):
        super().begin(box, dt)
        self.watch = np.zeros((0, 4, 4, 3))

    def advance(self, R, k, kmid, dt):
        if not self.first:
            self.watch = np.concatenate([self.watch, look(self, R, k)[None]])
        super().advance(R, k, kmid, dt)
