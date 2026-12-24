"""Manufactured solutions for src/turbmom/b1d_ssglrr.py: every term, rotation, curvature, swirl, transpiration, F1.

Run:  python validation/turbmom_b1d_ssglrr_mms.py
The continuum operator below is written here, component by component (sympy), from baseline_rsm.md; it is not the
solver's. Its value on the manufactured fields, with the sign changed, is the source the solver adds; the solver's
discrete answer must then approach the fields. Walls carry the model's own conditions (stresses 0, s = 0 with slope
sqrt(beta_inner / 6 nu)). "F1" frozen at 0, 1 and 0.5 exercises the two constant sets and the blend; "published" uses
the model's F1 (its kinks included). Pass line (section 8 of the page): finest-pair order >= 1.8, error < 1e-3.
Numbers: largest error of each group of unknowns over the largest exact value, and the order between grids.
"""
import os
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402

y = sp.symbols("y", positive=True)
CMU = sp.Rational(9, 100)
BE_IN = 0.075
PAIRS = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
NAMES = ["U", "R", "s"]
GROUPS = [[0, 1], [2, 3, 4, 5, 6, 7], [8]]
Lam = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])


def d(e):
    return sp.diff(e, y)


F1f = sp.Function("F1")(y)
F1v, F1d = sp.symbols("F1v F1d")


def operator(F, p):
    """Right-hand sides of the nine equations for the fields F = [U1, U2, R11, R22, R33, R12, R13, R23, s]."""
    U1, U2, *r6, s = F
    R = sp.zeros(3, 3)
    for v, (i, j) in zip(r6, PAIRS):
        R[i, j] = R[j, i] = v
    cyl, nu, Om, V = p["cyl"], p["nu"], p["omega"], p["V"]
    k = (R[0, 0] + R[1, 1] + R[2, 2]) / 2
    w = 1 / s**2
    n = 0 if cyl else 1
    dk, dw = d(k), d(w)
    F1 = F1f                                     # value and slope are put in numerically (evaluate_operator)
    def bl(inner, outer):
        return F1 * inner + (1 - F1) * outer

    al, be = bl(0.5556, 0.44), bl(0.075, 0.0828)
    sig, sd = bl(0.5, 0.856), bl(0, 1.712)
    c1, c1s, c2 = bl(1.8, 1.7), bl(0, 0.9), bl(0, 1.05)
    c3, c3s = 0.8, bl(0, 0.65)
    c4 = bl(0.5 * (18 * 0.52 + 12) / 11, 0.625)
    c5 = bl(0.5 * (-14 * 0.52 + 20) / 11, 0.2)
    Dc = bl(0.75 * 0.09, 0.22) / CMU
    G = sp.zeros(3, 3)
    if cyl:
        G[1, 0], G[0, 1], G[2, 0] = d(U1), -U1 / y, d(U2)
    else:
        G[0, 1], G[2, 1] = d(U1), d(U2)
    Ot = sp.Matrix([[0, -Om, 0], [Om, 0, 0], [0, 0, 0]])
    Pij = -(R * G.T + G * R.T)
    P = (Pij[0, 0] + Pij[1, 1] + Pij[2, 2]) / 2
    Fij = -2 * (Ot * R + R * Ot.T)
    S = (G + G.T) / 2
    W = (G - G.T) / 2 + Ot
    eye = sp.eye(3)
    a = R / k - sp.Rational(2, 3) * eye
    eps = CMU * k * w
    aa = a * a
    II = aa.trace()
    aS = a * S
    aW = a * W.T
    Pi = (-(c1 * eps + c1s * P) * a + c2 * eps * (aa - II / 3 * eye) + (c3 - c3s * sp.sqrt(II)) * k * S
          + c4 * k * (aS + aS.T - sp.Rational(2, 3) * aS.trace() * eye) + c5 * k * (aW + aW.T))
    src = Pij + Fij + Pi - sp.Rational(2, 3) * eps * eye
    D = nu * eye + Dc / w * R
    dR = R.diff(y)
    if cyl:
        L = lambda X: Lam * X + X * Lam.T  # noqa: E731
        fr = D[0, 0] * dR + D[0, 1] * L(R) / y
        ft = D[1, 0] * dR + D[1, 1] * L(R) / y
        diff = (y * fr).diff(y) / y + L(ft) / y
        conv = U1 / y * L(R)
    else:
        diff = (D[1, 1] * dR).diff(y)
        conv = V * dR
    stress = src + diff - conv
    Gam = nu + sig * k * s**2
    if cyl:
        mom1 = (y**2 * (nu * (d(U1) - U1 / y) - R[0, 1])).diff(y) / y**2 + p["K"] / y
        mom2 = (y * (nu * d(U2) - R[0, 2])).diff(y) / y + p["f"]
        dif_s = (y * Gam * d(s)).diff(y) / y
    else:
        mom1 = d(nu * d(U1) - R[0, 1]) + p["f"] + 2 * Om * V - V * d(U1)
        mom2 = d(nu * d(U2) - R[1, 2]) - V * d(U2)
        dif_s = d(Gam * d(s))
    # s equation, written from the omega equation: -(s^3/2) x (production - destruction + diffusion + cross)
    eq_w_nodiff = al * w * P / k - be * w**2 + sd * sp.Max(dk * dw, 0) / w
    if cyl:
        Gw = (y * Gam * dw).diff(y) / y
    else:
        Gw = d(Gam * dw)
    ssrc = -s**3 / 2 * (eq_w_nodiff + Gw) - (0 if cyl else V * d(s))
    del dif_s
    return [mom1, mom2] + [stress[i, j] for i, j in PAIRS] + [ssrc]


