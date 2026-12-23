"""The eight laws, coded from the card texts (not from the card scripts).  Wall units.

law(card, geom, const=None, **mv) returns shear(y, tau, h) -> S+.
geom: "channel", "pipe", "plate" or "forced" (the starter's thought experiments, read as channels).
const: the card's channel constant (None: the handed value).
mv: moved numbers and switches: area=False removes the pipe term; upper="H" (card 1 plate).
"""
import numpy as np
from scipy.optimize import brentq

HANDED = {1: 31.4, 2: 26.09, 3: None, 4: 23.9, 5: 29.106, 6: 0.4185, 7: 27.82, 8: 25.067}
NAME = {1: "A", 2: "A", 4: "A", 5: "A", 6: "kappa", 7: "A", 8: "R1"}
BRACKET = {1: (24, 46), 2: (22, 32), 4: (18, 30), 5: (27, 31), 6: (0.39, 0.45), 7: None, 8: (24, 27)}


def balance(t, l2):
    """S + l^2 S|S| = t"""
    t = np.asarray(t, float)
    return 2 * t / (1 + np.sqrt(1 + 4 * l2 * np.abs(t)))


def stress_fn(geom, y, tau, h):
    if geom in ("channel", "pipe"):
        return lambda z: 1 - np.asarray(z, float) / h
    return lambda z: np.interp(z, y, tau, right=0.0)


def first_height(tf, top, level, y=None):
    """lowest z in (0, top] with z sqrt|t(z)| = level; (None, z_max) if there is none"""
    z = np.linspace(0, top, 20001)
    if y is not None:
        z = np.unique(np.r_[z, y[y <= top]])
    f = lambda v: v * np.sqrt(np.abs(tf(v)))
    q = f(z)
    hit = np.nonzero(q >= level)[0]
    if hit.size:
        i = hit[0]
        return brentq(lambda v: f(v) - level, z[i - 1], z[i], xtol=1e-12), None
    # refine the maximum: the level may be reached between grid points
    i = int(np.argmax(q))
    fine = np.linspace(z[max(i - 1, 0)], z[min(i + 1, len(z) - 1)], 2001)
    j = int(np.argmax(f(fine)))
    return None, float(fine[j])


GL_X, GL_W = np.polynomial.legendre.leggauss(160)
GL_X, GL_W = (GL_X + 1) / 2, GL_W / 2


# ---------------------------------------------------------------- card 1
def card1(geom, A, thr=1.0, power=0.25, upper=None, area=True):
    def shear(y, tau, H):
        y = np.asarray(y, float)
        tf = stress_fn(geom, y, tau, H)
        h0, _ = first_height(tf, H, thr * A, None if geom in ("channel", "pipe") else y)
        v = np.zeros_like(y)
        if h0 is not None:
            M = np.minimum(np.maximum(y, h0), H * (1 - 1e-6))
            if geom == "channel":
                v = np.sqrt((1 - M / H) / (1 + M / H))
            elif geom == "pipe":
                if not area:
                    v = np.sqrt((1 - M / H) / (1 + M / H))
                else:
                    # h = H - (H - M) s^2 removes the root at the axis
                    s = GL_X
                    span = (H - M)[:, None]
                    h = H - span * s**2
                    jac = 2 * span * s * GL_W
                    n = 2 * M[:, None] ** 2 / h**3
                    a = ((H - h) / (H - y[:, None]).clip(1e-9)) ** (2 * power)
                    v = np.sqrt((n * (1 - h / H) * a * jac).sum(1) / (n * jac).sum(1))
            else:
                # births from M to top: log variable, split at the end of the given stress
                top = H
                if geom == "plate" and upper != "H":
                    top = 2 * H
                g = (lambda h: 1 / (1 + 5.5 * (h / H) ** 6)) if geom == "plate" else (lambda h: np.ones_like(h))
                z = np.linspace(np.log(M.min()), np.log(top), 40001)
                h = np.exp(z)
                w = 2 / h**2 * g(h)                      # n dh without M^2, in dln h
                num = w * np.clip(tf(h), 0, None)

                def tail(f):
                    c = np.r_[0, np.cumsum(np.diff(z) * (f[1:] + f[:-1]) / 2)]
                    return c[-1] - np.interp(np.log(M), z, c)
                v = np.sqrt(tail(num) / np.maximum(tail(w), 1e-300))
        theta = 0.41 * y * (1 - np.exp(-y / A)) * v
        out = np.zeros_like(y)
        k = theta > 0
        R = 1 - (1 + 1 / (1.5 * theta[k])) ** -1.5
        l2 = (1 - R) / R**2
        t = np.clip(tau, 0, None)
        out[k] = balance(t[k], l2)
        out[~k] = t[~k]                                  # theta -> 0: R -> 1, l -> 0, S = tau
        return out
    return shear


