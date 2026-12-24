"""Linearised Navier-Stokes in a pipe about any mean (U_z(r), V(r)), spectral in r. Replaces the finite-volume operator of
screen_v2_3.py, whose second-order averaging between faces and centres biased the azimuthal stresses.

Trial functions are exactly divergence free, satisfy no slip and are regular on the axis (form of Meseguer & Trefethen 2003):
    m != 0:  (-i m r^(s-1) g, D(r^s g), 0)  and  (0, -i k r^(s+1) h, i m r^s h),   s = 2 (m even), 1 (m odd)
    m == 0:  (0, r h, 0)  and  (-i k r g, 0, D(r^2 g)/r)
with g = (1 - r^2)^2 T_2j(r), h = (1 - r^2) T_2j(r). Inner product r dr by Gauss quadrature. Self-contained apart from numpy, scipy.

    python pipe_operator.py waves | critical | size J [N [1]]      checks on exact, published and homogeneous results; no pipe data
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
from multiprocessing import Pool

import numpy as np
from scipy.linalg import get_lapack_funcs, schur


class Radial:
    """Quadrature points and the polynomial tables, shared by all modes."""

    def __init__(self, n, slip=False):
        """slip=True: g = (1 - r^2) T, h = T, no penetration only. For inviscid checks, whose exact solutions slip."""
        self.n = n
        x, w = np.polynomial.legendre.leggauss(2 * n + 12)
        self.r = r = 0.5 * (x + 1)
        self.w = 0.5 * w * r
        P = np.polynomial.polynomial
        th = np.arccos(r)
        j = 2 * np.arange(n)[None]
        T = np.cos(j * th[:, None])
        T1 = j * np.sin(j * th[:, None]) / np.sin(th)[:, None]
        T2 = (r[:, None] * T1 - j**2 * T) / (1 - r[:, None]**2)
        q = 1 - r[:, None]**2
        rr = r[:, None]
        if slip:
            self.g = (q * T, q * T1 - 2 * rr * T, q * T2 - 4 * rr * T1 - 2 * T)
            self.h = (T, T1)
            return
        self.g = (q**2 * T, q**2 * T1 - 4 * rr * q * T, q**2 * T2 - 8 * rr * q * T1 + (12 * rr**2 - 4) * T)
        self.h = (q * T, q * T1 - 2 * rr * T)


def basis(R, m, k):
    """Values B (3 q x N) and gradient pieces of an orthonormal divergence-free basis, rows weighted by sqrt(r dr)."""
    r = R.r[:, None]
    g, g1, g2 = R.g
    h, h1 = R.h
    O = np.zeros_like(g)
    if m == 0:
        u = [np.hstack(x) for x in ((O, -1j * k * r * g), (r * h, O), (O, 2 * g + r * g1))]
        d = [np.hstack(x) for x in ((O, -1j * k * (g + r * g1)), (h + r * h1, O), (O, 3 * g1 + r * g2))]
    else:
        s = 2 if m % 2 == 0 else 1
        a, a1 = r**(s - 1) * g, (s - 1) * r**max(s - 2, 0) * g + r**(s - 1) * g1
        b = s * r**(s - 1) * g + r**s * g1             # D(r^s g)
        b1 = s * (s - 1) * r**max(s - 2, 0) * g + 2 * s * r**(s - 1) * g1 + r**s * g2
        c, c1 = r**(s + 1) * h, (s + 1) * r**s * h + r**(s + 1) * h1
        e, e1 = r**s * h, s * r**(s - 1) * h + r**s * h1
        u = [np.hstack(x) for x in ((-1j * m * a, O), (b, -1j * k * c), (O, 1j * m * e))]
        d = [np.hstack(x) for x in ((-1j * m * a1, O), (b1, -1j * k * c1), (O, 1j * m * e1))]
    ur, ut, uz = u
    sw = np.sqrt(R.w)[:, None]
    Q, X = np.linalg.qr(np.vstack([sw * x for x in u]))
    grad = d + [(1j * m * ur - ut) / r, (1j * m * ut + ur) / r, 1j * m * uz / r]
    G = np.linalg.solve(X.T, np.vstack([sw * x for x in grad]).T).T
    L = -(G.conj().T @ G) - k**2 * np.eye(Q.shape[1])
    return Q, L


def operator(R, mean, m, k, Q, L):
    """Mean-flow terms + viscosity - loss 1/(2T), on the basis. mean = (U, U', V, V', T, nu)."""
    U, Up, V, Vp, T, nu = mean
    r, q = R.r, len(R.r)
    a, b, c = Q[:q], Q[q:2 * q], Q[2 * q:]
    adv = (-1j * (m * V(r) / r + k * U(r)) - 0.5 / T(r))[:, None]
    F = np.vstack([adv * a + (2 * V(r) / r)[:, None] * b, adv * b - (Vp(r) + V(r) / r)[:, None] * a, adv * c - Up(r)[:, None] * a])
    return Q.conj().T @ F + nu * L


def forcing(R, bands, Q, L):
    """Isotropic solenoidal white forcing. bands = [(function of K, strength g(r))]: sum of sqrt(g) f(K) sqrt(g), projected."""
    lam, E = np.linalg.eigh(-L)
    K = np.sqrt(np.maximum(lam, 0))
    QE = Q @ E
    G = 0
    for f, g in bands:
        A = Q.conj().T @ (np.tile(np.sqrt(g(R.r)), 3)[:, None] * QE * np.sqrt(f(K)))
        G = G + A @ A.conj().T
    return G


PAIRS = ((0, 0), (1, 1), (2, 2), (0, 2), (0, 1), (1, 2))          # rr tt zz rz rt tz


def covariance(R, mean, m, k, bands, at):
    """Six stresses at the quadrature points `at` (index array) from one mode, and the largest growth rate."""
    Q, L = basis(R, m, k)
    T, Z = schur(operator(R, mean, m, k, Q, L), output="complex")
    grow = np.diag(T).real.max()
    if grow >= 0:
        return np.zeros((6, len(at))), grow
    F = forcing(R, bands, Q, L)
    X, sc, _ = get_lapack_funcs("trsyl", dtype=complex)(T, T, -Z.conj().T @ F @ Z, tranb="C")
    q = len(R.r)
    P = [(Q[i * q + at] @ Z) / np.sqrt(R.w[at])[:, None] for i in range(3)]
    return np.array([np.einsum("ij,ij->i", P[a] @ X / sc, P[b].conj()).real for a, b in PAIRS]), grow


def modes(nk, kmax):
    x, w = np.polynomial.legendre.leggauss(nk)
    x, w = 0.5 * (x + 1), 0.5 * w
    return [(m, k * sg, (0.5 if m == 0 else 1.0) * kmax * 3 * a**2 * b) for m in range(kmax + 1)
            for k, a, b in zip(kmax * x**3, x, w) for sg in (1, -1)]


# ----- checks ----------------------------------------------------------------------------------------------------------
one, zero, never = (lambda p: np.ones_like(p)), (lambda p: np.zeros_like(p)), (lambda p: 1e30 * np.ones_like(p))


def eig(R, m, k, mean):
    Q, L = basis(R, m, k)
    return np.linalg.eigvals(operator(R, mean, m, k, Q, L))


def waves():
    """Inviscid solid rotation: frequency lam = +-2 k/sqrt(k^2 + xi^2) in the turning frame; at the wall
    xi J_m'(xi) + (2 m/lam) J_m(xi) = 0 for u ~ exp(i(m theta + k z + (lam - m) t))."""
    from scipy.optimize import brentq
    from scipy.special import jv, jvp
    worst = 0
    R = Radial(24, slip=True)
    for m, k in ((0, 2.0), (1, 2.0), (2, 0.5), (3, 1.0), (1, 6.0), (8, 3.0)):
        lam = eig(R, m, k, (zero, zero, lambda p: p, one, never, 0.0)).imag + m
        for sg in (1, -1):
            f = (lambda x: jv(1, x)) if m == 0 else (lambda x: x * jvp(m, x) + sg * m * np.sqrt(k**2 + x**2) / k * jv(m, x))
            xs = np.linspace(0.3, 40, 8000)
            v = f(xs)
            roots = [brentq(f, xs[i], xs[i + 1], xtol=1e-13) for i in range(len(xs) - 1) if v[i] * v[i + 1] < 0][:3]
            for x in roots:
                w = sg * 2 * k / np.sqrt(k**2 + x**2)
                worst = max(worst, min(abs(lam - w)) / abs(w))
    print("inertial waves in a rotating cylinder, 36 frequencies, 48 functions: largest error below 1e-6:", "PASS" if worst < 1e-6 else f"FAIL {worst:.1e}")


