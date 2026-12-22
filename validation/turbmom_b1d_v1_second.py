#!/usr/bin/env python3
"""Independent second solver for version 1 of principle-c1 (B1D off-row check cases).

Written from reports/turbmom_ops/b1d/version1_statement.md, SPEC.md section 4 and v1_cases.json only.
numpy/scipy; nothing is imported from turbmom.

Methods
- Parallel wall flows: the stress law is inverted pointwise (quadratic in |S|), so each flow is a
  quadrature (Gauss points on wall-clustered intervals) plus root finding for the stress constants.
- Supersonic: the same quadrature with a fixed point on T and a root solve for (Re_tau, u_tau/c_w).
- Jets and wake: RK4 march from the axis; S from f(1)=1/2; the statement's iteration for the edge.
  The *_src cases use the multiplicative source N f' = -S w (1 + a exp(-xi^2/2)).
- Sink flow and mixing layer: Gauss collocation (order 4) with sparse Newton.

`solve(name, case, n)`: n is the number of intervals. The curved channel uses the exact total stress
tau = a + b/r^2 (the statement first printed a r + b/r^2, which does not satisfy the azimuthal momentum
equation, and has been corrected); solve_curved(..., literal=True) gives that first form for comparison.
"""
import json
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np
from scipy import sparse
from scipy.optimize import brentq, root
from scipy.sparse.linalg import splu

KAPPA, AD, P, Q, C, SD = 0.401, 25.2, 0.639, 0.352, 1.118, 0.5
GAMMA, SUTH, PRT = 1.4, 0.41, 0.9
CASES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                     "reports", "turbmom_ops", "b1d", "v1_cases.json")


# ---------------------------------------------------------------- quadrature
def _gauss(s):
    """Gauss nodes and weights on [0,1] with the in-interval integration matrix."""
    x, w = np.polynomial.legendre.leggauss(s)
    c, b = 0.5 * (x + 1), 0.5 * w
    V = np.vander(c, s, increasing=True)
    W = np.array([[ci ** (k + 1) / (k + 1) for k in range(s)] for ci in c])
    return c, b, W @ np.linalg.inv(V)


GC, GB, GA = _gauss(4)


class Mesh:
    def __init__(self, breaks):
        self.h = np.diff(breaks)
        self.x = breaks[:-1, None] + self.h[:, None] * GC

    def integral(self, v):
        return float(np.sum(self.h * (v @ GB)))

    def from_start(self, v):
        """integral from the first break to each node"""
        cell = self.h * (v @ GB)
        left = np.concatenate(([0.0], np.cumsum(cell)[:-1]))
        return left[:, None] + self.h[:, None] * (v @ GA.T)

    def to_end(self, v):
        """integral from each node to the last break (summed from the end)"""
        cell = self.h * (v @ GB)
        right = np.concatenate((np.cumsum(cell[::-1])[::-1][1:], [0.0]))
        return right[:, None] + self.h[:, None] * ((v @ GB)[:, None] - v @ GA.T)


def stretched(n, length, first):
    """breaks on [0,length], exponential clustering at 0, smallest interval about `first`."""
    if first >= length / n:
        return np.linspace(0.0, length, n + 1)
    g = lambda b: length * np.expm1(b / n) / np.expm1(b) - first
    b = brentq(g, 1e-8, 60.0)
    t = np.linspace(0.0, 1.0, n + 1)
    out = length * np.expm1(b * t) / np.expm1(b)
    out[-1] = length
    return out


# ---------------------------------------------------------------- parallel wall flows
def damping(dplus, that):
    return -np.expm1(-dplus * that ** SD / AD)


def strain(tau, d, tau_w, nu, rfac=1.0):
    """S from (nu + l^2|S|) S = tau, l = D kappa d rfac min(that^p, 1)."""
    that = np.abs(tau) / tau_w
    D = damping(d * np.sqrt(tau_w) / nu, that)
    l = D * KAPPA * d * rfac * np.minimum(that ** P, 1.0)
    return 2.0 * tau / (nu + np.sqrt(nu * nu + 4.0 * l * l * np.abs(tau)))