def manufactured(kind, nu):
    """(fields, case keywords, distance to the nearest wall)."""
    slope = sp.sqrt(BE_IN / (6 * sp.Float(nu)))
    zero = sp.Integer(0)
    if kind == "plane2":                                    # two walls, rotation
        g = y * (2 - y)
        s = slope * g / 2 * (1 + 0.1 * g)
        k = g**2 * (1.2 + 0.3 * y)
        R11, R22, R33 = 0.9 * k, 0.45 * k, 0.65 * k
        F = [g * (1 + 0.3 * y) / 2, zero, R11, R22, R33, -0.25 * k * (1 - y), zero, zero, s]
        kw = dict(a=0.0, b=2.0, lo="wall", hi="wall", omega=0.3)
        dist = sp.Piecewise((y, y < 1), (2 - y, True))
    elif kind == "sym":                                     # wall and symmetry plane, transpiration
        t = y * (2 - y)
        s = slope * t / 2 * (1 + 0.1 * t)
        k = t**2 * (1.0 + 0.2 * t)
        F = [t * (1 + 0.2 * t), zero, 0.9 * k, 0.45 * k, 0.65 * k, -0.25 * k * (1 - y), zero, zero, s]
        kw = dict(a=0.0, b=1.0, lo="wall", hi="sym", V=0.05)
        dist = y
    elif kind == "point":                                   # Couette centre
        s = slope * (y - y**2 / 2) * (1 + 0.1 * y * (2 - y))
        k = (y * (2 - y))**2
        U = y * (1.5 - 0.5 * y)
        F = [U, zero, 0.9 * k, 0.45 * k, 0.65 * k, -0.2 * k * (1 + 0.3 * (1 - y)**2), zero, zero, s]
        kw = dict(a=0.0, b=1.0, lo="wall", hi="point", Uhi=(1.0, 0.0))
        dist = y
    elif kind == "annulus":                                 # curvature, swirl, rotation, all six stresses
        g = (y - 0.5) * (1.5 - y)
        s = slope * g * (1 + 0.2 * (y - 1))
        k = g**2 * (10 + 2 * y)
        F = [g * (1.2 + 0.4 * y), g * (2 - 0.5 * y), 0.45 * k, 0.9 * k, 0.65 * k, 0.15 * k, -0.2 * k * (y - 1),
             0.1 * k, s]
        kw = dict(a=0.5, b=1.5, lo="wall", hi="wall", omega=0.3, K=0.4)
        dist = sp.Piecewise((y - 0.5, y < 1), (1.5 - y, True))
    else:                                                   # axis to wall, rotating pipe
        g = 1 - y**2
        s = slope * g / 2 * (1 + 0.1 * g)
        k = g**2 * (1.2 + 0.3 * y**2)
        rr = 0.6 * k
        F = [0.3 * y * g, g * (1 + 0.2 * y**2), rr, rr + 0.2 * k * y**2, 0.8 * k - 0.1 * k * y**2, 0.1 * k * y**2,
             -0.25 * k * y, 0.08 * k * y, s]
        kw = dict(a=0.0, b=1.0, lo="axis", hi="wall", omega=0.4)
        dist = 1 - y
    return F, kw, dist


def switching(kind, F, dist):
    """The same fields with s lowered away from the walls (wall slope unchanged), so that F1 runs from 1 to near 0."""
    half = {"plane2": 1.0, "annulus": 0.5, "sym": 1.0, "axis": 1.0}[kind]
    F = list(F)
    F[8] = F[8] * (1 - 0.65 * (dist / half)**2) if kind != "plane2" else F[8] * (1 - 0.65 * (y * (2 - y))**2)
    if kind == "annulus":
        g = (y - 0.5) * (1.5 - y) / 0.25
        F[8] = manufactured(kind, 0.02)[0][8] * (1 - 0.65 * g**2)
    return F


