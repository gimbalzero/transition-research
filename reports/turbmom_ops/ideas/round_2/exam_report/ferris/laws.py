"""The eight laws coded from the cards (examiner's own code; shares no routine with the card scripts).

law(y, tau, h, geom, p) -> S+   geom: "channel" | "pipe" | "plate" | "forced"
  channel and pipe: the internal quantities come from tau = 1 - y/h (nothing is read off the caller's grid);
  plate and forced: from prof=(y_profile, tau_profile).
p: dict of constants; p["pipe"]=False switches the pipe term off.
"""
import numpy as np


class NoSolution(RuntimeError):
    pass


GX, GW = np.polynomial.legendre.leggauss(64)


def split(l2, t):
    """root of S + l^2 S|S| = t"""
    return 2 * t / (1 + np.sqrt(1 + 4 * l2 * np.abs(t)))


def stress_of(geom, h, prof):
    if geom in ("channel", "pipe"):
        return lambda z: 1 - np.asarray(z, float) / h
    py, pt = prof
    return lambda z: np.interp(z, py, pt, right=0.0)


def wall_slope(geom, h, prof):
    if geom in ("channel", "pipe"):
        return 1.0 / h
    if geom == "plate":
        return 0.0
    py, pt = prof
    return -(pt[1] - pt[0]) / (py[1] - py[0])


def pipe_on(geom, p):
    return geom == "pipe" and p.get("pipe", True)


# ---------------------------------------------------------------- card 1
def card1(y, tau, h, geom, p, prof=None):
    A, H = p["A"], float(h)
    idx, spread = p.get("index", 2.5), p.get("spread", 0.25)
    floor = p.get("floor", 1.0) * A
    tf = stress_of(geom, h, prof)
    z = np.linspace(0, H, 200001)[1:]
    q = z * np.sqrt(np.maximum(tf(z), 0)) - floor
    if not np.any(q >= 0):
        return np.array(tau, float)            # no floor height: v = 0, laminar, S = tau
    k = int(np.argmax(q >= 0))
    h0 = z[k] if k == 0 else z[k - 1] - q[k - 1] * (z[k] - z[k - 1]) / (q[k] - q[k - 1])
    M = np.minimum(np.maximum(y, h0), H * (1 - 1e-6))
    top = p.get("plate_top", 2.0) * H if geom == "plate" else H
    if geom == "channel":
        v2 = (1 - M / H) / (1 + M / H)
    else:
        lo = (M / top) ** 2                   # u = (M/h)^2 carries the birth density h^-3 uniformly
        lo = np.minimum(lo, 1.0)
        if geom == "plate" or geom == "forced":
            # piecewise stress: many midpoints on the exact interval
            s = (np.arange(4000) + 0.5) / 4000
            v2 = np.empty_like(M)
            for i, m in enumerate(M):
                u = lo[i] + (1 - lo[i]) * s
                hh = m / np.sqrt(u)
                g = 1 / (1 + 5.5 * (hh / H) ** 6) if geom == "plate" else 1.0
                v2[i] = np.sum(g * np.maximum(tf(hh), 0)) / np.sum(g * np.ones_like(hh))
        else:
            u = lo[:, None] + (1 - lo)[:, None] * (GX + 1) / 2
            hh = M[:, None] / np.sqrt(u)
            w = np.maximum(1 - hh / H, 0)
            if pipe_on(geom, p):
                w = w * np.maximum((H - hh) / (H - np.minimum(y, H * (1 - 1e-6)))[:, None], 0) ** (2 * spread)
            v2 = w @ GW / 2
    theta = 0.41 * y * -np.expm1(-y / A) * np.sqrt(v2)
    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        x = 1.0 / ((idx - 1) * theta)
        R = -np.expm1(-(idx - 1) * np.log1p(x))
        l2 = (1 - R) / R**2
        S = np.where(theta > 0, 2 * tau / (1 + np.sqrt(1 + 4 * l2 * np.maximum(tau, 0))), tau)
    return S


# ---------------------------------------------------------------- card 2
def card2(y, tau, h, geom, p, prof=None):
    A = p["A"]
    if geom == "channel":
        load = 1.0 / h
    elif geom == "pipe":
        load = 2.0 / h * (p.get("chi", 2 / 3) if p.get("pipe", True) else 1.0)
        if not p.get("pipe", True):
            load = 1.0 / h                    # term off: the channel's load
    else:
        load = wall_slope(geom, h, prof)      # J = wall flux = -d tau/dy at the wall; 0 on the plate
    w = p.get("kappa", 0.40) * y * -np.expm1(-y / A)
    length = w / (1 + (w / (0.12 * h)) ** 4) ** 0.25
    with np.errstate(over="ignore"):
        length = length * np.exp(-(p.get("c1", 11.25) * load + p.get("c2", 2756.0) * max(load, 0.0) ** 2))
    t = np.maximum(tau, 0)
    return split(length**2, t)