def wall_mesh(n, length, tau_w, nu):
    return Mesh(stretched(n, length, 0.3 * nu / np.sqrt(tau_w)))


def symmetric_ub(n, Re_tau, pipe):
    """u_b+ for channel/open channel (pipe=False) or pipe; h = 1, u_tau = 1."""
    nu = 1.0 / Re_tau
    m = wall_mesh(n, 1.0, 1.0, nu)
    y = m.x
    r = 1.0 - y
    S = strain(r, y, 1.0, nu, r ** Q if pipe else 1.0)
    return m.integral(S * (r * r if pipe else r))


def pipe_ub(n, Re_b):
    Rt = brentq(lambda t: 2.0 * t * symmetric_ub(n, t, True) - Re_b, 10.0, 0.2 * Re_b,
                xtol=1e-11, rtol=1e-14)
    return symmetric_ub(n, Rt, True)


def channel_retau(n, Re_b):
    return brentq(lambda t: t * symmetric_ub(n, t, False) - Re_b, 10.0, 0.2 * Re_b,
                  xtol=1e-11, rtol=1e-14)


def plane_gap(n, tau1, G, H, nu):
    """Two plane walls at y=0,H with tau = tau1 - G y. Returns (int S, int (H-y) S, tau at H)."""
    tau2 = tau1 - G * H
    split = tau1 / G if tau1 * tau2 < 0 else 0.5 * H
    n1 = n // 2
    I0 = I1 = 0.0
    for wall, length, nn in ((0, split, n1), (1, H - split, n - n1)):
        tw = abs(tau1 if wall == 0 else tau2)
        if length <= 0:
            continue
        if tw == 0.0:
            raise ValueError("wall with no friction cannot own a region")
        m = wall_mesh(nn, length, tw, nu)
        d = m.x
        y = d if wall == 0 else H - d
        S = strain(tau1 - G * y, d, tw, nu)
        I0 += m.integral(S)
        I1 += m.integral(S * (H - y))
    return I0, I1, tau2


def scan_roots(fun, grid):
    vals = [fun(x) for x in grid]
    roots = []
    for a, b, fa, fb in zip(grid[:-1], grid[1:], vals[:-1], vals[1:]):
        if fa * fb < 0:
            x = brentq(fun, a, b, xtol=1e-16, rtol=1e-14)
            if abs(fun(x)) < 1e-7:       # a bracket closing on a jump is not a solution
                roots.append(x)
    return roots


def couette(n, Re_c):
    nu = 1.0 / Re_c

    def f(ut):
        tw = ut * ut
        m = wall_mesh(n, 1.0, tw, nu)
        return m.integral(strain(np.full_like(m.x, tw), m.x, tw, nu)) - 1.0
    ut = brentq(f, 1e-3, 0.5, xtol=1e-15)
    return {"Cf": 2 * ut * ut}


def cp_fixed_dp(n, Re, G, H, dU):
    """walls differ in speed by dU, U_w = 1, h = 1, G = P."""
    nu = 1.0 / Re
    f = lambda t1: plane_gap(n, t1, G, H, nu)[0] - dU
    grid = np.linspace(-0.0203, 0.0397, 241)
    roots = scan_roots(f, grid)
    if len(roots) != 1:
        raise RuntimeError(f"Couette-Poiseuille: {len(roots)} solutions {roots}")
    t1 = roots[0]
    t2 = t1 - G * H
    return float(np.sqrt(abs(t1)) * Re), float(np.sqrt(abs(t2)) * Re)