def blending(kind, nu, F, dist):
    """F1 of the manufactured fields, numerically (baseline_rsm.md section 3)."""
    *_, r11, r22, r33, _, _, _, s = F
    k = (r11 + r22 + r33) / 2
    w = 1 / s**2
    parts = [sp.lambdify(y, e, "numpy") for e in (k, w, sp.diff(k, y) * sp.diff(w, y), dist)]

    def F1(yc):
        kv, wv, prod, dv = [np.broadcast_to(np.asarray(f(yc), float), yc.shape) for f in parts]
        arg = np.maximum(np.sqrt(kv) / (0.09 * wv * dv), 500 * nu / (wv * dv**2))
        cd = 1.712 * np.maximum(prod, 0.0) / wv
        third = np.where(cd > 0, 4 * 0.856 * kv / (np.maximum(cd, 1e-300) * dv**2), np.inf)
        return np.tanh(np.minimum(np.minimum(arg, third), 10.0)**4)

    return F1


def build(kind, nu, switch=False):
    F, kw, dist = manufactured(kind, nu)
    if switch:
        F = switching(kind, F, dist)
    cyl = kind in ("annulus", "axis")
    p = dict(cyl=cyl, nu=sp.Float(nu), omega=sp.Float(kw.get("omega", 0.0)), V=sp.Float(kw.get("V", 0.0)),
             K=sp.Float(kw.get("K", 0.0)), f=sp.Float(1.0))
    ops = [e.subs(sp.diff(F1f, y), F1d).subs(F1f, F1v) for e in operator(F, p)]
    fun = [sp.lambdify((y, F1v, F1d), e, "numpy", cse=True) for e in ops]
    exact = [sp.lambdify(y, e, "numpy") for e in F]
    return dict(kw=kw, cyl=cyl, fun=fun, exact=exact, F1=blending(kind, nu, F, dist))


def run(kind, F1, built):
    nu = 0.02
    kw, cyl, fun, exact = built["kw"], built["cyl"], built["fun"], built["exact"]

    def evaluate(funs, yc, *extra):
        return np.stack([np.broadcast_to(np.asarray(f(yc, *extra), float), yc.shape) for f in funs], axis=1)

    def source(yc):
        if F1 is None:
            h = 1e-6
            v, dv = built["F1"](yc), (built["F1"](yc + h) - built["F1"](yc - h)) / (2 * h)
        else:
            v, dv = np.full(yc.shape, F1), np.zeros(yc.shape)
        return -evaluate(fun, yc, v, dv)

    errs = []
    for n in (50, 100, 200, 400):
        case = m.Case("cyl" if cyl else "plane", nu=nu, f=1.0, stretch=1.5, f1_fixed=F1,
                      source=source, **kw)
        sol = m.Solver(case, n)
        q_ex = evaluate(exact, sol.yc)
        q, info = sol.solve(q_ex, tol=1e-10, max_iter=100)
        if not info["converged"]:
            print("   n=%d did not converge" % n)
        e = []
        for g in GROUPS:
            top = max(np.abs(q_ex[:, g]).max(), 1e-30)
            e.append(np.abs(q[:, g] - q_ex[:, g]).max() / top)
        errs.append(e)
    errs = np.array(errs)
    order = np.log2(errs[-2] / errs[-1])
    label = "published" if F1 is None else F1
    if built.get("switch"):
        f1 = built["F1"](np.linspace(built["kw"]["a"], built["kw"]["b"], 401)[1:-1])
        label = "switching"
        print("   F1 from %.3f to %.3f" % (f1.min(), f1.max()))
    print("%-8s F1 %-9s" % (kind, label), end="")
    for name, e, o in zip(NAMES, errs[-1], order):
        print("  %s err %.2e order %.2f" % (name, e, o), end="")
    print(flush=True)
    return errs[-1].max() < 1e-3 and order.min() >= 1.8


if __name__ == "__main__":
    ok = []
    for kind in ("plane2", "sym", "point", "annulus", "axis"):
        built = build(kind, 0.02)
        ok += [run(kind, F1, built) for F1 in (0.0, 1.0, 0.5, None)]
    for kind in ("plane2", "annulus"):
        built = build(kind, 0.02, switch=True)
        built["switch"] = True
        ok.append(run(kind, None, built))
    print("passed %d of %d" % (sum(ok), len(ok)))
