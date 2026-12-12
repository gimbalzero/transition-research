"""Linear operators of a given mean flow (D49): optimal transient growth of streaks in a channel, and inviscid
spatial amplification of self-similar jets. Diagnostics only; no closure uses this module.

Channel: streamwise-uniform disturbances (alpha = 0) u, v, w, p ~ exp(i beta z) on the measured mean U(y), walls at
y = +-1 (units h, u_tau), viscosity nu on the disturbance. Optimal energy gain over a horizon T from the eigenvector
expansion (Schmid & Henningson 2001, ch. 4); the optimal response's energy envelope gives a centre y_c and a
half-power width w.
Jets: Rayleigh equation in pressure form, shot from the decaying far field; spatial modes continued in frequency.
"""
from __future__ import annotations

import numpy as np
import scipy.linalg as sla
from scipy.integrate import solve_ivp
from scipy.special import kve


def cheb(N):
    x = np.cos(np.pi * np.arange(N + 1) / N)
    c = np.hstack([2.0, np.ones(N - 1), 2.0]) * (-1.0) ** np.arange(N + 1)
    X = np.tile(x, (N + 1, 1)).T
    D = np.outer(c, 1.0 / c) / (X - X.T + np.eye(N + 1))
    D -= np.diag(D.sum(axis=1))
    return D, x