def cp_flowrate(n, Re_q, Re_w):
    # h = full gap = 1, U_w = 1; lower wall U_w, upper at rest
    nu = 1.0 / Re_w
    Uq = Re_q / Re_w

    def res(z):
        t1, G = z
        I0, I1, _ = plane_gap(n, t1, G, 1.0, nu)
        return [I0 + 1.0, 1.0 + I1 - Uq]

    sols = []
    for guess in ((0.001, 0.008), (0.002, 0.01), (-0.001, 0.005), (0.0005, 0.004)):
        s = root(res, guess, method="hybr", options={"xtol": 1e-13})
        if np.max(np.abs(res(s.x))) < 1e-9:
            sols.append(s.x)
    if not sols:
        raise RuntimeError("cp_flowrate: no solution")
    if max(np.max(np.abs(x - sols[0])) for x in sols) > 1e-7:
        raise RuntimeError(f"cp_flowrate: not unique {sols}")
    t1, G = sols[0]
    return {"Retau_fixed": float(np.sqrt(abs(t1 - G)) * 0.5 * Re_w),
            "Retau_moving": float(np.sqrt(abs(t1)) * 0.5 * Re_w)}


def cp_cheng(n, Re):
    def Re_of(Rt):
        nu = 1.0 / Rt                        # h = 1, u_tau = 1, stressed wall owns the gap 2h
        m = wall_mesh(n, 2.0, 1.0, nu)
        y = m.x
        S = strain(1.0 - 0.5 * y, y, 1.0, nu)
        dU = m.integral(S)
        ub = m.integral(S * (2.0 - y)) / 2.0
        Rc = Rt * dU / 2.0
        Rm = -Rc + Rt * ub
        return np.hypot(Rc, Rm)
    Rt = brentq(lambda t: Re_of(t) - Re, 10.0, Re, xtol=1e-11, rtol=1e-14)
    return {"Retau_top": Rt}