# ---------------------------------------------------------------- card 2
def card2(geom, A, c1=11.25, c2=2756.0, chi=2 / 3, area=True, readingJ="wall"):
    def shear(y, tau, h):
        y = np.asarray(y, float)
        if geom == "channel" or (geom == "pipe" and area == False):
            p = 1.0 / h
        elif geom == "pipe":
            p = chi * 2.0 / h
        elif geom == "plate":
            p = 0.0
        else:   # forced: J = mean force density at the wall = -d tau/dy at the wall
            p = -(tau[1] - tau[0]) / (y[1] - y[0])
        w = 0.40 * y * (1 - np.exp(-y / A))
        l = w / (1 + (w / (0.12 * h)) ** 4) ** 0.25 * np.exp(-(c1 * p + c2 * max(p, 0) ** 2))
        return balance(np.clip(tau, 0, None), l**2)
    return shear


# ---------------------------------------------------------------- card 3
def card3(geom, const=None, damp=635.04, power=1.278, area=True):
    def shear(y, tau, h):
        y = np.asarray(y, float)
        a = np.clip(1 - y / h, 0, None) if (geom == "pipe" and area) else 1.0
        T = np.abs(tau)
        M = 0.160801 * y**2 * (1 - np.exp(-np.sqrt(y * y * T / damp))) ** 2 * np.minimum(T, 1) ** power * a**0.704
        return balance(tau, M)
    return shear


# ---------------------------------------------------------------- card 4
def green(y, Q, Qinf, L):
    """Phi - L^2 Phi'' = Q on the half line, Phi'(0) = 0: images; Q piecewise linear on y, Qinf beyond y[-1]"""
    d = np.diff(y) / L
    e = np.exp(-d)
    s = np.diff(Q) / np.diff(y) * L                      # slope per L
    w0 = -np.expm1(-d)                                   # int_0^d e^{-(d-x)} dx
    w1 = d - w0                                          # int_0^d x e^{-(d-x)} dx
    up = Q[:-1] * w0 + s * w1                            # from below
    dn = Q[1:] * w0 - s * w1                             # from above
    n = len(y)
    F = np.zeros(n)
    B = np.zeros(n)
    B[-1] = Qinf
    for i in range(1, n):
        F[i] = F[i - 1] * e[i - 1] + up[i - 1]
    for i in range(n - 2, -1, -1):
        B[i] = B[i + 1] * e[i] + dn[i]
    return 0.5 * (F + B + B[0] * np.exp(-y / L))


def card4(geom, A, L=25.0, area=True):
    cache = {}

    def base(Y):
        if Y not in cache:
            y = np.r_[0, np.geomspace(0.02, 1.0, 100), np.arange(1.25, 400, 0.25), np.arange(400, Y, 2.0), Y]
            l0 = 0.4 * y * (1 - np.exp(-y / A))
            s0 = balance(1.0, l0**2)
            Q = 0.4 * y * (1 - s0) * s0
            cache[Y] = green(y, Q, Q[-1], L), y
        return cache[Y]

    def shear(yin, tin, h):
        yin = np.asarray(yin, float)
        edge = 1.6 * h if geom == "plate" else yin[-1]
        Y = float(max(3000.0, 2 * edge + 25 * L))
        top = 2 * edge if geom in ("channel", "forced") else edge
        phi0, y0 = base(Y)
        y = np.unique(np.r_[y0, yin[yin <= edge], edge, top, 2 * edge - y0[(y0 > 0) & (y0 < edge) & (y0 > edge - 60)]])
        y = y[(y >= 0) & (y <= Y)]
        y = y[np.r_[True, np.diff(y) > 1e-7]]
        phi0 = np.interp(y, y0, phi0)
        inflow = y <= edge + 1e-9
        tau = np.where(inflow, np.interp(y, yin, tin, right=0.0), 0.0)
        us = np.sqrt(np.abs(tau).max()) if geom == "plate" else 1.0
        l0 = 0.4 * y * (1 - np.exp(-y / A))
        S = np.where(tau > 0, balance(tau, l0**2), 0.0)
        for _ in range(4000):
            Q = np.where(inflow, 0.4 * y * (tau - S) * S / us, 0.0)
            if geom in ("channel", "forced") or (geom == "pipe" and not area):
                m = (y > edge) & (y <= 2 * edge)
                Q = np.where(m, np.interp(2 * edge - y, y[inflow], Q[inflow]), Q)
            r = np.clip(green(y, Q, 0.0, L) / phi0, 0, None)
            r[0] = 1.0
            new = np.where(tau > 0, balance(tau, (l0 * r) ** 2), 0.0)
            change = np.max(np.abs(new - S))
            if change < 1e-6:
                S = new
                break
            S = 0.5 * (S + new)
        else:
            raise RuntimeError("card 4: no convergence")
        return np.interp(yin, y, S)
    return shear


