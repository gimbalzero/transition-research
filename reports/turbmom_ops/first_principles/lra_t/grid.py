"""Module 1: half-line grid for xi = k y in [0, inf).

Map xi = L (1 + x) / (1 - x), x the Chebyshev-Gauss-Lobatto nodes on [-1, 1). The node x = 1 (xi = inf) is dropped:
every field used here decays (or is handled by an explicit tail), so the grid holds the n nodes x_0 = -1 (the wall,
xi = 0) to x_{n-1} < 1.  Provides the differentiation matrix d/dxi, quadrature weights for int_0^inf d xi, and the
barycentric interpolation matrix to arbitrary points (used for the self-similar rescaling f(c xi))."""
import numpy as np


class HalfLine:
    def __init__(self, n, L=1.0):
        self.n, self.L = n, L
        N = n                                  # Chebyshev degree; nodes j = 0..N, the last (x = 1) dropped
        j = np.arange(N + 1)
        xf = -np.cos(np.pi * j / N)            # ascending, x_0 = -1 ... x_N = 1
        self._xf = xf
        self.x = xf[:-1]
        self.xi = L * (1 + self.x) / (1 - self.x)
        # barycentric weights of the full Lobatto set
        w = (-1.0) ** j
        w[0] *= 0.5; w[-1] *= 0.5
        self._wf = w
        # Chebyshev differentiation on the full set, then restricted (value at x = 1 taken as 0: decaying fields)
        X = np.tile(xf, (N + 1, 1)).T
        c = np.r_[2, np.ones(N - 1), 2] * (-1) ** j
        Dx = np.outer(c, 1 / c) / (X - X.T + np.eye(N + 1))
        Dx = Dx - np.diag(Dx.sum(1))
        dxdxi = (1 - self.x) ** 2 / (2 * L)
        self.D = dxdxi[:, None] * Dx[:-1, :-1]
        # Clenshaw-Curtis weights on [-1, 1], times d xi/dx = 2L/(1-x)^2 (the x = 1 node carries zero integrand)
        th = np.pi * j / N
        wcc = np.zeros(N + 1)
        for k in range(N + 1):
            s = 0.0
            for m in range(1, N // 2 + 1):
                b = 1.0 if (m == N // 2 and N % 2 == 0) else 2.0
                s += b * np.cos(2 * m * th[k]) / (4 * m * m - 1)
            wcc[k] = (1 - s) * (1 if k in (0, N) else 2) / N
        self.w = wcc[:-1] * 2 * L / (1 - self.x) ** 2

    def interp_matrix(self, xi_new, tail=None):
        """Rows map grid values to values at xi_new (barycentric, the x = 1 node valued 0).
        Points beyond the last node use `tail(xi_new, xi_last)` -> weight on the last node, if given, else 0."""
        xi_new = np.atleast_1d(np.asarray(xi_new, float))
        xn = (xi_new - self.L) / (xi_new + self.L)
        Mx = np.zeros((xi_new.size, self.n))
        for r, (xv, xiv) in enumerate(zip(xn, xi_new)):
            if xiv > self.xi[-1]:
                if tail is not None:
                    Mx[r, -1] = tail(xiv, self.xi[-1])
                continue
            d = xv - self._xf
            hit = np.where(np.abs(d) < 1e-14)[0]
            if hit.size:
                if hit[0] < self.n:
                    Mx[r, hit[0]] = 1.0
                continue
            t = self._wf / d
            Mx[r] = t[:-1] / t.sum()
        return Mx

    def scale_matrix(self, c, tail=None):
        """Matrix S with (S f)_i = f(c xi_i): the self-similar rescaling."""
        return self.interp_matrix(c * self.xi, tail)


def cheb_filter_matrix(grid, order=16, alpha=36.0):
    """Nodal exponential filter sigma(j) = exp(-alpha (j/N)^order) on the Chebyshev coefficients of the full
    Gauss-Lobatto set (the dropped x = 1 node carries 0). n x n on the kept nodes. A grid-scale (aliasing) control:
    it leaves resolved functions unchanged to spectral accuracy and vanishes as N grows."""
    N = grid.n                                          # kept nodes j = 0..N-1; full set has N+1 points
    j = np.arange(N + 1)
    T = np.cos(np.outer(np.pi * j / N, j))              # T_m(x_j) up to the sign convention x_j = -cos(pi j / N)
    T = T * ((-1.0) ** j)[None, :]                       # T_m(-cos t) = (-1)^m cos(m t)
    sig = np.exp(-alpha * (j / N) ** order)
    F = T @ np.diag(sig) @ np.linalg.inv(T)
    return F[:N, :N]


class LogLine:
    """Log grid for xi in [xi_min, xi_max]: Chebyshev-Gauss-Lobatto in s = ln xi, the top node (xi_max) dropped (value
    0: decaying fields), node 0 an impermeable slip wall at xi_min (Ops imposes v = 0 and the Neumann pressure row
    there).  Every height has the same relative resolution, so the self-similar rescaling f(c xi) is a shift in s and a
    mode |p| is resolved at its own height y ~ 1/|p| for any |p| <= 1/xi_min (HalfLine resolves only |p| < ~1/(4 xi_1)
    there: NOTES 2026-12-14).  Points below xi_min take the linear (C1) continuation f(xi_min) + (xi - xi_min) f'(xi_min); points above xi_max take `tail` or 0."""
    def __init__(self, n, xi_min=1e-3, xi_max=30.0):
        self.n, self.xi_min, self.xi_max = n, xi_min, xi_max
        self.L = None
        N = n
        j = np.arange(N + 1)
        xf = -np.cos(np.pi * j / N)
        self._xf, self.x = xf, xf[:-1]
        s0, s1 = np.log(xi_min), np.log(xi_max)
        self._s0, self._s1 = s0, s1
        self.s = s0 + 0.5 * (s1 - s0) * (1 + self.x)
        self.xi = np.exp(self.s)
        w = (-1.0) ** j; w[0] *= 0.5; w[-1] *= 0.5
        self._wf = w
        X = np.tile(xf, (N + 1, 1)).T
        c = np.r_[2, np.ones(N - 1), 2] * (-1) ** j
        Dx = np.outer(c, 1 / c) / (X - X.T + np.eye(N + 1))
        Dx = Dx - np.diag(Dx.sum(1))
        dxds = 2.0 / (s1 - s0)
        self.D = (dxds / self.xi)[:, None] * Dx[:-1, :-1]            # d/dxi = (1/xi) d/ds
        th = np.pi * j / N
        wcc = np.zeros(N + 1)
        for k in range(N + 1):
            sm = 0.0
            for m in range(1, N // 2 + 1):
                b = 1.0 if (m == N // 2 and N % 2 == 0) else 2.0
                sm += b * np.cos(2 * m * th[k]) / (4 * m * m - 1)
            wcc[k] = (1 - sm) * (1 if k in (0, N) else 2) / N
        self.w = wcc[:-1] * (s1 - s0) / 2 * self.xi                  # int f dxi = int f xi ds

    def interp_matrix(self, xi_new, tail=None):
        xi_new = np.atleast_1d(np.asarray(xi_new, float))
        Mx = np.zeros((xi_new.size, self.n))
        for r, xiv in enumerate(xi_new):
            if xiv >= self.xi_max * (1 - 1e-14):
                if tail is not None:
                    Mx[r, -1] = tail(xiv, self.xi[-1])
                continue
            if xiv <= self.xi_min:
                Mx[r] = (xiv - self.xi_min) * self.D[0]; Mx[r, 0] += 1.0     # C1 continuation below the bottom node
                continue
            xv = 2 * (np.log(xiv) - self._s0) / (self._s1 - self._s0) - 1
            d = xv - self._xf
            hit = np.where(np.abs(d) < 1e-14)[0]
            if hit.size:
                if hit[0] < self.n:
                    Mx[r, hit[0]] = 1.0
                continue
            t = self._wf / d
            Mx[r] = t[:-1] / t.sum()
        return Mx

    def scale_matrix(self, c, tail=None):
        return self.interp_matrix(c * self.xi, tail)


def _fd_matrix(n, h, order=6):
    """d/ds on a uniform grid: central differences of the given order inside, one-sided (same order) at the ends."""
    D = np.zeros((n, n)); half = order // 2
    for i in range(n):
        lo = min(max(i - half, 0), n - order - 1); idx = np.arange(lo, lo + order + 1)
        x = (idx - i) * h
        V = np.vander(x, order + 1, increasing=True).T           # V[k, j] = x_j^k
        rhs = np.zeros(order + 1); rhs[1] = 1.0
        D[i, idx] = np.linalg.solve(V, rhs)
    return D


class UniformLog:
    """Uniform grid in s = ln xi on [ln xi_min, ln xi_max], n nodes (both ends kept). Node 0 is an impermeable slip
    wall; fields vanish beyond the top node (the last node is an ordinary node with one-sided differences).
    d/dxi = e^{-s} D_s with D_s a 6th-order finite difference (shift-invariant inside).  The resolution is the same at
    every height, so the self-similar rescaling f(c xi), a shift by ln c in s, is resolved alike in every frame of a
    triad (the Chebyshev HalfLine is not scale-covariant: NOTES 2026-12-14).  Smooth space (smooth_profiles): Gaussian
    bumps of width 1.2 Delta s centred on every second node (shift-invariant inside, no grid-scale mode)."""
    def __init__(self, n, xi_min=1e-3, xi_max=30.0):
        self.n, self.xi_min, self.xi_max, self.L = n, xi_min, xi_max, None
        self.below = "c1"            # field below xi_min: "c1" continuation (default) or "zero" (closed domain)
        self.s = np.linspace(np.log(xi_min), np.log(xi_max), n); self.h = self.s[1] - self.s[0]
        self.xi = np.exp(self.s)
        self.Ds = _fd_matrix(n, self.h)
        self.D = self.Ds / self.xi[:, None]
        tw = np.full(n, self.h); tw[0] = tw[-1] = 0.5 * self.h
        self.w = tw * self.xi                                     # int f dxi = int f xi ds (trapezoid)
        self.x = None

    def interp_matrix(self, xi_new, tail=None, order=6):
        xi_new = np.atleast_1d(np.asarray(xi_new, float)); n = self.n
        Mx = np.zeros((xi_new.size, n))
        for r, xiv in enumerate(xi_new):
            if xiv > self.xi_max * (1 + 1e-12):
                if tail is not None:
                    Mx[r, -1] = tail(xiv, self.xi[-1])
                continue
            if xiv < self.xi_min * (1 - 1e-12) and self.below == "zero":
                continue
            if xiv <= self.xi_min:
                Mx[r] = (xiv - self.xi_min) * self.D[0]; Mx[r, 0] += 1.0
                continue
            u = (np.log(xiv) - self.s[0]) / self.h; i0 = int(np.floor(u))
            if abs(u - round(u)) < 1e-10:
                Mx[r, int(round(u))] = 1.0; continue
            lo = min(max(i0 - order // 2 + 1, 0), n - order); idx = np.arange(lo, lo + order)
            for a, ia in enumerate(idx):
                l = 1.0
                for b, ib in enumerate(idx):
                    if b != a:
                        l *= (u - ib) / (ia - ib)
                Mx[r, ia] = l
        return Mx

    def scale_matrix(self, c, tail=None):
        return self.interp_matrix(c * self.xi, tail)

    def smooth_profiles(self, M=None):
        """(v-profiles, eta-profiles): bumps on every second node; v carries the wall factor 1 - e^{-(s - s0)/h}."""
        s, h = self.s, self.h; sig = 1.2 * h
        cen = s[1:-3:2]
        b = [np.exp(-0.5 * ((s - c) / sig) ** 2) for c in cen]
        wall = 1 - np.exp(-(s - s[0]) / h)
        return [wall * x for x in b], [x for x in np.r_[[np.exp(-0.5 * ((s - s[0]) / sig) ** 2)], b]]