def annulus(n, alpha, R_b):
    ri, ro = alpha, 1.0
    nu = (ro - ri) / R_b                     # u_b = 1

    def parts(z):
        G, r0 = z
        tau = lambda r: 0.5 * G * (r0 * r0 / r - r)
        I0 = I2 = 0.0
        tws = []
        for wall, rw, length, nn in ((0, ri, r0 - ri, n // 2), (1, ro, ro - r0, n - n // 2)):
            tw = abs(tau(rw))
            m = wall_mesh(nn, length, tw, nu)
            d = m.x
            r = rw + d if wall == 0 else rw - d
            S = strain(tau(r), d, tw, nu, (r / rw) ** Q)
            I0 += m.integral(S)
            I2 += m.integral(S * r * r)
            tws.append(tw)
        return I0, I2, tws

    def res(z):
        if not (ri < z[1] < ro) or z[0] <= 0:
            return [1e3, 1e3]
        I0, I2, _ = parts(z)
        return [I0, -I2 / (ro * ro - ri * ri) - 1.0]

    sol = root(res, [0.02, 0.6], options={"xtol": 1e-14})
    assert np.max(np.abs(res(sol.x))) < 1e-9, sol.message
    tws = parts(sol.x)[2]
    return {"Cf_inner": float(2 * tws[0]), "Cf_outer": float(2 * tws[1])}


def solve_curved(n, Re_b, R, literal=False, plain_mean=False):
    """u_b = int U r dr / (R H), R the centreline radius; plain_mean=True: the gap mean int U dr / H."""
    ri, ro = R - 0.5, R + 0.5
    nu = 1.0 / Re_b                          # u_b = 1, H = 1

    def parts(z):
        amp, r0 = z
        if literal:                          # tau = a r + b/r^2 as printed
            tau = lambda r: amp * (r0 ** 3 / r ** 2 - r) / 3.0
        else:                                # tau = a + b/r^2
            tau = lambda r: amp * ((r0 / r) ** 2 - 1.0) * R / 2.0
        I0 = I1 = 0.0
        tws = []
        for wall, rw, length, nn in ((0, ri, r0 - ri, n // 2), (1, ro, ro - r0, n - n // 2)):
            tw = abs(tau(rw))
            m = wall_mesh(nn, length, tw, nu)
            d = m.x
            r = rw + d if wall == 0 else rw - d
            S = strain(tau(r), d, tw, nu)
            I0 += m.integral(S / r)
            I1 += m.integral(S * r if plain_mean else S * r * r)
            tws.append(tw)
        return I0, I1, tws

    def res(z):
        if not (ri < z[1] < ro) or z[0] <= 0:
            return [1e3, 1e3]
        I0, I1, _ = parts(z)
        # int S/r = 0 (both walls at rest) turns the bulk integral into one over S
        ub = -0.5 * I1 if plain_mean else -I1 / (3.0 * R)
        return [I0 * R, ub - 1.0]

    sols = []
    for guess in ((0.004, R), (0.002, R - 0.1), (0.006, R + 0.1)):
        s = root(res, guess, options={"xtol": 1e-14})
        if np.max(np.abs(res(s.x))) < 1e-9:
            sols.append(s.x)
    assert sols, "curved: no solution"
    assert max(np.max(np.abs(x - sols[0])) for x in sols) < 1e-7, sols
    tws = parts(sols[0])[2]
    return {"Cf_convex": float(2 * tws[0]), "Cf_concave": float(2 * tws[1])}


# ---------------------------------------------------------------- supersonic
def compressible(n, M, Re_b, Pr, pipe):
    k = 1 if pipe else 0

    def state(Rt, Mt):
        m = Mesh(stretched(n, 1.0, 0.2 / Rt))
        eta = m.x
        r = 1.0 - eta
        T = np.ones_like(eta)
        for it in range(500):
            mu = T ** 1.5 * (1 + SUTH) / (T + SUTH)
            rho = 1.0 / T
            yp = eta * Rt
            ystar = yp * np.sqrt(rho) / mu
            D = damping(ystar, r)
            l = KAPPA * yp * D * r ** P * (r ** Q if pipe else 1.0)
            a = rho * l * l
            dU = 2.0 * r / (mu + np.sqrt(mu * mu + 4.0 * a * r))
            mut = a * dU
            U = Rt * m.from_start(dU)
            Phi = m.to_end(U * r ** k) / r ** k
            dT = Rt * (GAMMA - 1) * Mt * Mt * ((k + 1) * Phi - U * r) / (mu / Pr + mut / PRT)
            Tn = 1.0 + m.from_start(dT)
            change = np.max(np.abs(Tn - T))
            T = T + 0.8 * (Tn - T)
            if change < 1e-12:
                break
        else:
            raise RuntimeError("temperature iteration failed")
        flux = (k + 1) * m.integral(U / T * r ** k)
        rhob = (k + 1) * m.integral(r ** k / T)
        return flux, rhob

    def res(z):
        Rt, Mt = np.exp(z)
        flux, rhob = state(Rt, Mt)
        return [2 * flux * Rt / Re_b - 1.0, Mt * flux / rhob / M - 1.0]

    sol = root(res, np.log([0.04 * Re_b, 0.1]), options={"xtol": 1e-12})
    assert np.max(np.abs(res(sol.x))) < 1e-9, sol.message
    Rt, Mt = np.exp(sol.x)
    flux, rhob = state(Rt, Mt)
    ub = flux / rhob
    return {"Cf": float(2.0 / (rhob * ub * ub))}


# ---------------------------------------------------------------- jets and wake
def jet_march(n, flow, a, xe, S):
    """RK4 from the axis. Returns f(1) and xi where f = 0.01 (None if not reached)."""
    k = 1 if flow == "round_jet" else 0

    def rhs(xi, f, I):
        if xi <= 0.0:
            return 0.0, 0.0
        if flow == "plane_jet":
            w = 0.5 * f * I
        elif flow == "round_jet":
            w = f / xi * I
        else:
            w = xi * f
        W = w * (1.0 + a * np.exp(-0.5 * xi * xi))
        L = KAPPA * max(xe * xe - xi * xi, 1e-12) / (2 * xe)
        if flow in ("round_jet", "round_wake"):
            L *= (xi / xe) ** Q
        df = -np.copysign(np.sqrt(S * abs(W)), W) / L
        return df, f * xi ** k

    def step(t, h, f, I, mp):
        """variable t with xi = t**mp"""
        def F(tt, ff, II):
            j = mp * tt ** (mp - 1)
            d1, d2 = rhs(tt ** mp, ff, II)
            return j * d1, j * d2
        k1 = F(t, f, I)
        k2 = F(t + h / 2, f + h / 2 * k1[0], I + h / 2 * k1[1])
        k3 = F(t + h / 2, f + h / 2 * k2[0], I + h / 2 * k2[1])
        k4 = F(t + h, f + h * k3[0], I + h * k3[1])
        return (f + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]),
                I + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))

    # [0,1] with xi = t^4, then uniform steps beyond 1
    f, I = 1.0, 0.0
    n1 = n // 2
    for i in range(n1):
        f, I = step(i / n1, 1.0 / n1, f, I, 4)
    f1 = f
    h = (xe - 1.0) / (n - n1)
    x = 1.0
    if f1 <= 0.01 or h <= 0:
        return f1, None
    for i in range(n - n1):
        fn, In = step(x, h, f, I, 1)
        if fn <= 0.01:
            lo, hi = 0.0, h
            for _ in range(50):
                mid = 0.5 * (lo + hi)
                if step(x, mid, f, I, 1)[0] > 0.01:
                    lo = mid
                else:
                    hi = mid
            return f1, x + 0.5 * (lo + hi)
        f, I, x = fn, In, x + h
    return f1, None


def jet(n, flow, a, xe0=3.0, return_all=False):
    def shoot(xe, guess):
        g = lambda s: jet_march(n, flow, a, xe, s)[0] - 0.5
        lo, hi = guess * 0.8, guess * 1.25
        while g(lo) < 0:
            lo *= 0.5
        while g(hi) > 0:
            hi *= 1.6
        return brentq(g, lo, hi, xtol=1e-13, rtol=1e-13)

    xe, S = xe0, 0.1
    for it in range(200):
        S = shoot(xe, S)
        x01 = jet_march(n, flow, a, xe, S)[1]
        assert x01 is not None, "f = 0.01 not reached inside the edge"
        new = 0.5 * xe + 0.5 * C * x01
        done = abs(new - xe) < 1e-9
        xe = new
        if done:
            break
    else:
        raise RuntimeError("edge iteration failed")
    out = {"S": float(shoot(xe, S))}
    if return_all:
        out["xi_e"] = float(xe)
    return out


# ---------------------------------------------------------------- collocation + Newton
def collocate(rhs, t, y0, p0, bc, tol=1e-10, maxit=200):
    """y' = rhs(t, y, p) on breaks t (2-stage Gauss), bc(y_nodes, p) = 0 (len m + len p)."""
    c, b, A = _gauss(2)
    N, m, s, q = len(t) - 1, y0.shape[1], 2, len(p0)
    h = np.diff(t)
    ts = t[:-1, None] + h[:, None] * c
    ny, nk = (N + 1) * m, N * s * m
    k0 = np.repeat((np.diff(y0, axis=0) / h[:, None])[:, None, :], s, axis=1)

    def unpack(z):
        return z[:ny].reshape(N + 1, m), z[ny:ny + nk].reshape(N, s, m), z[ny + nk:]

    def stage_y(y, k):
        return y[:-1, None, :] + h[:, None, None] * np.einsum("ij,njm->nim", A, k)

    def residual(z):
        y, k, p = unpack(z)
        r1 = k - rhs(ts, stage_y(y, k), p)
        r2 = y[1:] - y[:-1] - h[:, None] * np.einsum("j,njm->nm", b, k)
        return np.concatenate((r1.ravel(), r2.ravel(), bc(y, p)))

    def jacobian(z):
        y, k, p = unpack(z)
        Ys = stage_y(y, k)
        base = rhs(ts, Ys, p)
        J = np.empty((N, s, m, m))                  # d rhs_a / d Y_b
        for bb in range(m):
            e = 1e-7 * (np.abs(Ys[..., bb]) + 1e-4)
            Yp = Ys.copy()
            Yp[..., bb] += e
            J[..., bb] = (rhs(ts, Yp, p) - base) / e[..., None]
        rows, cols, vals = [], [], []

        def add(r, col, v):
            r, col, v = np.broadcast_arrays(r, col, v)
            rows.append(r.ravel())
            cols.append(col.ravel())
            vals.append(v.ravel())
        n_ = np.arange(N)
        kid = lambda j, a: ny + (n_ * s + j) * m + a
        rid = lambda i, a: (n_ * s + i) * m + a
        for i in range(s):
            for a in range(m):
                add(rid(i, a), kid(i, a), np.ones(N))
                for bb in range(m):
                    add(rid(i, a), n_ * m + bb, -J[:, i, a, bb])
                    for j in range(s):
                        add(rid(i, a), kid(j, bb), -J[:, i, a, bb] * h * A[i, j])
        off = N * s * m
        for a in range(m):
            add(off + n_ * m + a, (n_ + 1) * m + a, np.ones(N))
            add(off + n_ * m + a, n_ * m + a, -np.ones(N))
            for j in range(s):
                add(off + n_ * m + a, kid(j, a), -h * b[j])
        for jp in range(q):
            e = 1e-7 * (abs(p[jp]) + 1e-4)
            pp = p.copy()
            pp[jp] += e
            d = -(rhs(ts, Ys, pp) - base) / e
            add(np.arange(off), ny + nk + jp, d.ravel())
        # boundary rows: finite differences on the few entries they depend on
        g0 = bc(y, p)
        off2 = off + N * m
        for i in bc.nodes(y):
            for a in range(m):
                e = 1e-7 * (abs(y[i, a]) + 1e-4)
                yp = y.copy()
                yp[i, a] += e
                add(off2 + np.arange(len(g0)), i * m + a, (bc(yp, p) - g0) / e)
        for jp in range(q):
            e = 1e-7 * (abs(p[jp]) + 1e-4)
            pp = p.copy()
            pp[jp] += e
            add(off2 + np.arange(len(g0)), ny + nk + jp, (bc(y, pp) - g0) / e)
        size = ny + nk + q
        return sparse.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                                 shape=(size, size))

    z = np.concatenate((y0.ravel(), k0.ravel(), p0))
    size = np.inf
    for it in range(maxit):
        r = residual(z)
        lu = splu(jacobian(z))
        dz = -lu.solve(r)
        y, k, p = unpack(z)
        dy, dk, dp = unpack(dz)
        size = max(np.max(np.abs(dy) / (np.max(np.abs(y), axis=0) + 1e-30)),
                   np.max(np.abs(dp) / (np.abs(p) + 1e-3)))
        if size < tol:
            return unpack(z + dz)
        # damping by the natural monotonicity test
        lam = 1.0
        ref = np.linalg.norm(dz[:ny])
        while lam > 1e-3:
            trial = z + lam * dz
            rt = residual(trial)
            if np.all(np.isfinite(rt)) and np.linalg.norm(lu.solve(rt)[:ny]) < (1 - lam / 4) * ref:
                break
            lam *= 0.5
        z = z + lam * dz
    raise RuntimeError(f"Newton did not converge ({size:.2e})")