def critical():
    """U = 1 - r^2, V = Om r: linear stability. Published for fast rotation: critical U_max R/nu = 82.9 (Pedley 1969; Mackrodt 1976)."""
    R = Radial(16)

    def top(Re, Om):
        mean = (lambda p: 1 - p**2, lambda p: -2 * p, lambda p: Om * p, lambda p: Om * np.ones_like(p), never, 1 / Re)
        return max(Re * eig(R, 1, sg * q / (Om * Re), mean).real.max() for q in np.linspace(20, 160, 29) for sg in (1, -1))
    for Om in (10.0, 100.0):
        lo, hi = 40.0, 160.0
        print(f"growth at Re {lo:.0f}, {hi:.0f}: {top(lo, Om):+.2f} {top(hi, Om):+.2f}")
        for _ in range(16):
            mid = 0.5 * (lo + hi)
            lo, hi = (lo, mid) if top(mid, Om) > 0 else (mid, hi)
        print(f"rotating laminar pipe, wall speed/U_max {Om:.0f}: critical Re {lo:.2f}")
    print("within 0.2% of 82.9:", "PASS" if abs(lo / 82.9 - 1) < 0.002 else "FAIL")


def hat(j):
    return lambda K: np.clip(1 - np.abs(np.log2(np.maximum(K, 1e-9)) - j), 0, None)


