"""A pair-average closure in the layer where height is the only size (reports/turbmom_ops/push/log-layer/plan.md, derivation.md).  Research code, screen-grade.

Units: |k| = 1, velocities in V, U = ln y, viscosity y e.  All waves are stretched copies of the shell |k| = 1:  R_k(y,y') = k^-2 r_t(ky,ky'),  G_k(age; y,y') = k G_t(k age; ky,ky').
Heights: an even net in x = ln y; between nodes a spline.  Unknowns of a wave: s = v/y and w = velocity across the wave, at the nodes; along the wave u_a = i dv/dy.
Below the first node a field is  constant + slope * y  (finite dissipation: no flux into the wall); above the last node it is zero.
Local frame (a, y, m): along the wave (cos t, 0, sin t), up, across (-sin t, 0, cos t).  In it the basis is the same for every direction t."""
import copy

import numpy as np
import scipy.linalg as sl
from scipy.special import loggamma
from scipy.interpolate import make_interp_spline

from .pair_sum import products

herm = lambda a: np.conj(np.swapaxes(a, -1, -2))
SYM = ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))
MULT = np.array([1, 1, 1, 2, 2, 2.0])
IDX = np.array([[0, 3, 4], [3, 1, 5], [4, 5, 2]])


class Heights:
    """net, basis, linear operators.  Step d in ln y below, `step` in y above (node number = ln y / d + y / step), so that motions of size 1/k are seen at every height.
    bottom: "slip" (constant + slope, right) or "stick" (u = 0 below the net: wrong, for a check that must fail)"""

    def __init__(self, y0=0.02, y1=30.0, d=0.1, step=0.5, degree=7, bottom="slip", through=3, reach=4.0, below=2.5):
        self.d, self.step, self.degree, self.bottom = d, step, degree, bottom
        z0 = np.log(y0) / d + y0 / step
        N = self.N = int(round(np.log(y1) / d + y1 / step - z0)) + 1
        lo, hi = int(np.ceil(reach / d)), 12
        ze = z0 + np.arange(-lo, N + hi)
        xe = self._height(ze)
        self.x, self.lo = xe[lo:lo + N], lo
        self.y = np.exp(self.x)
        X = np.zeros((len(xe), N))                                       # nodes -> longer net
        X[lo:lo + N] = np.eye(N)
        if bottom == "slip":
            f = lambda x: np.stack([1 + 0 * x, np.exp(x), x * np.exp(x)], 1)                    # constant, y, y ln y through the first nodes
            X[:lo, :through] = f(xe[:lo])[:, :through] @ np.linalg.inv(f(self.x[:through])[:, :through])
        self.sp = make_interp_spline(ze, np.eye(len(ze)), k=degree)      # c: spline coefficients; the design matrix has degree + 1 entries a row
        self.zmin, self.zmax, self.coef = ze[0], ze[-1], self.sp.c @ X   # nodal values -> spline coefficients
        self.knots = self.sp.t
        zf = z0 + 0.5 * np.arange(-2 * (lo - 1), 2 * (N + hi - 2))       # nodes and midpoints: exact for products of two fields
        self.pts = {}
        for name, z, dz in (("fine", zf, 0.5), ("node", ze[1:-1], 1.0)):
            x = self._height(z)
            y = np.exp(x)
            w = y * dz / (1 / d + y / step)
            w[0] = y[0] * dz * d / (1 - np.exp(-dz * d))                 # all the net down to y = 0, fields constant there
            self.pts[name] = x, y, w
        x, y, w = self.pts["fine"]
        u = self._fields(y, *self.nodal(x))[0]
        M = np.einsum("cya,y,cyb->ab", u.conj(), w, u, optimize=True).real
        self.Minv = [np.linalg.inv(np.linalg.cholesky(M[b][:, b])).T for b in (slice(0, N), slice(N, None))]
        self.T = sl.block_diag(*self.Minv)                               # orthonormal coefficients -> nodal unknowns
        self.n = 2 * N
        self.u, self.S = self.fields(x)                                  # velocity [3, y, n], symmetric gradient [6, y, n], local frame
        self.w, self.yf = w, y
        self.lny = x
        xm = np.r_[x[0] - d / 2 / np.expm1(d / 2), x[1:]]                # mean of ln y over what the first point stands for
        self.adv = np.einsum("cya,y,cyb->ab", self.u.conj(), w * xm, self.u, optimize=True)
        self.lift = [np.einsum("ya,y,yb->ab", self.u[c].conj(), w / y, self.u[1], optimize=True) for c in (0, 2)]
        self.visc = 2 * np.einsum("cya,cy,cyb->ab", self.S.conj(), MULT[:, None] * w * y, self.S, optimize=True)        # nu = y
        # values times weight (and number of pairs) on the rows, what lies below the first row added to it
        x, y, w = self.pts["node"]
        i0, i1 = max(0, lo - 1 - int(np.ceil(below / d))), lo - 1 + N
        self.xr, self.yr = x[i0:i1], y[i0:i1]                            # rows of every sum over heights: the nodes and some heights below them
        self.nr = i1 - i0
        fold = lambda a: np.concatenate([(a[:, :i0 + 1] * w[:i0 + 1, None]).sum(1, keepdims=True), a[:, i0 + 1:i1] * w[i0 + 1:i1, None]], 1)
        self.GamW, self.DW = fold(self.fields(x)[1]) * MULT[:, None, None], fold(self.gradients(x))
        self.CV, self.CW = self.coef @ self.Minv[0], self.coef @ self.Minv[1]                   # orthonormal coefficients -> spline coefficients of s and w
        self.press = self._pressure()

    def _height(self, z):
        """x = ln y at node number z"""
        x = np.minimum(z * self.d, np.log(np.maximum(z * self.step, 1e-9)) if np.all(z > 0) else z * self.d)
        x = np.where(z > 1 / self.d, np.minimum(x, np.log(np.maximum(z, 1) * self.step)), x)
        for _ in range(60):
            x = x - np.clip((x / self.d + np.exp(x) / self.step - z) / (1 / self.d + np.exp(x) / self.step), -1, 1)
        return x

    def design(self, x):
        """spline functions and their first two derivatives in ln y at the heights exp(x): real [3, x, spline]; constant below the net, zero above"""
        x = np.asarray(x, float)
        y = np.exp(np.minimum(x, 20.0))
        z = x / self.d + y / self.step
        ok = z < self.zmax - 1e-9
        zz = z.clip(self.zmin, self.zmax - 1e-9)
        a, b = 1 / self.d + y / self.step, y / self.step
        I = np.eye(len(self.sp.c))
        from scipy.interpolate import BSpline
        D = [BSpline(self.knots, I, self.degree).derivative(m)(zz) if m else BSpline.design_matrix(zz, self.knots, self.degree).toarray() for m in range(3)]
        low = (z >= self.zmin)[:, None]
        return np.stack([D[0], a[:, None] * D[1] * low, (a[:, None] ** 2 * D[2] + b[:, None] * D[1]) * low]) * ok[:, None]

    def nodal(self, x):
        return self.design(x) @ self.coef

    def fields(self, x):
        u, S = self._fields(np.exp(x), *self.nodal(x))
        return u @ self.T, S @ self.T

    def gradients(self, x):
        """d_i u_j: [(aa, ay, am, ya, yy, ym), x, n]"""
        T, T1, T2 = self.nodal(x)
        Y, O = np.exp(x)[:, None], np.zeros_like(T)
        v, dv, ddv = Y * T, T + T1, (T1 + T2) / Y
        A, B = (lambda a: np.hstack([a, O])), (lambda a: np.hstack([O, a]))
        return (np.stack([A(-dv), A(1j * v), B(1j * T), A(1j * ddv), A(dv), B(T1 / Y)]) + 0j) @ self.T

    @staticmethod
    def _fields(y, T, T1, T2):
        Y = y[:, None]
        O = np.zeros_like(T)
        v, dv, ddv = Y * T, T + T1, (T1 + T2) / Y
        u = np.stack([np.hstack([1j * dv, O]), np.hstack([v, O]), np.hstack([O, T])]) + 0j
        S = np.stack([np.hstack([-dv, O]), np.hstack([dv, O]), np.hstack([O, O]), np.hstack([0.5j * (v + ddv), O]), np.hstack([O, 0.5j * T]), np.hstack([O, 0.5 * T1 / Y])]) + 0j
        return u, S

    def _pressure(self):
        """inverse of 1 - d2/dy2 with zero gradient at the wall, as a matrix between spline coefficients"""
        T, T1, _ = self.nodal(self.lny)
        D = T1 / self.yf[:, None]
        return self.coef @ np.linalg.inv((T.T * self.w) @ T + (D.T * self.w) @ D) @ self.coef.T

    def linear(self, t, e):
        """L of the wave (cos t, sin t) with viscosity e y"""
        return -1j * np.cos(t) * self.adv - np.cos(t) * self.lift[0] + np.sin(t) * self.lift[1] - e * self.visc

    def stress(self, R, t):
        """- int dy/y Re <u v>(y,y) of one direction"""
        P = np.cos(t) * self.lift[0] - np.sin(t) * self.lift[1]          # <a, e_x b_v / y>: trace with R gives int u* v / y
        return -np.einsum("ab,ba->", P, R).real

    def coefficients(self, fields):
        """projection of fields [3, fine heights, ...] (local frame) on the basis"""
        return np.einsum("cya,y,cy...->a...", self.u.conj(), self.w, fields, optimize=True)