class BC:
    def __init__(self, fun, nodes):
        self.fun, self.nodes = fun, nodes

    def __call__(self, y, p):
        return np.array(self.fun(y, p))


# ---------------------------------------------------------------- sink flow
def sink(n, K, start=1.0, return_all=False):
    n1 = int(round(0.7 * n))
    n2 = max(int(round(0.08 * n)), 4)
    n3 = n - n1 - n2
    s = np.concatenate((stretched(n1, 1.0, 1e-5 * 800 / n),
                        np.linspace(1.0, C, n2 + 1)[1:], np.linspace(C, 3.0, n3 + 1)[1:]))

    def rhs(t, y, p):
        e99, g0 = p
        f, g = y[..., 0], y[..., 1]
        eta = t * e99
        ee = C * e99
        that = np.abs(g) / abs(g0)
        D = damping(eta * np.sqrt(abs(g0)), that)
        L = D * KAPPA * eta * np.maximum(np.minimum(that ** P, 1.0 - eta / ee), 0.0)
        fp = 2.0 * g / (1.0 + np.sqrt(1.0 + 4.0 * L * L * np.abs(g)))
        return np.stack((e99 * fp, -e99 * K * (1.0 - f * f)), axis=-1)

    i99 = n1
    bc = BC(lambda y, p: [y[0, 0], y[i99, 0] - 0.99, y[-1, 0] - 1.0, (p[1] - y[0, 1]) * 1e3],
            lambda y: [0, i99, len(s) - 1])
    e99, g0 = 8000.0 * start, 0.0025
    f0 = np.where(s < 1, np.minimum(s * e99 * g0, 0.99 * s ** (1 / 7)), 1 - 0.01 * np.exp(-(s - 1) * 8))
    f0[-1] = 1.0
    gg = np.where(s < 1, g0 * (1 - s), 0.0) + 1e-5 * np.maximum(3 - s, 0)
    y0 = np.stack((f0, gg), axis=1)
    y0[0, 1] = g0
    y, k, p = collocate(rhs, s, y0, np.array([e99, g0]), bc)
    e99 = p[0]
    c, b, A = _gauss(2)
    h = np.diff(s)
    fs = y[:-1, None, 0] + h[:, None] * np.einsum("ij,nj->ni", A, k[..., 0])
    theta = e99 * np.sum(h * ((fs * (1 - fs)) @ b))
    disp = e99 * np.sum(h * ((1 - fs) @ b))
    out = {"Re_theta": float(theta), "H": float(disp / theta)}
    if return_all:
        out.update(eta99=float(e99), g0=float(p[1]))
    return out