def _work(a):
    n, m, k, w, j, mean = a
    R = Radial(n)
    at = np.array([np.searchsorted(R.r, 0.5) - 1, np.searchsorted(R.r, 0.5)])
    out, grow = covariance(R, MEANS[mean], m, k, [(hat(j), one)], at)
    t = (0.5 - R.r[at[0]]) / (R.r[at[1]] - R.r[at[0]])
    return w * (out[:, 0] * (1 - t) + out[:, 1] * t)


LIFE, SH, ROT = 0.05, -40.0, 15.0
MEANS = [(lambda p: SH * p**2, lambda p: 2 * SH * p, lambda p, e=e: ROT * p**(1 + e), lambda p, e=e: ROT * (1 + e) * p**e,
          lambda p: LIFE * np.ones_like(p), 1e-9) for e in (0.0, 1.0)]


def size(j, n=None, swirls=(0, 1)):
    """All eddies in one octave about K R = 2^j; stresses at r = 0.5 against homogeneous theory at the local gradients."""
    import screen_v2_1 as h
    n = n or {2: 24, 3: 40, 4: 60, 5: 90}[j]             # shear turns eddies to finer scales: fewer functions give errors of 0.005 to 0.03
    with Pool(4) as p:
        for e in swirls:
            tot = sum(p.imap_unordered(_work, [(n, m, k, w, j, e) for m, k, w in modes(18, 2**(j + 1))], 8))
            tot = tot / tot[:3].sum()
            H = h.stress(SH * LIFE, ROT * 0.5**e * LIFE, e * ROT * 0.5**e * LIFE, "base")[0]
            H = np.array([H[1], H[2], H[0], H[3], H[5], H[4]]) / H[:3].sum()
            d = tot - H
            print(f"K R {2**j:<3} n {n:<3} swirl r^{1 + e}  difference (rr tt zz rz rt tz) " + " ".join(f"{v:+.4f}" for v in d)
                  + f"   rt x (K R)^2 {d[4] * 4**j:+.2f}  tz x (K R)^2 {d[5] * 4**j:+.2f}", flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    {"waves": waves, "critical": critical, "size": lambda: size(int(a[1]), int(a[2]) if len(a) > 2 else None, (0,) if len(a) > 3 else (0, 1))}[a[0]]()