def clenshaw_curtis(N):
    th = np.pi * np.arange(N + 1) / N
    w = np.zeros(N + 1)
    v = np.ones(N - 1)
    if N % 2 == 0:
        w[0] = w[N] = 1.0 / (N**2 - 1)
        for k in range(1, N // 2):
            v -= 2 * np.cos(2 * k * th[1:-1]) / (4 * k * k - 1)
        v -= np.cos(N * th[1:-1]) / (N**2 - 1)
    else:
        w[0] = w[N] = 1.0 / N**2
        for k in range(1, (N - 1) // 2 + 1):
            v -= 2 * np.cos(2 * k * th[1:-1]) / (4 * k * k - 1)
    w[1:-1] = 2 * v / N
    return w


def streak_modes(N, beta, nu, dUdy, parity=-1):
    """Eigenpairs for alpha = 0. dUdy(eta): dU/dy on the lower half (eta = distance from the lower wall in h).
    parity = -1: channel (U' odd about the centre); +1: Couette (U' even)."""
    D, y = cheb(N)
    eta = 1 - np.abs(y)
    U1 = dUdy(eta) * np.where(y < 0, 1.0, float(parity))
    M = N + 1
    I = np.eye(M)
    Z = np.zeros((M, M))
    L = nu * (D @ D - beta**2 * I)
    A = np.block([[-L, np.diag(U1), Z, Z], [Z, -L, Z, D], [Z, Z, -L, 1j * beta * I],
                  [Z, D, 1j * beta * I, Z]]).astype(complex)
    B = np.zeros((4 * M, 4 * M), complex)
    for k in range(3):
        B[k * M:(k + 1) * M, k * M:(k + 1) * M] = 1j * I
    for k in range(3):
        for i in (0, N):
            A[k * M + i] = 0
            A[k * M + i, k * M + i] = 1
            B[k * M + i] = 0
    lam, V = sla.eig(A, B)
    ok = np.isfinite(lam) & (lam.imag < 5) & (lam.imag > -1e4) & (np.abs(lam.real) < 200)
    return y, lam[ok], V[:, ok], clenshaw_curtis(N)


def optimal_response(y, om, V, w, T, keep=200):
    """Optimal energy gain at horizon T and the response's energy envelope E(y)."""
    M = len(y)
    o = np.argsort(-om.imag)[:keep]
    om, V = om[o], V[:, o]
    Vu = V[:3 * M]
    W = sum((np.conj(Vu[k * M:(k + 1) * M]).T * w) @ Vu[k * M:(k + 1) * M] for k in range(3))
    W = 0.5 * (W + W.conj().T)
    ev, Q = np.linalg.eigh(W)
    g = ev > 1e-11 * ev.max()
    F = (Q[:, g] * np.sqrt(ev[g])).conj().T
    Fp = np.linalg.pinv(F)
    Uu, s, _ = np.linalg.svd(F @ (np.exp(-1j * om * T)[:, None] * Fp))
    resp = Vu @ (Fp @ Uu[:, 0] * s[0])
    E = sum(np.abs(resp[k * M:(k + 1) * M]) ** 2 for k in range(3))
    return s[0] ** 2, E


def envelope(y, E):
    """Lower half: centre = peak height (from the wall), width = extent where E >= half the peak. The peak is
    refined by a parabola through the three nodes around the largest value, and each half-power edge by linear
    interpolation between the nodes that bracket it (not read on grid nodes)."""
    eta = 1 + y
    m = y <= 0
    e, Eh = eta[m][::-1], E[m][::-1]               # increasing eta
    i = int(np.argmax(Eh))
    if 0 < i < len(e) - 1:
        c = np.polyfit(e[i - 1:i + 2], Eh[i - 1:i + 2], 2)
        ec = -c[1] / (2 * c[0]) if c[0] < 0 else e[i]
        ec = float(np.clip(ec, e[i - 1], e[i + 1]))
        Ep = float(np.polyval(c, ec)) if c[0] < 0 else Eh[i]
    else:
        ec, Ep = e[i], Eh[i]
    half = 0.5 * Ep
    lo = i
    while lo > 0 and Eh[lo - 1] >= half:
        lo -= 1
    e_lo = e[0] if lo == 0 else e[lo - 1] + (half - Eh[lo - 1]) * (e[lo] - e[lo - 1]) / (Eh[lo] - Eh[lo - 1])
    hi = i
    while hi < len(e) - 1 and Eh[hi + 1] >= half:
        hi += 1
    e_hi = e[-1] if hi == len(e) - 1 else e[hi] + (Eh[hi] - half) * (e[hi + 1] - e[hi]) / (Eh[hi] - Eh[hi + 1])
    return float(ec), float(e_hi - e_lo)


def optimal_map(dUdy, Re, N, betas, Tplus, parity=-1, keep=200):
    """For each horizon T+: beta* (the best grid beta refined by a parabola in (ln beta, ln G) through it and its
    neighbours), the gain, and the response's centre y_c/h and width w/h (at the best grid beta). Molecular
    viscosity 1/Re only."""
    res = {}
    for b in betas:
        y, om, V, w = streak_modes(N, b, 1.0 / Re, dUdy, parity)
        res[b] = [optimal_response(y, om, V, w, T / Re, keep=keep) for T in Tplus]
    lb = np.log(np.asarray(betas))
    out = []
    for j, T in enumerate(Tplus):
        lg = np.log([res[b][j][0] for b in betas])
        k = int(np.argmax(lg))
        bstar = float(betas[k])
        if 0 < k < len(betas) - 1:
            c = np.polyfit(lb[k - 1:k + 2], lg[k - 1:k + 2], 2)
            if c[0] < 0:
                bstar = float(np.exp(np.clip(-c[1] / (2 * c[0]), lb[k - 1], lb[k + 1])))
        G, E = res[betas[k]][j]
        yc, wd = envelope(y, E)
        out.append((T, bstar, G, yc, wd))
    return out


# ---------------------------------------------------------------- inviscid jets (Rayleigh, pressure form)

def rayleigh_mismatch(a, om, U, U1, kind, Y, eps=1e-3, rtol=1e-9):
    c = om / a
    if isinstance(kind, str):
        def rhs(t, q):
            return [q[1], 2 * U1(t) / (U(t) - c) * q[1] + a * a * q[0]]
        s = solve_ivp(rhs, (Y, 0.0), np.array([1.0 + 0j, -a]), rtol=rtol, atol=1e-12, method="DOP853")
        p, dp = s.y[0, -1], s.y[1, -1]
        return (p if kind == "sinuous" else dp) / (abs(p) + abs(dp))
    n = kind
    def rhs(r, q):
        return [q[1], -(1 / r - 2 * U1(r) / (U(r) - c)) * q[1] + (a * a + n * n / r**2) * q[0]]
    z = a * Y
    g0 = a * (-kve(n - 1, z) / kve(n, z) - n / z)
    si = solve_ivp(rhs, (Y, 1.0), np.array([1.0 + 0j, g0]), rtol=rtol, atol=1e-12, method="DOP853")
    q0 = np.array([eps**n + 0j, n * eps ** (n - 1) + 0j]) if n else np.array([1.0 + 0j, 0j])
    so = solve_ivp(rhs, (eps, 1.0), q0, rtol=rtol, atol=1e-14, method="DOP853")
    (p1, d1), (p2, d2) = si.y[:, -1], so.y[:, -1]
    return (p1 * d2 - p2 * d1) / ((abs(p1) + abs(d1)) * (abs(p2) + abs(d2)))


def secant(f, x0, x1, tol=1e-9, itmax=60):
    f0, f1 = f(x0), f(x1)
    for _ in range(itmax):
        if f1 == f0:
            break
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        x0, f0, x1, f1 = x1, f1, x2, f(x2)
        if abs(x1 - x0) < tol * max(1.0, abs(x1)):
            return x1
    raise RuntimeError("secant failed")


def spatial_gain_integral(U, U1, kind, a0, om0_guess, Y, npts=20):
    """J = int (-alpha_i) d(omega)/omega over the unstable band (profile units), by continuation in omega from a
    temporal mode at alpha = a0."""
    wt = secant(lambda om: rayleigh_mismatch(a0, om, U, U1, kind, Y), om0_guess, om0_guess * 1.001 + 1e-4j)
    w0 = wt.real
    for fac in (0.7, 1.0, 0.4, 1.5):
        try:
            a_start = secant(lambda a: rayleigh_mismatch(a, w0, U, U1, kind, Y),
                             a0 - 1j * wt.imag / (w0 / a0) * fac, (a0 - 1j * wt.imag / (w0 / a0) * fac) * 1.001 + 1e-4j)
            if a_start.imag < 0 and abs(a_start.real - a0) < 0.3 * a0:
                break
        except RuntimeError:
            continue
    else:
        raise RuntimeError("no spatial start")
    out = {w0: a_start}
    for f in (1.0 + 1.0 / npts, 1.0 - 1.0 / npts):
        wq, a, ap, wp = w0, a_start, None, None
        for _ in range(40 * npts):
            wn = wq * f
            g = a * wn / wq if ap is None else a + (a - ap) * (wn - wq) / (wq - wp)
            try:
                an = secant(lambda x: rayleigh_mismatch(x, wn, U, U1, kind, Y), g, g * 1.001 + 1e-4j)
            except RuntimeError:
                break
            if -an.imag < 1e-4 or an.real <= 0 or abs(an - g) > 0.2 * abs(g):
                break
            ap, wp, wq, a = a, wq, wn, an
            out[wq] = a
            if wq < 2e-3 * w0:
                break
    ws = np.array(sorted(out))
    gi = np.array([-out[k].imag for k in ws])
    J = float(np.sum(0.5 * (gi[1:] + gi[:-1]) * np.diff(np.log(ws))) + gi[0])
    return J, float(gi.max())