# ---------------------------------------------------------------- mixing layer
def mixing(n, r, start=1.0):
    """Independent variable theta with U* = (1 - cos theta)/2; unknowns eta, F, g = n f'."""
    base = r / (1 - r)
    marks = [0.01, 0.1, 0.5, 0.9, 0.99]
    th = [0.0] + [float(np.arccos(1 - 2 * u)) for u in marks] + [np.pi]
    lens = np.diff(th)
    cnt = np.maximum(np.round(n * lens / np.pi).astype(int), 4)
    cnt[np.argmax(cnt)] += n - cnt.sum()
    t = np.concatenate([[0.0]] + [np.linspace(th[i], th[i + 1], cnt[i] + 1)[1:] for i in range(len(cnt))])
    idx = np.cumsum(cnt)[:-1]                 # nodes at U* = .01 .1 .5 .9 .99
    i01, i10, i50, i90, i99 = idx

    def rhs(tt, y, p):
        e1, em, e9 = p
        eta, F, g = y[..., 0], y[..., 1], y[..., 2]
        lo, hi = em + C * (e1 - em), em + C * (e9 - em)
        L = KAPPA * (eta - lo) * (hi - eta) / (hi - lo)
        sn = 0.5 * np.sin(tt)
        u = 0.5 * (1 - np.cos(tt))
        w = sn / np.sqrt(np.maximum(g, 1e-14))
        return np.stack((L * w, (u + base) * L * w, -F * sn), axis=-1)

    def zero_node(y):
        k = int(np.searchsorted(y[:, 1], 0.0))
        k = min(max(k - 2, 0), len(y) - 4)
        return range(k, k + 4)

    def eta_at_F0(y):
        ids = list(zero_node(y))
        F = y[ids, 1]
        v = 0.0
        for a in range(4):
            w = 1.0
            for bb in range(4):
                if bb != a:
                    w *= (0.0 - F[bb]) / (F[a] - F[bb])
            v += w * y[ids[a], 0]
        return v

    bc = BC(lambda y, p: [y[0, 2], y[-1, 2], eta_at_F0(y),
                          p[0] - y[i01, 0], p[1] - y[i50, 0], p[2] - y[i99, 0]],
            lambda y: sorted(set([0, len(t) - 1, i01, i50, i99]) | set(zero_node(y))))
    amp = 0.03 * start ** 0.5
    kk = 0.08 * start ** 0.25
    eta0 = kk * (t - np.pi / 2)
    y0 = np.stack((eta0, -4 * amp * np.cos(t), amp * np.sin(t) ** 2), axis=1)
    p0 = np.array([eta0[i01], eta0[i50], eta0[i99]])
    y, k, p = collocate(rhs, t, y0, p0, bc)
    S = (1 + r) / (2 * (1 - r)) * (y[i90, 0] - y[i10, 0])
    return {"S": float(S)}