# ---------------------------------------------------------------- card 3
def card3(y, tau, h, geom, p, prof=None):
    a = 1 - y / h if pipe_on(geom, p) else np.ones_like(y)
    D = -np.expm1(-np.sqrt(y * y * np.abs(tau) / p.get("q0", 635.04)))
    M = 0.160801 * y**2 * D**2 * np.minimum(np.abs(tau), 1) ** p.get("power", 1.278) * np.maximum(a, 0) ** 0.704
    return split(M, tau)


# ---------------------------------------------------------------- card 4
def _green(x, Q, L, Btail=0.0):
    """Phi - L^2 Phi'' = Q on the half line, Phi'(0)=0; Q piecewise linear on x, zero beyond x[-1] except for Btail = B(x[-1])"""
    d = np.diff(x)
    e = np.exp(-d / L)
    slope = np.diff(Q) / d
    # exact integrals of linear Q against the exponential kernel over each interval
    one = -np.expm1(-d / L)
    fwd = 0.5 * (Q[1:] * one - slope * L * (one - (d / L) * e))       # (1/2L) int e^{-(x1-s)/L} Q ds
    bwd = 0.5 * (Q[:-1] * one + slope * L * (one - (d / L) * e))      # (1/2L) int e^{-(s-x0)/L} Q ds
    F, B = np.zeros_like(x), np.zeros_like(x)
    for i in range(len(d)):
        F[i + 1] = F[i] * e[i] + fwd[i]
    B[-1] = Btail
    for i in range(len(d) - 1, -1, -1):
        B[i] = B[i + 1] * e[i] + bwd[i]
    return F + B + np.exp(-x / L) * B[0]


_phi0 = {}


def _stretched(top, n):
    return top * np.expm1(7 * np.linspace(0, 1, n)) / np.expm1(7)


def _solve4(tf, h, geom, p):
    A, L, kappa = p["A"], p.get("L", 25.0), 0.40
    n = p.get("n4", 1500)
    base = lambda x: (kappa * x * -np.expm1(-x / A)) ** 2
    if geom == "plate":
        edge = 1.6 * h
        x = np.union1d(_stretched(edge, n), np.linspace(0, edge, n))
        xx = x
    else:
        edge = h
        x = np.union1d(_stretched(h, n), np.linspace(0, h, n))
        if geom in ("channel", "forced") or (geom == "pipe" and not p.get("pipe", True)):
            xx = np.concatenate([x, (2 * h - x[::-1])[1:]])     # mirror image of the near half
        else:
            xx = x
    t = tf(x)
    us = np.sqrt(np.max(np.abs(t))) if geom == "plate" else 1.0
    key = (A, L, n, len(xx), float(xx[-1]))
    top0 = max(3000.0, xx[-1]) + 40 * L
    g = np.union1d(_stretched(top0, 3 * n), np.arange(0, 600, 0.25))
    g = np.union1d(g, x)
    s0 = split(base(g), 1.0)
    Q0 = kappa * g * (1 - s0) * s0
    phi0 = np.interp(x, g, _green(g, Q0, L, Btail=0.5 * Q0[-1]))
    l0sq = base(x)
    S = np.where(t > 0, split(l0sq, np.maximum(t, 0)), 0.0)
    tail = xx[-1] + np.arange(1, 2) * 1e-9
    for it in range(4000):
        load = kappa * x * (t - S) * S / us
        if len(xx) > len(x):
            full = np.concatenate([load, load[::-1][1:]])
        else:
            full = load
        phi = _green(xx, full, L)[: len(x)]
        r = np.ones_like(x)
        r[1:] = np.maximum(phi[1:] / np.maximum(phi0[1:], 1e-30), 0)
        new = np.where(t > 0, split(l0sq * r * r, np.maximum(t, 0)), 0.0)
        if np.max(np.abs(new - S)) < p.get("tol4", 1e-8):
            return x, r
        S = 0.5 * (S + new)
    raise NoSolution("card 4 iteration did not converge")


def card4(y, tau, h, geom, p, prof=None):
    x, r = _solve4(stress_of(geom, h, prof), h, geom, p)
    share = np.interp(y, x, r)
    l = 0.40 * y * -np.expm1(-y / p["A"]) * share
    return np.where(tau > 0, split(l * l, np.maximum(tau, 0)), 0.0)