def directions(n, sharp=0.0):
    """nodes and weights for int_0^2pi dt by the quarter circle; sharp > 0 crowds them at t = pi/2 (long streaks)"""
    x, w = np.polynomial.legendre.leggauss(n)
    x, w = (x + 1) / 2, w / 2
    if sharp:
        c = np.arcsinh(1 / sharp)                                        # pi/2 - t = pi/2 sharp sinh(c x)
        return np.pi / 2 * (1 - sharp * np.sinh(c * x)), 4 * w * np.pi / 2 * sharp * c * np.cosh(c * x)
    return np.pi / 2 * x, 4 * w * np.pi / 2


def toy(h, e, n=16, sharp=0.1):
    """J(e) of made_up.md T1"""
    y = h.yf
    amp = y * np.exp(-y)
    Q = np.exp(-(y[:, None] - y) ** 2 / 2) * amp[:, None] * amp
    B = sum(herm(h.u[c]) @ ((h.w[:, None] * Q * h.w) @ h.u[c]) for c in range(3))
    J = 0
    for t, w in zip(*directions(n, sharp)):
        L = h.linear(t, e)
        J += w * h.stress(sl.solve_continuous_lyapunov(L, -B), t)
    return J


# ---- sums over partner waves: fields on the plane of waves, nodes even in ln p and in angle
def bessel_matrix(orders, lp, lr, d, bias=1.0, taper=0.75):
    """T[n, r, p]:  int f(p) J_n(p r) p dp = T f  for f p^(2-bias) smooth in ln p (step d).  Exact up to `taper` of the net's band, fading to nothing at its edge (FFTLog without periodicity)"""
    top = np.pi / d
    m = int(np.ceil((abs(lp).max() + abs(lr).max() + 4) * top / 2)) + 80
    z, w = np.polynomial.legendre.leggauss(m)
    z, w = (z + 1) / 2 * top, w / 2 * top
    c = np.clip((z / top - taper) / (1 - taper), 0, 1)
    w = w * np.where(c <= 0, 1, np.where(c >= 1, 0, 0.5 * (1 - np.tanh(np.tan(np.pi * (np.clip(c, 1e-9, 1 - 1e-9) - 0.5)) * 1.5))))
    s = (lp[None] + lr[:, None]).ravel()
    s, back = np.unique(np.round(s, 10), return_inverse=True)
    ph = np.exp(-1j * np.outer(s, z)) * w
    q = bias + 1j * z
    U = np.array([np.exp((q - 1) * np.log(2) + loggamma((n + q) / 2) - loggamma(1 + (n - q) / 2)) for n in orders])
    K = d / np.pi * (U @ ph.T).real
    return K[:, back].reshape(len(U), len(lr), len(lp)) * np.exp((2 - bias) * lp) * np.exp(-bias * lr)[:, None]