# ---------------------------------------------------------------- card 5
BX, BW = np.polynomial.legendre.leggauss(96)


def card5_factor(tf, A, lo=10.0, hi=40.0, breaks=None):
    edges = np.r_[lo, hi] if breaks is None else np.r_[lo, breaks[(breaks > lo) & (breaks < hi)], hi]
    z = np.concatenate([a + (b - a) * (BX + 1) / 2 for a, b in zip(edges[:-1], edges[1:])])
    w = np.concatenate([(b - a) * BW / 2 for a, b in zip(edges[:-1], edges[1:])])
    t = tf(z)
    lw = 0.4 * z * (1 - np.exp(-z / A))
    sw = balance(1.0, lw**2)
    g = sw * (1 - sw)

    def excess(q):
        S = balance(t, (q * lw) ** 2)
        return float(w @ (S * (t - S) - t * g))

    q = 2.5
    f = excess(q)
    while q > 0.05 + 1e-12:
        q2 = max(q - 0.01, 0.05)
        f2 = excess(q2)
        if f * f2 <= 0:
            return brentq(excess, q2, q, xtol=1e-13)
        q, f = q2, f2
    return np.nan


def card5(geom, A, lo=10.0, hi=40.0, area=True):
    def shear(y, tau, h):
        y = np.asarray(y, float)
        tf = stress_fn(geom, y, tau, h)
        lam = card5_factor(tf, A, lo, hi, None if geom in ("channel", "pipe") else y)
        lw = 0.4 * y * (1 - np.exp(-y / A))
        return balance(tau, (lam * lw) ** 2)
    return shear


# ---------------------------------------------------------------- card 6
def card6(geom, kappa, hold=40.0, area=True):
    def shear(y, tau, h):
        y = np.asarray(y, float)
        tf = stress_fn(geom, y, tau, h)
        a = (lambda v: 1 - v / h) if (geom == "pipe" and area) else (lambda v: np.ones_like(v, float))
        z = np.linspace(0, min(hold, h), 4001)
        tmax = np.maximum.accumulate(np.abs(tf(z)))
        q = z * np.sqrt(tmax)
        yo = float(np.interp(hold, q, z)) if q[-1] >= hold else float(h if h < hold else z[-1])
        if h >= hold and q[-1] < hold:
            z = np.linspace(0, h, 40001)
            tmax = np.maximum.accumulate(np.abs(tf(z)))
            q = z * np.sqrt(tmax)
            yo = float(z[np.argmax(q >= hold)]) if q.max() >= hold else float(h)
        g = np.maximum(tf(yo) / np.interp(yo, z, tmax) * a(yo) / a(np.minimum(y, yo)), 0)
        e = np.clip((y - yo) / h, 0, 1)
        F = (2 - e) * (3 - 4 * e + 2 * e**2) / 6
        D = 1 - np.exp(-y / 26.0)
        K = 1 + g * (np.sqrt(1 + 4 * (kappa * y * F * D) ** 2) - 1) / 2
        return tau / K
    return shear


# ---------------------------------------------------------------- card 7
def card7(geom, A, T=100.0, area=True):
    def shear(y, tau, h):
        y = np.asarray(y, float)
        if geom in ("channel", "pipe"):
            gw = 1.0 / h
        elif geom == "plate":
            gw = 0.0
        else:
            gw = -(tau[1] - tau[0]) / (y[1] - y[0])
        phi = 1 - np.exp(-max(gw, 0) * T * np.exp(-y / np.sqrt(T)))
        l = np.minimum(0.4 * y, 0.14 * h) * (1 - np.exp(-y / A))
        Sb = balance(tau, l**2)
        return np.maximum(Sb + phi * (tau - Sb), 0)
    return shear


# ---------------------------------------------------------------- card 8
def card8(geom, R1, k=1.0, area=True):
    def shear(y, tau, h):
        y = np.asarray(y, float)
        tf = stress_fn(geom, y, tau, h)
        top = h if geom in ("channel", "pipe") else float(y[-1])
        z, zmax = first_height(tf, top, k * R1, None if geom in ("channel", "pipe") else y)
        if z is None:
            z = zmax
        b = np.maximum(y, z)
        tb = np.abs(tf(b))
        a = np.clip(1 - b / h, 0, None) if (geom == "pipe" and area) else 1.0
        l = 0.401 * y * (1 - np.exp(-y * np.sqrt(tb) / R1)) * np.minimum(tb, 1) ** 0.639 * a**0.352
        return balance(tau, l**2)
    return shear


CARD = {1: card1, 2: card2, 3: card3, 4: card4, 5: card5, 6: card6, 7: card7, 8: card8}


def law(card, geom, const=None, **mv):
    c = HANDED[card] if const is None else const
    return CARD[card](geom, c, **mv)