# ---------------------------------------------------------------- card 5
def factor5(tf, p, info=False):
    A = p["A"]
    a, b = p.get("band", (10.0, 40.0))
    z = a + (b - a) * (GX + 1) / 2
    w = GW * (b - a) / 2
    lw = 0.40 * z * -np.expm1(-z / A)
    x = split(lw**2, 1.0)
    g = x * (1 - x)
    t = tf(z)

    def excess(lam):
        S = split(np.multiply.outer(np.atleast_1d(lam) ** 2, lw**2), t)
        return (S * (t - S) - t * g) @ w

    lams = np.linspace(0.05, 2.5, 4901)
    v = excess(lams)
    idx = np.nonzero(v[:-1] * v[1:] <= 0)[0]
    if not len(idx):
        raise NoSolution("card 5: the income condition has no root in 0.05..2.5")
    lo, hi = lams[idx[-1]], lams[idx[-1] + 1]
    flo = excess(lo)[0]
    for _ in range(50):
        m = 0.5 * (lo + hi)
        fm = excess(m)[0]
        if fm * flo > 0:
            lo, flo = m, fm
        else:
            hi = m
    return 0.5 * (lo + hi)


def card5(y, tau, h, geom, p, prof=None):
    lam = factor5(stress_of(geom, h, prof), p)
    l = lam * 0.40 * y * -np.expm1(-y / p["A"])
    return split(l * l, tau)


# ---------------------------------------------------------------- card 6
def card6(y, tau, h, geom, p, prof=None):
    hold = p.get("hold", 40.0)
    tf = stress_of(geom, h, prof)
    yo = min(hold, h)
    z = np.linspace(0, yo, 4001)
    big = max(np.max(np.abs(tf(z))), 1e-300)
    if geom == "plate" and big > 1:
        pass      # card: tau measured over the largest stress up to y_o
    t_o = float(tf(yo)) / (big if p.get("over_max", True) else 1.0)
    a = (lambda q: 1 - q / h) if pipe_on(geom, p) else (lambda q: np.ones_like(q))
    g = np.maximum(t_o * a(np.float64(yo)) / a(np.minimum(y, yo)), 0)
    e = np.minimum(np.maximum(y - yo, 0) / h, 1)
    F = (2 - e) * (3 - 4 * e + 2 * e * e) / 6
    D = -np.expm1(-y / 26.0)
    K = 1 + g * (np.sqrt(1 + 4 * (p["kappa"] * y * F * D) ** 2) - 1) / 2
    return tau / K


# ---------------------------------------------------------------- card 7
def card7(y, tau, h, geom, p, prof=None):
    A, T = p["A"], p.get("T", 100.0)
    l = np.minimum(0.40 * y, p.get("cap", 0.14) * h) * -np.expm1(-y / A)
    Sb = split(l * l, tau)
    phi = -np.expm1(-max(wall_slope(geom, h, prof), 0) * T * np.exp(-y / np.sqrt(T)))
    return np.maximum(Sb + phi * (tau - Sb), 0)


# ---------------------------------------------------------------- card 8
def holding(tf, h, R1, geom):
    top = h if geom in ("channel", "pipe") else None
    if geom in ("channel", "pipe"):
        if 2 * h / (3 * np.sqrt(3)) <= R1:
            return 2 * h / 3
        lo, hi = 0.0, 2 * h / 3
        for _ in range(80):
            m = 0.5 * (lo + hi)
            lo, hi = (m, hi) if m * np.sqrt(1 - m / h) < R1 else (lo, m)
        return 0.5 * (lo + hi)
    z = np.linspace(0, 3 * h, 600001)
    q = z * np.sqrt(np.abs(tf(z)))
    if q.max() <= R1:
        return float(z[np.argmax(q)])
    return float(z[np.argmax(q > R1)])


def card8(y, tau, h, geom, p, prof=None):
    R1 = p["R1"]
    tf = stress_of(geom, h, prof)
    zh = holding(tf, h, p.get("k", 1.0) * R1, geom)
    b = np.maximum(y, zh)
    tb = np.abs(tf(b)) if geom not in ("channel", "pipe") else np.abs(1 - b / h)
    a = np.maximum(1 - b / h, 0) if pipe_on(geom, p) else np.ones_like(y)
    l = 0.401 * y * -np.expm1(-y * np.sqrt(tb) / R1) * np.minimum(tb, 1) ** p.get("power", 0.639) * a**0.352
    return split(l * l, tau)


LAWS = {1: card1, 2: card2, 3: card3, 4: card4, 5: card5, 6: card6, 7: card7, 8: card8}
# the constant of each card: name, value handed in, bracket stated on the card (None: none stated)
CONST = {1: ("A", 31.4, (24, 46)), 2: ("A", 26.09, (22, 32)), 3: (None, None, None), 4: ("A", 23.9, (18, 30)),
         5: ("A", 29.106, (27, 31)), 6: ("kappa", 0.4185, (0.39, 0.45)), 7: ("A", 27.82, None), 8: ("R1", 25.067, (24, 27))}
HAS_PIPE_TERM = {1: "spreading area ratio", 2: "area weight of the load", 3: "area ratio", 4: "no mirror source",
                 5: "", 6: "area ratio", 7: "", 8: "area ratio at holding height"}


def params(card, **over):
    name, value, _ = CONST[card]
    p = {} if name is None else {name: value}
    p.update(over)
    return p