class Waves:
    """p = exp(lp) (step d), nt directions in the quarter circle at (j + 1/2) pi / (2 nt), all with equal weight.
    A field f(p) has f(-p) = conj f(p) (real in space) and parity side = +-1 under kz -> -kz.
    forward: f -> its transform in space on nr distances and nphi directions of the half circle (real).  backward: product -> int d2p f(p) g(k - p) on the nodes lk"""

    def __init__(self, lp, nt, lk=None, dr=None, r0=None, r1=None, pad=1.5, taper=0.75, tout=None, crowd=1.0, orders=None):
        self.lp, d, self.taper = lp, lp[1] - lp[0], taper
        nodes, nt = nt, orders or nt                                     # directions of the shell, and of the even net behind the transforms
        self.nt = nt
        self.lk = lp if lk is None else lk
        dr = dr or d
        r0, r1 = r0 or 0.03 / np.exp(lp[-1]), r1 or 6 / np.exp(lp[0])
        self.lr = np.arange(np.log(r0), np.log(r1), dr)
        even = lambda n: (np.arange(n) + 0.5) * np.pi / 2 / n
        # pi/2 - t = atan(crowd tan(pi/2 - a)), a even: crowd < 1 crowds the directions at k_x = 0; between them trigonometric interpolation in a
        self.t = np.pi / 2 - np.arctan(crowd / np.tan(even(nodes)))
        self.wt = 4 * np.pi / 2 / nodes * crowd / (np.sin(even(nodes)) ** 2 + crowd**2 * np.cos(even(nodes)) ** 2)      # weights of int dt over the circle
        te, back = even(nt), np.pi / 2 - np.arctan(np.tan(np.pi / 2 - even(nt)) / crowd)
        nphi = self.nphi = int(np.ceil(pad * 2 * nt))
        phi = (np.arange(nphi) + 0.5) * np.pi / nphi
        self.A, self.B, self.C, self.D = {}, {}, {}, {}
        for side in (1, -1):
            f = np.cos if side > 0 else np.sin
            n = np.arange(2 * nt) if side > 0 else np.arange(1, 2 * nt + 1)
            ev, od = n[n % 2 == 0], n[n % 2 == 1]
            n = np.r_[ev, od]
            sg = np.r_[(-1.0) ** (ev // 2), (-1.0) ** ((od + 1) // 2)]
            # (Re, Im) on the quarter -> coefficients of cos/sin(n t); even orders are real, odd ones imaginary
            m = np.arange(2 * nodes) if side > 0 else np.arange(1, 2 * nodes + 1)
            self.A[side] = tuple(np.linalg.inv(f(np.outer(te, q))) @ f(np.outer(back, r)) @ np.linalg.inv(f(np.outer(even(nodes), r))) for q, r in ((ev, m[m % 2 == 0]), (od, m[m % 2 == 1])))
            self.B[side] = f(np.outer(phi, n)) * sg * 2 * np.pi
            wt = np.full((len(n), 1), 2.0)                               # projection on the half circle, midpoint rule
            wt[n == 0] = 1
            if nphi == 2 * nt:
                wt[n == 2 * nt] = 1
            sb = np.r_[(-1.0) ** (ev // 2), -((-1.0) ** ((od - 1) // 2))]
            self.C[side] = wt * sb[:, None] * f(np.outer(n, phi)) / nphi / (2 * np.pi)
            out = self.t if tout is None else np.asarray(tout)
            self.D[side] = f(np.outer(out, ev)), f(np.outer(out, od))
        orders = np.arange(2 * nt + 1)
        F, G = bessel_matrix(orders, lp, self.lr, d, taper=taper), bessel_matrix(orders, self.lr, self.lk, dr, taper=taper)
        self.F = {s: F[self._order(s)] for s in (1, -1)}
        self.G = {s: G[self._order(s)] for s in (1, -1)}

    def _order(self, side):
        n = np.arange(2 * self.nt) if side > 0 else np.arange(1, 2 * self.nt + 1)
        return np.r_[n[n % 2 == 0], n[n % 2 == 1]]

    def forward(self, f, side):
        """f complex [direction, p, M] -> real [phi, r, M]"""
        nodes, n, M = f.shape
        nt = self.nt
        a = np.concatenate([self.A[side][0] @ f.real.reshape(nodes, -1), self.A[side][1] @ f.imag.reshape(nodes, -1)]).reshape(2 * nt, n, M)
        g = self.F[side] @ a
        return (self.B[side] @ g.reshape(2 * nt, -1)).reshape(self.nphi, -1, M)

    def backward(self, P, side):
        M = P.shape[-1]
        a = (self.C[side] @ P.reshape(self.nphi, -1)).reshape(2 * self.nt, -1, M)
        g = self.G[side] @ a
        e, o = g[:self.nt].reshape(self.nt, -1), g[self.nt:].reshape(self.nt, -1)
        out = np.empty((len(self.D[side][0]), g.shape[1], M), complex)
        out.real, out.imag = (self.D[side][0] @ e).reshape(out.shape), (self.D[side][1] @ o).reshape(out.shape)
        return out

    # fields without the mirror symmetry: values on the half circle, directions t and then pi - t
    def forward_any(self, f):
        nt = len(self.t)
        a, b = f[:nt], f[nt:].conj()                                     # b: the field at -t
        p, q = self.forward((a + b) / 2, 1), self.forward((a - b) / 2, -1)
        return np.concatenate([p + q, p - q])

    def backward_any(self, P):
        n = self.nphi
        p, q = self.backward((P[:n] + P[n:]) / 2, 1), self.backward((P[:n] - P[n:]) / 2, -1)
        return np.concatenate([p + q, (p - q).conj()])


_Z = (1, 1, -1)                                                          # mirror across the span
SIDE_C = [_Z[i] * _Z[j] for i in range(3) for j in range(3)]
SIDE_K = [_Z[a] * _Z[l] * _Z[c] for a in range(3) for l, c in SYM]
SIDE_GAIN = [_Z[m] * _Z[a] * _Z[n] * _Z[b] for m, a in SYM for n, b in SYM]
SIDE_LOSS = [_Z[m] * _Z[a] * _Z[e] for m, a in SYM for e in range(3)]


def frames(t):
    """Q[direction, lab, local] for vectors, and the same for symmetric pairs: lab_(ij) = Q6 local_(kl), k <= l"""
    c, s, o, e = np.cos(t), np.sin(t), 0 * np.asarray(t), 1 + 0 * np.asarray(t)
    Q = np.array([[c, o, -s], [o, e, o], [s, o, c]]).transpose(2, 0, 1)
    Q6 = np.array([[Q[:, i, k] * Q[:, j, l] + (Q[:, i, l] * Q[:, j, k] if k != l else 0) for k, l in SYM] for i, j in SYM]).transpose(2, 0, 1)
    return Q, Q6


def flux_frames(Q):
    """the answer to a unit lab flux (n l) from answers to local ones"""
    return np.array([[(Q[:, i, k] * Q[:, j, l] + Q[:, i, l] * Q[:, j, k]) / 2 * m for (k, l), m in zip(SYM, MULT)] for i, j in SYM]).transpose(2, 0, 1)


class Pairs:
    """Sums over partners.  Everything is formed for the height pair (1, exp(u)) and all waves at once; stretching gives the shell:
    the pair (1, exp(u)) of a wave k is the pair (k, k exp(u)) of the shell.  The first height never carries a phase, because U(1) = 0.
    A partner of any size is read off the splines of the shell at (p, p exp(u)): no net of partners has to match the net of heights."""

    def __init__(self, h, nt, dp=0.1, plow=1.5e-3, fine=1.0, far=0.14, tout=None, mirror=True, pad=1.5, taper=0.75, dr=None, crowd=1.0, orders=None):
        self.h, self.mirror = h, mirror
        ymax = h.y[-1]
        lp = np.log(ymax) - dp * np.arange(int((np.log(ymax) - np.log(plow)) / dp) + 1)[::-1]
        self.W = Waves(lp, nt, lk=h.xr, tout=tout, pad=pad, taper=taper, dr=dr, crowd=crowd, orders=orders)
        self.p, self.lp = np.exp(lp), lp
        self.tin = self.W.t if mirror else np.r_[self.W.t, np.pi - self.W.t]
        tout = self.W.t if tout is None else np.asarray(tout)
        self.tout = tout if mirror else np.r_[tout, np.pi - tout]
        # ratios of heights: fine near 1 (as fine as the finest partner's net), `far` elsewhere
        s0 = fine / (1 / h.d + ymax / h.step)
        u0 = 12 * s0
        z = lambda u: u / far + (1 / s0 - 1 / far) * u0 * np.arctan(u / u0)
        dz = lambda u: 1 / far + (1 / s0 - 1 / far) / (1 + (u / u0) ** 2)
        top = np.log(ymax / h.y[0])
        n = np.arange(-int(z(top + 1.0)), int(z(top)) + 1)
        v = n * s0
        for _ in range(200):
            v = v - np.clip((z(v) - n) / dz(v), -0.5, 0.5)
        self.lag, self.ratio = v, np.exp(v)
        self.wlag = self.ratio / dz(v)                                   # weights of int dy'/y
        self.nl = len(v)
        # splines at (p, p ratio) and at (k, k ratio)
        self.Lp = h.design(lp)
        self.Rp = np.stack([h.design(x + v) for x in lp], 1)             # [derivative, p, ratio, spline]
        self.Rk = np.stack([h.design(x + v) for x in h.xr], 1)
        self.yp, self.yk = self.p[:, None] * self.ratio, h.yr[:, None] * self.ratio
        # taper of what a memory answers at the largest waves
        self.top = 0.5 * (1 - np.tanh(np.clip((self.p / ymax - 0.75) / 0.12, -30, 30)))
        Q, _ = frames(self.tin)
        self.Q, self.Q6 = Q, flux_frames(Q)
        S, S1, S2 = (self.Lp[m] @ h.CV for m in range(3))
        P = self.p[:, None]
        self.left_dv, self.left_v, self.left_ddv = S + S1, P * S, (S1 + S2) / P
        self.left_w, self.left_wy = self.Lp[0] @ h.CW, self.Lp[1] @ h.CW / P

    # ---- the shell's matrices read at the partners' heights, local frame
    @staticmethod
    def _right(A, R):
        """A [..., p, spline] -> values of the three derivatives at (p, ratio): [..., p, 3, ratio]"""
        nb = R.shape[-1]
        r = np.moveaxis(R, 0, 1).reshape(R.shape[1], -1, nb).transpose(0, 2, 1)                  # [p, spline, 3 ratio]
        a = np.moveaxis(A, -2, 0)                                        # [p, ..., spline]
        sh = a.shape
        a = a.reshape(sh[0], -1, nb)
        o = np.empty(a.shape[:2] + (r.shape[2],), complex)
        o.real, o.imag = a.real @ r, a.imag @ r
        return np.moveaxis(o.reshape(sh[:-1] + (3, -1)), 0, -3)

    def _halves(self, X):
        """X [..., p, n], rows of an operator -> dv, v, d2v, w, dw against the conjugate basis at p ratio (factors i left to the caller)"""
        N, h, y = self.h.N, self.h, self.yp
        s, w = self._right(X[..., :N] @ h.CV.T, self.Rp), self._right(X[..., N:] @ h.CW.T, self.Rp)
        return s[..., 0, :] + s[..., 1, :], y * s[..., 0, :], (s[..., 1, :] + s[..., 2, :]) / y, w[..., 0, :], w[..., 1, :] / y

    def _left(self, M):
        N = self.h.N
        return np.stack([1j * self.left_dv @ M[..., :N, :], self.left_v @ M[..., :N, :], self.left_w @ M[..., N:, :]], -3)

    def velocity(self, M):
        """M [..., n, n] on the shell -> <u u*> [..., 3, 3, p, ratio] at (p, p ratio)"""
        dv, v, _, w, _ = self._halves(self._left(M))
        return np.stack([-1j * dv, v, w], -3)

    def answer(self, M):
        """[..., 3, 6, p, ratio]: velocity at p from a unit symmetric flux at p ratio"""
        dv, v, ddv, w, dw = self._halves(self._left(M))
        return np.stack([-dv, dv, 0 * dv, -0.5j * (v + ddv), -0.5j * w, 0.5 * dw], -3)

    def slopes(self, M):
        """[..., 6, 6, p, ratio]: <d_i u_j d_m u_n*>, pairs (aa, ay, am, ya, yy, ym)"""
        N = self.h.N
        V, O = M[..., :N, :], M[..., N:, :]
        a, b, c = self.left_dv @ V, self.left_w @ O, self.left_v @ V
        dv, v, ddv, w, dw = self._halves(np.stack([-a, 1j * c, 1j * b, 1j * self.left_ddv @ V, a, self.left_wy @ O], -3))
        return np.stack([-dv, -1j * v, -1j * w, -1j * ddv, dv, dw], -3)

    # ---- sums, waves and heights as they are; fields [components..., direction, p, ratio] in the lab frame
    def _sum(self, a, b, sides_a, sides_b, combine, sides):
        W = self.W
        if self.mirror:
            f, g = (lambda x, s: np.ascontiguousarray(W.forward(x, s))), W.backward
        else:
            f, g = (lambda x, s: np.ascontiguousarray(W.forward_any(x))), (lambda x, s: W.backward_any(x))
        return [np.array([g(P, s) for P, s in zip(out, sd)]) for out, sd in zip(combine([f(x, s) for x, s in zip(a, sides_a)], [f(x, s) for x, s in zip(b, sides_b)]), sides)]

    def trios(self, C, K):
        """C [direction, 3, 3, p, ratio] and K [direction, 3, 6, p, ratio] in local frames, sizes as they are ->
        gain [6, 6, direction, k, ratio] and loss [6, 3, ...] in the frame of k"""
        Q = self.Q
        c = np.einsum("tma,tabpl,tnb->mntpl", Q, C, Q, optimize=True)
        k = np.einsum("tma,tabpl,tnb->mntpl", Q, K, self.Q6, optimize=True)
        F, S = self._sum(c.reshape((9,) + c.shape[2:]), k.reshape((18,) + k.shape[2:]), SIDE_C, SIDE_K, products, (SIDE_GAIN, SIDE_LOSS))
        Qo, Q6 = frames(self.tout)
        P = np.linalg.inv(Q6)
        F, S = F.reshape((6, 6) + F.shape[1:]), S.reshape((6, 3) + S.shape[1:])
        return np.einsum("tam,mntkp,tbn->abtkp", P, F, P, optimize=True), np.einsum("tam,mctkp,tcb->abtkp", P, S, Qo, optimize=True)

    def pressure_partner(self, factor=1.0):
        """g_q(1, ratio) in space; factor: on each q (checks only)"""
        g = np.einsum("pb,plb->pl", self.Lp[0] @ self.h.press, self.Rp[0]) * (factor / self.p)[:, None]
        g = np.broadcast_to(g, (len(self.W.t),) + g.shape) + 0j
        out = self.W.forward(np.ascontiguousarray(g), 1)
        return np.ascontiguousarray(out if self.mirror else np.concatenate([out, out]))

    def _single(self):
        """the transforms' matrices and the pressure partner in single precision (for `low`)"""
        if not hasattr(self, "_low"):
            if not hasattr(self, "gspace"):
                self.gspace = self.pressure_partner()
            one = lambda a: a.astype(np.complex64 if np.iscomplexobj(a) else np.float32)
            W = copy.copy(self.W)
            W.A, W.D = ({s: tuple(one(m) for m in v) for s, v in d.items()} for d in (self.W.A, self.W.D))
            W.B, W.C, W.F, W.G = ({s: one(m) for s, m in d.items()} for d in (self.W.B, self.W.C, self.W.F, self.W.G))
            self._low = W, np.ascontiguousarray(one(self.gspace))
        return self._low

    def _fading_low(self, D):
        """fading(D) one lab part at a time, transforms in single precision; returns complex64.  Mirror symmetry only"""
        W, gspace = self._single()
        at = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
        nt, shape = len(self.tin), D.shape[-2:]
        flat = D.astype(np.complex64, copy=False).reshape(nt, 36, -1)
        Qo, _ = frames(self.tout)
        labs = [(i, j) for i in range(3) for j in range(3)]
        into = {(i, j): np.stack([self.Q[:, i, a] * self.Q[:, j, b] for a, b in at], 1) for i, j in labs}             # [t, local pair]
        back = {(i, j): np.stack([Qo[:, i, q] * Qo[:, j, p] for p, q in at], 1).astype(np.float32) for i, j in labs}  # [t, result pair]
        out = np.zeros((6, 6, len(self.tout), len(W.lk), self.nl), np.complex64)
        for i, j in labs:
            for m, n in labs:
                sd = _Z[i] * _Z[j] * _Z[m] * _Z[n]
                c = (into[i, j][:, :, None] * into[m, n][:, None, :]).reshape(nt, 36).astype(np.float32)
                E = np.stack([c[t] @ flat[t] for t in range(nt)]).reshape((nt,) + shape)
                o = W.backward(W.forward(E, sd) * gspace, sd).astype(np.complex64)
                v = (back[i, j][:, :, None] * back[m, n][:, None, :]).transpose(1, 2, 0)                            # [result, result, t]
                for a in range(6):
                    out[a] += v[a][:, :, None, None] * o
        return out

    def fading(self, D, low=False):
        """D [direction, 6, 6, p, ratio]: age integral of <d_i a_j d_m a_n*>, local, sizes as they are -> kernel of h between slopes of the wave k:
        H [6, 6, direction, k, ratio], pairs (aa, ay, am, ya, yy, ym) of d_j f_i"""
        if low and self.mirror:
            return self._fading_low(D)
        if not hasattr(self, "gspace"):
            self.gspace = self.pressure_partner()
        Q, W = self.Q, self.W
        E = np.zeros(D.shape[:1] + (3, 3, 3, 3) + D.shape[3:], complex)
        at = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
        for a, (i, j) in enumerate(at):
            for b, (m, n) in enumerate(at):
                E[:, i, j, m, n] = D[:, a, b]
        E = np.einsum("tia,tjb,tabcdpl->tijcdpl", Q, Q, E, optimize=True)
        E = np.einsum("tmc,tnd,tijcdpl->ijmntpl", Q, Q, E, optimize=True)
        o = np.empty((3, 3, 3, 3, len(self.tout), len(W.lk), self.nl), complex)
        for i, j, m, n in np.ndindex(3, 3, 3, 3):
            sd = _Z[i] * _Z[j] * _Z[m] * _Z[n]
            if self.mirror:
                o[i, j, m, n] = W.backward(W.forward(E[i, j, m, n], sd) * self.gspace, sd)
            else:
                o[i, j, m, n] = W.backward_any(W.forward_any(E[i, j, m, n]) * self.gspace)
        Qo, _ = frames(self.tout)
        # source d_i a_j d_j f_i: slope (j, i) of f meets slope (i, j) of a
        o = np.einsum("ijmntkl,tia,tjb->bamntkl", o, Qo, Qo, optimize=True)
        o = np.einsum("bamntkl,tmc,tnd->badctkl", o, Qo, Qo, optimize=True)
        return np.array([[o[a + b] for b in at] for a in at])

    # ---- from tensors on (k, k ratio) to matrices of the wave
    def right(self, X, kind):
        """X [c, c', direction, i, ratio] summed over the second height against the basis -> [direction, c, i, n];
        kind "flux": symmetric gradients (c' = 6), "velocity" (3), "slopes" (6)"""
        h, y = self.h, self.yk
        nc, nt, nb = X.shape[0], X.shape[2], self.Rk.shape[-1]
        X = X * (self.wlag * h.yr[:, None])
        if kind == "flux":
            X = X * MULT[None, :, None, None, None]
            dv, v, ddv = X[:, 1] - X[:, 0], 0.5j * X[:, 3] * y, 0.5j * X[:, 3] / y
            s, w = (dv + v, dv + ddv, ddv), (0.5j * X[:, 4], 0.5 * X[:, 5] / y)
        elif kind == "velocity":
            s, w = (1j * X[:, 0] + X[:, 1] * y, 1j * X[:, 0]), (X[:, 2],)
        else:
            dv, v, ddv = X[:, 4] - X[:, 0], 1j * X[:, 1] * y, 1j * X[:, 3] / y
            s, w = (dv + v, dv + ddv, ddv), (1j * X[:, 2], X[:, 5] / y)

        def gather(parts):
            out = 0
            for d, P in enumerate(parts):
                a = P.reshape(nc * nt, len(y), -1).transpose(1, 0, 2)                            # [i, c t, ratio]
                o = np.empty(a.shape[:2] + (nb,), complex)
                o.real, o.imag = a.real @ self.Rk[d], a.imag @ self.Rk[d]
                out = out + o
            return out
        return np.concatenate([gather(s) @ h.CV, gather(w) @ h.CW], -1).reshape(len(y), nc, nt, -1).transpose(2, 1, 0, 3)

    def contract(self, left, X, kind):
        """sum over both heights; left [c, i, n]: values times weight.  -> [direction, n, n]"""
        return np.einsum("cim,tcin->tmn", left.conj(), self.right(X, kind), optimize=True)


class Ages:
    """an age net even in asinh(age / first): spline values between the nodes (degree 5), integral weights by the same spline"""

    def __init__(self, first, step, last):
        self.first = first
        n = int(np.ceil(np.arcsinh(last / first) / step)) + 1
        self.g = step * np.arange(n)
        self.s = first * np.sinh(self.g)
        self.sp = make_interp_spline(self.g, np.eye(n), k=5)
        x, w = np.polynomial.legendre.leggauss(6)
        z = (self.g[:-1, None] + step * (x + 1) / 2).ravel()
        self.w = (np.tile(w * step / 2, n - 1) * first * np.cosh(z)) @ self.sp(z)

    def at(self, s, hold=False):
        """weights of the nodes for the values at ages s; past the last one: zero, or (hold) the last value"""
        g = np.arcsinh(np.asarray(s) / self.first)
        A = self.sp(np.minimum(g, self.g[-1]))
        return A if hold else A * (g <= self.g[-1] * (1 + 1e-12))[..., None]


def mix_ages(A, on, T):
    """sum over the ages `on` of A[p, age] T[age, ..., p, ratio], one age at a time in single precision: no copy of the tables, no double-precision one"""
    out = np.zeros(T.shape[1:], np.complex64)
    for a in on:
        out += A[:, a].astype(np.float32)[:, None] * T[a]
    return out


def soft(x, c):
    """the cut of slow partners, a factor on each of the two heights"""
    return x**2 / (x**2 + c**2)


class Exchange:
    """gain and loss of the shell for a memory G [age, direction, n, n] and averages R [direction, n, n].
    ages: shell ages k tau.  clock: ages at height 1, common to all waves; the shell age of the wave k at height y = 1 is k times the clock.
    cut: length c of the factor q(p y) q(p y'), q = soft; it turns R into q R q wherever the exchange sees it: in both partners and (legs = 3) in the wave k's own loss, so that a trio is dropped as a whole"""

    def __init__(self, P, ages, clock, cut=None, legs=3, workers=1, low=False):
        """low: less memory (ages mixed one at a time, h formed one lab part at a time in single precision); results differ at the level of single precision.  Off: as before, to the bit"""
        self.P, self.ages, self.clock, self.cut, self.legs, self.workers, self.low = P, ages, clock, cut, legs, workers, low
        h = P.h
        self.D = np.eye(h.n) if cut is None else np.einsum("cya,y,cyb->ab", h.u.conj(), h.w * soft(h.yf, cut), h.u, optimize=True)
        self.qp = 1.0 if cut is None else soft(P.yp, cut)
        self.qk = 1.0 if cut is None or legs == 2 else soft(P.yk, cut)
        self.c, self.cout = np.cos(P.tin), np.cos(P.tout)
        self.phase = np.exp(1j * ages.s[:, None, None] * self.c[:, None] * P.lp)                 # undoes the carrying of the first height

    def tables(self, G, R):
        """partners' averages and answers on the shell at every age, phases of the first height out"""
        P, D = self.P, self.D
        if self.low:                                                     # filled in place: a list turned into an array holds the tables twice
            C = K = None
            for a, (g, f) in enumerate(zip(G, self.phase)):
                c, k = (P.velocity(g @ D @ R) * self.qp * f[:, None, None, :, None]).astype(np.complex64), (P.answer(g) * f[:, None, None, :, None]).astype(np.complex64)
                if C is None:
                    C, K = (np.empty((len(G),) + x.shape, np.complex64) for x in (c, k))
                C[a], K[a] = c, k
            return C, K
        C = np.array([(P.velocity(g @ D @ R) * self.qp * f[:, None, None, :, None]).astype(np.complex64) for g, f in zip(G, self.phase)])
        K = np.array([(P.answer(g) * f[:, None, None, :, None]).astype(np.complex64) for g, f in zip(G, self.phase)])
        return C, K

    def tick(self, b, C, K):
        """one clock age: gain and loss against the basis on the right, [direction, 6, height, n] each, phases of the first height out"""
        P = self.P
        A = self.ages.at(P.p * self.clock.s[b])                          # [p, age]
        on = np.where(np.abs(A).max(0) > 0)[0]
        mix = lambda T: np.einsum("pa,atcdpl->tcdpl", A[:, on], T[on], optimize=True).astype(complex)
        if self.low:
            mix = lambda T: mix_ages(A, on, T).astype(complex)
        F, S = P.trios(mix(C) / P.p[:, None] ** 2, mix(K) * (P.p**2 * P.top)[:, None])
        k = P.h.yr[:, None]
        return P.right(F * k**2, "flux").astype(np.complex64), P.right(S * self.qk / k**2, "velocity").astype(np.complex64)

    def collect(self, Z, left=None, carried=True):
        """clock -> shell ages, sum over the first height with `left`.  Z [clock, direction, 6, height, n] -> [age, direction, n, n]"""
        h, na = self.P.h, len(self.ages.s)
        L = (h.GamW if left is None else left).conj()
        out = np.empty((na, Z.shape[1], h.n, h.n), complex)
        W = np.array([self.clock.at(s / h.yr, hold=not carried) for s in self.ages.s])      # [age, height, clock]
        for t in range(Z.shape[1]):
            z = np.stack([Z[:, t, :, i].reshape(len(Z), -1).T @ W[:, i].T for i in range(h.nr)], 1)                    # [6 n, height, age]
            z = z.reshape(6, h.n, h.nr, na)
            if carried:
                z = z * np.exp(-1j * self.cout[t] * h.xr[:, None] * self.ages.s)
            out[:, t] = np.einsum("cim,cnia->amn", L, z, optimize=True)
        return out

    def run(self, C, K, parts=(0, 1)):
        """all clock ages: gain (0) and loss (1)"""
        from concurrent.futures import ThreadPoolExecutor
        h = self.P.h
        Z = [np.empty((len(self.clock.s), len(self.P.tout), 6, h.nr, h.n), np.complex64) for _ in parts]

        def one(b):
            z = self.tick(b, C, K)
            for a, m in zip(Z, parts):
                a[b] = z[m]
        with ThreadPoolExecutor(self.workers) as ex:
            list(ex.map(one, range(len(self.clock.s))))
        out = []
        while Z:
            out.append(self.collect(Z.pop(0)))
        return tuple(out)

    def __call__(self, G, R):
        if self.low:                                                     # gain, then loss: one part held at the first height, the sums over partners done twice
            C, K = self.tables(G, R)
            return tuple(self.run(C, K, (m,))[0] for m in (0, 1))
        return self.run(*self.tables(G, R))

    def balance(self, F, S, G, R):
        """gain and loss of every wave summed over ages: Y_gain, Y_loss [direction, n, n], without their conjugates"""
        w, GH = self.ages.w, herm(G)
        RD = R if self.legs == 2 else R @ self.D
        return np.einsum("a,atmn,atnk->tmk", w, F, GH, optimize=True), np.einsum("a,atmn,atnk->tmk", w, S @ RD, GH, optimize=True)


# ---- the cap of form 1c: M is the least of tr(S M) + tr(R M^-1) over 0 < M <= 1 in the energy measure int dy; `few` and `one` copied from
# src/turbmom/v2_bench_cap.py of claude/push-bench (Ragnar's solver, tested by Thorvald)
def few(r, E, extra=3, tol=1e-9, maxit=60):
    """R = diag(r), S = r^1/2 (1 + E) r^1/2.  Returns V and whether R - M S M >= -tol max(r) and the price condition are met"""
    n = len(r)
    w, U = np.linalg.eigh(E)
    p = min(n, (w > 0).sum() + extra)
    idx = np.argsort(-w)[:p]
    sr = np.sqrt(r)
    S = (sr[:, None] * (np.eye(n) + E)) * sr
    V = U[:, idx] * np.sqrt(np.maximum(w[idx], 1e-3 * max(w[-1], 1e-9)))
    ri = lambda a, b: np.vdot(a, b).real

    def parts(V):
        C = np.linalg.inv(np.eye(p) + herm(V) @ V)
        SV = S @ V
        B = herm(V) @ SV
        return C, SV, B, ri(V, r[:, None] * V) - np.trace(C @ B).real
    C, SV, B, f = parts(V)
    rad = np.linalg.norm(sr[:, None] * V)
    for it in range(maxit):
        a, Q = np.linalg.eigh(herm(V) @ V)
        V, SV, B, C = V @ Q, SV @ Q, herm(Q) @ B @ Q, np.diag(1 / (1 + a))
        CBC = C @ B @ C
        G = r[:, None] * V - SV @ C + V @ CBC
        if it % 3 == 2 or it == maxit - 1:
            M = np.eye(n) - V @ C @ herm(V)
            Z = np.diag(r) - M @ S @ M
            low, comp = np.linalg.eigvalsh((Z + herm(Z)) / 2)[0], np.trace(herm(V) @ Z @ V).real
            if low >= -tol * r.max() and abs(comp) <= tol * r.max() * n:
                return V, True
        P = r[:, None] * (0.05 + a / (1 + a)) + np.real(np.diag(CBC)) + 1e-7 * r.min()

        def hess(D):
            X = herm(V) @ D
            dC = -C @ (X + herm(X)) @ C
            Y = herm(D) @ SV
            dCBC = dC @ B @ C + C @ (Y + herm(Y)) @ C + C @ B @ dC
            return r[:, None] * D - S @ D @ C - SV @ dC + D @ CBC + V @ dCBC
        D, R_ = np.zeros_like(V), -G
        z = R_ / P
        d, rz, HD = z.copy(), ri(R_, z), np.zeros_like(V)
        rz0 = rz
        for _ in range(60):
            Hd = hess(d)
            k, dd, Dd, DD = ri(d, Hd), ri(d, P * d), ri(D, P * d), ri(D, P * D)
            edge = lambda: (-Dd + np.sqrt(max(Dd * Dd + dd * (rad ** 2 - DD), 0))) / max(dd, 1e-300)
            if k <= 0 or DD + 2 * (rz / k) * Dd + (rz / k) ** 2 * dd >= rad ** 2:
                al = edge()
                D, HD = D + al * d, HD + al * Hd
                break
            al = rz / k
            D, HD, R_ = D + al * d, HD + al * Hd, R_ - al * Hd
            z = R_ / P
            rn = ri(R_, z)
            if rn < rz0 * min(1e-2, np.sqrt(rz0 / max(abs(f), 1e-300))) ** 2 or rn < 1e-26:
                break
            d, rz = z + rn / rz * d, rn
        pred = -(2 * ri(G, D) + ri(D, HD))
        new = parts(V + D)
        q = (f - new[3]) / pred if pred > 1e-13 * abs(f) + 1e-16 else 1
        if q > 0.1:
            V = V + D
            C, SV, B, f = new
        if q < 0.25:
            rad *= 0.3
        elif q > 0.7:
            rad *= 2.5
    return V, False


def one(job):
    """r, S -> M, certified?, number of cut motions"""
    r, S, border = job                                                   # R = diag(r), S = G R G^H in the same axes
    q = np.sqrt(r)
    E = S / q[:, None] / q - np.eye(len(r))
    E = (E + herm(E)) / 2
    for extra, most in ((3, 60), (15, 300)):
        V, ok = few(r, E, extra, 1e-3 * border, most)
        if ok:
            break
    M = np.linalg.inv(np.eye(len(r)) + V @ herm(V))
    M = (M + herm(M)) / 2
    return M, ok, int((np.linalg.eigvalsh(M) < 1 - 1e-4).sum())



class Cap:
    """border: motions of R below border times its largest one are left out of the memory for good, negative ones too.  Nothing is added to R"""

    def __init__(self, R, border):
        self.border, self.axes, self.taken = border, [], np.zeros(len(R))
        for r in R:
            e, v = np.linalg.eigh((r + herm(r)) / 2)
            k = e > border * e[-1]
            self.axes.append((e[k], v[:, k], e[0] / e[-1]))
        self.bad = 0

    def start(self, G):
        return np.array([v @ herm(v) @ g for g, (e, v, _) in zip(G, self.axes)])

    def __call__(self, G, R):
        out = []
        for t, (g, (e, v, _)) in enumerate(zip(G, self.axes)):
            w = herm(v) @ g
            S = w @ R[t] @ herm(w)
            S = (S + herm(S)) / 2
            q = np.sqrt(e)
            if np.linalg.eigvalsh(S / q[:, None] / q)[-1] > 1 + 1e-9:
                M, ok, _ = one((e / e[-1], S / e[-1], self.border))
                self.bad += not ok
                self.taken[t] += np.trace(S - M @ S @ M).real / np.trace(R[t]).real
                w = M @ w
            out.append(v @ w)
        return np.array(out)


class Memory:
    """G of form 1c on the shell: dG/ds = (L - h(s)) G, dA/ds = -(h(s) + e N) A / 2, h from A of all partners, G capped after every step.
    A partner p > k has the shell age p tau > k tau, so h at one age needs A at later ages: h is found by repetition, not by one march.
    cut: the same factor on R as in the exchange.  steps: steps between two nodes of the age net"""

    def __init__(self, X, e, cap=True, border=1e-6, steps=2):
        self.X, self.e, self.cap, self.border, self.steps = X, e, cap, border, steps
        h, P = X.P.h, X.P
        self.L = np.array([h.linear(t, e) for t in P.tin])
        self.h = np.zeros((len(X.ages.s), len(P.tin), h.n, h.n), complex)

    def nodes(self, a):
        """the two Gauss points of every step between the ages a and a + 1: weights of the nodes, length"""
        s = np.linspace(self.X.ages.s[a], self.X.ages.s[a + 1], self.steps + 1)
        d = np.diff(s)
        z = np.sqrt(3) / 6
        return [(self.X.ages.at(x + d_ * (0.5 - z)), self.X.ages.at(x + d_ * (0.5 + z)), d_) for x, d_ in zip(s[:-1], d)]

    def _step(self, K1, K2, d):
        """exp of the fourth-order Magnus series"""
        O = d / 2 * (K1 + K2) + np.sqrt(3) * d * d / 12 * (K2 @ K1 - K1 @ K2)
        return np.array([sl.expm(o) for o in O])

    def survivors(self, R):
        """J(s) = int_0^s A R A^H at every age"""
        X, h = self.X, self.X.P.h
        A = np.broadcast_to(np.eye(h.n) + 0j, R.shape)
        Rc = R if X.cut is None else X.D @ R @ X.D
        now, J, out = Rc + 0j, np.zeros_like(R), [np.zeros_like(R)]
        for a in range(len(X.ages.s) - 1):
            for w1, w2, d in self.nodes(a):
                h1, h2 = (np.einsum("a,atmn->tmn", w, self.h) for w in (w1, w2))
                E = self._step(-(h1 + self.e * h.visc) / 4, -(h2 + self.e * h.visc) / 4, d)
                mid = E @ A
                A = E @ mid
                m, new = mid @ Rc @ herm(mid), A @ Rc @ herm(A)
                J = J + d / 6 * (now + 4 * m + new)
                now = new
            out.append(J)
        return np.array(out)

    def fading(self, J):
        """h at every shell age"""
        from concurrent.futures import ThreadPoolExecutor
        X, P, h = self.X, self.X.P, self.X.P.h
        if X.low:
            D = None
            for a, j in enumerate(J):                                    # filled in place: a list turned into an array holds the tables twice
                one = P.slopes(j)
                if D is None:
                    D = np.empty((len(J),) + one.shape, np.complex64)
                D[a] = one
            if P.mirror:
                P._single()                                              # before the threads
        else:
            D = np.array([P.slopes(j).astype(np.complex64) for j in J])
        Z = np.empty((len(X.clock.s), len(P.tout), 6, h.nr, h.n), np.complex64)
        if not hasattr(P, "gspace"):
            P.gspace = P.pressure_partner()

        def one_age(b):
            A = X.ages.at(P.p * X.clock.s[b], hold=True)
            on = np.where(np.abs(A).max(0) > 0)[0]
            if X.low:
                M = mix_ages(A, on, D) / P.p[:, None].astype(np.float32)
            else:
                M = np.einsum("pa,atcdpl->tcdpl", A[:, on], D[on], optimize=True) / P.p[:, None]
            Z[b] = P.right(P.fading(M, X.low), "slopes")
        with ThreadPoolExecutor(X.workers) as ex:
            list(ex.map(one_age, range(len(X.clock.s))))
        H = 2 * X.collect(Z, h.DW, carried=False)
        return (H + herm(H)) / 2

    def settle(self, R, tol=2e-3, most=12, say=None):
        """h = F(h).  F falls about as 1/h, so at every age both are first brought to their common (geometric) size, then averaged; the end doesn't depend on it"""
        for n in range(most):
            new = self.fading(self.survivors(R))
            gap = np.linalg.norm(new - self.h) / np.linalg.norm(new)
            if np.any(self.h):
                a, b = (np.sqrt(np.einsum("atmn->a", abs(x) ** 2)) + 1e-300 for x in (self.h, new))
                c = np.sqrt(b / a)[:, None, None, None]
                self.h = (self.h * c + new / c) / 2
            else:
                self.h = new
            if say:
                say(f"h, repetition {n + 1}: off its own equation by {gap:.1e}")
            if gap < tol:
                break
        return gap

    def march(self, R):
        """G at every age, with the cap if asked"""
        X, n = self.X, R.shape[-1]
        cap = self.capped = Cap(R, self.border) if self.cap else None
        G = np.broadcast_to(np.eye(n) + 0j, R.shape)
        G = cap.start(G) if cap else G
        out, self.share = [G], [np.zeros(len(R))]
        for a in range(len(X.ages.s) - 1):
            for w1, w2, d in self.nodes(a):
                h1, h2 = (np.einsum("a,atmn->tmn", w, self.h) for w in (w1, w2))
                G = self._step(self.L - h1, self.L - h2, d) @ G
                if cap:
                    G = cap(G, R)
            out.append(G)
            self.share.append(cap.taken.copy() if cap else 0 * self.share[0])
        return np.array(out)


def lasting(mem, G, R):
    """what to print about a memory that may last (ages.md, section 6; ruling memory_under_the_cap: neither number alone says that a memory fades).  On the motions the cap keeps, for each direction:
    top0 and top: largest real part of the eigenvalues of L - h(last age) - mu R^-1 (L holds the viscous loss) at mu = 0 and at its largest over mu >= 0, with that mu;
    left, tight [age, direction]: trace G R G^H over trace R, and the largest eigenvalue of R^-1/2 G R G^H R^-1/2"""
    na, nt = len(G), len(R)
    out = dict(top0=np.zeros(nt), top=np.zeros(nt), mu=np.zeros(nt), left=np.zeros((na, nt)), tight=np.zeros((na, nt)))
    for t, (e, v, _) in enumerate(Cap(R, mem.border).axes):
        K, unit, q = herm(v) @ (mem.L[t] - mem.h[-1, t]) @ v, e[-1], np.sqrt(e)
        f = lambda m: np.linalg.eigvals(K - np.diag(m * unit / e)).real.max()
        m = np.r_[0, np.geomspace(1e-8, 1e3, 34)]                        # mu in units of the largest eigenvalue of R
        for _ in range(3):
            val = np.array([f(x) for x in m])
            i = int(val.argmax())
            best = val[i], m[i]
            m = np.linspace(m[max(i - 1, 0)], m[min(i + 1, len(m) - 1)], 9)
        out["top0"][t], out["top"][t], out["mu"][t] = f(0.0), best[0], best[1] * unit
        for a in range(na):
            w = herm(v) @ G[a, t]
            S = w @ R[t] @ herm(w)
            out["left"][a, t] = np.trace(S).real / np.trace(R[t]).real
            out["tight"][a, t] = np.linalg.eigvalsh((S + herm(S)) / 2 / q[:, None] / q)[-1]
    return out