# ---------------------------------------------------------------- interface
def solve(name, case, n):
    fl = case["flow"]
    n = int(n)
    if fl == "channel":
        return {"Ub_plus": symmetric_ub(n, case["Re_tau"], False)}
    if fl == "pipe":
        ub = pipe_ub(n, case["Re_b"])
        return {"Ub_plus": ub, "lambda": 8.0 / ub ** 2}
    if fl == "open_channel":
        return {"Ub_plus": case["Re_b"] / channel_retau(n, case["Re_b"])}
    if fl == "couette":
        return couette(n, case["Re_c"])
    if fl == "annulus":
        return annulus(n, case["alpha"], case["R_b"])
    if fl == "cp_kkh":
        a, b = cp_fixed_dp(n, case["Re_w"], case["P"], 2.0, 1.0)
        return {"Retau_fixed": a, "Retau_moving": b}
    if fl == "cp_flowrate":
        return cp_flowrate(n, case["Re_q"], case["Re_w"])
    if fl == "cp_cpqs":
        a, _ = cp_fixed_dp(n, case["Re"], case["P"], 2.0, 2.0)
        return {"Retau_fpg": a}
    if fl == "cp_cheng":
        return cp_cheng(n, case["Re"])
    if fl == "rotating_channel":
        Rt = channel_retau(n, case["Re_b"])
        return {"Retau_unstable": Rt, "Retau_stable": Rt}
    if fl == "rotating_pipe":
        return {"lambda": 8.0 / pipe_ub(n, case["Re_b"]) ** 2}
    if fl == "curved_channel":
        return solve_curved(n, case["Re_b"], case["R"])
    if fl in ("compressible_channel", "compressible_pipe"):
        return compressible(n, case["M"], case["Re_b"], case["Pr"], fl.endswith("pipe"))
    if fl == "sink":
        return sink(n, case["K"])
    if fl in ("plane_jet", "round_jet", "plane_wake", "round_wake"):
        if not case.get("source_amplitude"):
            raise ValueError("plain similarity cases are benchmark rows and are not run here")
        return jet(n, fl, case["source_amplitude"])
    if fl == "mixing_layer":
        return mixing(n, case["r"])
    raise ValueError(f"unknown case {name}: {fl}")


if __name__ == "__main__":
    with open(CASES) as fh:
        cases = json.load(fh)["cases"]
    for name, case in cases.items():
        a, b = solve(name, case, 800), solve(name, case, 1600)
        for key in a:
            print(f"{name:22s} {key:15s} n=800 {a[key]:.9g}  n=1600 {b[key]:.9g}  "
                  f"diff {100 * abs(a[key] / b[key] - 1):.2e}%", flush=True)
    lit = solve_curved(1600, cases["curved_channel"]["Re_b"], cases["curved_channel"]["R"], literal=True)
    print("curved_channel, tau = a r + b/r^2 as first printed (not exact), n=1600:",
          {k: float(f"{v:.9g}") for k, v in lit.items()})
