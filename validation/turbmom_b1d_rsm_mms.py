"""Manufactured solutions for src/turbmom/b1d_rsm.py: every term, rotation, curvature, swirl and transpiration.

Run:  python validation/turbmom_b1d_rsm_mms.py
The continuum operator below is written here, component by component (sympy), not imported from the solver. Its value
on the manufactured fields, with the sign changed, is the source the solver adds; the solver's discrete answer must
then approach the fields. Walls carry the model's own conditions (stresses 0, alpha 0, eps = 2 nu lim k/y^2), so the
wall treatment is tested too.

Branches of T and L: "outer" switches the Kolmogorov branches off (CT = Ceta = 0), "viscous" makes them act
everywhere (CT, Ceta large), "published" keeps the model's constants (the switch is a kink inside the domain).
In "outer" the normal stresses are raised by 0.2 and the exact values are imposed on the walls: without the
Kolmogorov bound T vanishes with k, and the eps equation then has a 1/d^2 term the model never has (with stresses
zero on the wall the eps error falls only at first order, for that reason). The wall conditions are tested by the other
two branches.
Numbers: largest error of each group of unknowns over the largest exact value, and the order between grids.
"""
import os
import sys

import numpy as np
import sympy as sp

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm as m  # noqa: E402

y = sp.symbols("y", positive=True)
PAIRS = m.PAIRS
GROUPS = [("U", [0, 1]), ("R", [2, 3, 4, 5, 6, 7]), ("eps", [8]), ("alpha", [9])]


def d(e):
    return sp.diff(e, y)


def operator(F, p, K_c):
    """The continuum right-hand sides for the fields F = [U1, U2, R11, R22, R33, R12, R13, R23, eps, alpha]."""
    U1, U2, r11, r22, r33, r12, r13, r23, eps, al = F
    R = [[r11, r12, r13], [r12, r22, r23], [r13, r23, r33]]
    cyl, nu, Om, V = p["cyl"], p["nu"], p["omega"], p["V"]
    k = (r11 + r22 + r33) / 2
    if p["branch"] == "viscous":
        T = K_c["ct"] * sp.sqrt(nu / eps)
        L = K_c["cl"] * K_c["ceta"] * nu**sp.Rational(3, 4) / eps**sp.Rational(1, 4)
    elif p["branch"] == "outer":
        T = k / eps
        L = K_c["cl"] * k**sp.Rational(3, 2) / eps
    else:
        a, b = k / eps, K_c["ct"] * sp.sqrt(nu / eps)
        T = sp.Piecewise((a, a > b), (b, True))
        a2, b2 = k**sp.Rational(3, 2) / eps, K_c["ceta"] * nu**sp.Rational(3, 4) / eps**sp.Rational(1, 4)
        L = K_c["cl"] * sp.Piecewise((a2, a2 > b2), (b2, True))
    n_i = 0 if cyl else 1
    G = [[0] * 3 for _ in range(3)]
    if cyl:                                   # (r, theta, z); U1 = U_theta, U2 = U_z
        G[1][0], G[0][1], G[2][0] = d(U1), -U1 / y, d(U2)
    else:                                     # (x, y, z); U1 = U_x, U2 = U_z
        G[0][1], G[2][1] = d(U1), d(U2)
    Ot = [[0] * 3 for _ in range(3)]          # e_ikj Omega_k with Omega along the third axis
    Ot[0][1], Ot[1][0] = -Om, Om
    rng = range(3)
    P_t = [[-sum(R[i][q] * G[j][q] + R[j][q] * G[i][q] for q in rng) for j in rng] for i in rng]
    P = (P_t[0][0] + P_t[1][1] + P_t[2][2]) / 2
    Fc = [[-2 * sum(Ot[i][q] * R[q][j] + Ot[j][q] * R[q][i] for q in rng) for j in rng] for i in rng]
    S = [[(G[i][j] + G[j][i]) / 2 for j in rng] for i in rng]
    W = [[(G[i][j] - G[j][i]) / 2 + Ot[i][j] for j in rng] for i in rng]
    b = [[R[i][j] / (2 * k) - sp.Rational(int(i == j), 3) for j in rng] for i in rng]
    nb = sp.sqrt(sum(b[i][j]**2 for i in rng for j in rng))
    bS = sum(b[i][j] * S[i][j] for i in rng for j in rng)
    nv = [int(i == n_i) for i in rng]
    Rnn = R[n_i][n_i]
    Rn = [R[i][n_i] for i in rng]
    a3 = al**3

    def stress_source(i, j):
        dij = int(i == j)
        ph = (-(K_c["g1"] * eps + K_c["g1s"] * P) * b[i][j]
              + (K_c["g3"] - K_c["g3s"] * nb) * k * S[i][j]
              + K_c["g4"] * k * (sum(b[i][q] * S[j][q] + b[j][q] * S[i][q] for q in rng) - sp.Rational(2, 3) * bS * dij)
              + K_c["g5"] * k * sum(b[i][q] * W[j][q] + b[j][q] * W[i][q] for q in rng))
        pw = -5 * eps / k * (Rn[i] * nv[j] + Rn[j] * nv[i] - sp.Rational(1, 2) * Rnn * (nv[i] * nv[j] + dij))
        ep = (1 - a3) * R[i][j] / k * eps + a3 * sp.Rational(2, 3) * eps * dij
        return P_t[i][j] + Fc[i][j] + (1 - a3) * pw + a3 * ph - ep

    cs, ce = K_c["cmu"] / K_c["sk"] * T, K_c["cmu"] / K_c["se"] * T
    out = [None] * 10
    if cyl:
        rt = nu * (d(U1) - U1 / y) - r12
        rz = nu * d(U2) - r13
        out[0] = d(y**2 * rt) / y**2 + p["K"] / y
        out[1] = d(y * rz) / y + p["f"]
        Drr, Drt, Dtt = nu + cs * r11, cs * r12, nu + cs * r22

        def Lm(X):                             # turning of the base vectors
            rr_, tt_, zz_, rt_, rz_, tz_ = X
            return [-2 * rt_, 2 * rt_, 0, rr_ - tt_, -tz_, rz_]

        X = [r11, r22, r33, r12, r13, r23]
        LX = Lm(X)
        Qr = [Drr * d(X[q]) + Drt * LX[q] / y for q in range(6)]
        Qt = [Drt * d(X[q]) + Dtt * LX[q] / y for q in range(6)]
        LQ = Lm(Qt)
        for q, (i, j) in enumerate(PAIRS):
            diff = d(y * Qr[q]) / y + LQ[q] / y
            conv = U1 / y * LX[q]
            out[2 + q] = diff + stress_source(i, j) - conv
        out[8] = d(y * (nu + ce * r11) * d(eps)) / y
        lap_a = d(y * d(al)) / y
        conv_e = 0
    else:
        out[0] = d(nu * d(U1) - r12) + p["f"] + 2 * Om * V - V * d(U1)
        out[1] = d(nu * d(U2) - r23) - V * d(U2)
        Dyy = nu + cs * r22
        for q, (i, j) in enumerate(PAIRS):
            X = R[i][j]
            out[2 + q] = d(Dyy * d(X)) + stress_source(i, j) - V * d(X)
        out[8] = d((nu + ce * r22) * d(eps))
        lap_a = d(d(al))
        conv_e = V * d(eps)
    ce1 = K_c["ce1"] * (1 + K_c["a1"] * (1 - a3) * P / eps)
    out[8] = out[8] + (ce1 * P - K_c["ce2"] * eps) / T - conv_e
    out[9] = L**2 * lap_a + 1 - al
    return out


def fields(kind, nu):
    """Manufactured fields and the matching Case arguments."""
    pi = sp.pi
    if kind == "plane, two walls, transpiration + rotation":
        s = y
        w = s * (1 - s)
        K = 1 + 0.3 * sp.sin(pi * s)
        g = [0.8, 0.45, 0.75]
        R = [g[0] * K, g[1] * K * (1 + 0.2 * s), g[2] * K, -0.25 * K * (1 - 2 * s), 0.1 * K * s, 0.08 * K * (1 - s)]
        R = [16 * w**2 * v for v in R]
        k_over_d2 = 16 * K * (g[0] + g[1] * (1 + 0.2 * s) + g[2]) / 2
        eps = 2 * nu * k_over_d2 + 3 * w
        U = [w * (3 + s) + 0.5 * s, w * (1 - s)]
        al = sp.sin(pi * s) * (0.8 + 0.1 * s)
        args = dict(geom="plane", a=0.0, b=1.0, lo="wall", hi="wall", f=1.0, V=0.3, omega=0.7,
                    Ulo=(0.0, 0.0), Uhi=(0.5, 0.0))
    elif kind == "plane, half channel with symmetry, rotation":
        w = y * (2 - y)
        K = 1 + 0.3 * sp.cos(pi * y)
        R = [0.8 * K * w**2, 0.45 * K * w**2, 0.75 * K * w**2, -0.25 * K * w**2 * sp.cos(pi * y / 2),
             0.1 * K * w**2, 0.08 * K * w**2 * sp.cos(pi * y / 2)]
        eps = 2 * nu * 4 * K * 1.0 + 3 * w
        U = [3 * w + w**2, w]
        al = sp.sin(pi * y / 2) * 0.9
        args = dict(geom="plane", a=0.0, b=1.0, lo="wall", hi="sym", f=1.0, omega=0.0)
    elif kind == "cylindrical, two walls (curved channel)":
        s = y - 1
        w = s * (1 - s)
        K = 1 + 0.3 * sp.sin(pi * s)
        g = [0.8, 0.45, 0.75]
        R = [g[0] * K, g[1] * K * (1 + 0.2 * s), g[2] * K, -0.25 * K * (1 - 2 * s), 0.1 * K * s, 0.08 * K * (1 - s)]
        R = [16 * w**2 * v for v in R]
        eps = 2 * nu * 16 * K * (g[0] + g[1] * (1 + 0.2 * s) + g[2]) / 2 + 3 * w
        U = [w * (3 + s) + 0.4 * s + 0.2 * (1 - s), w * (1 + s)]
        al = sp.sin(pi * s) * (0.8 + 0.1 * s)
        args = dict(geom="cyl", a=1.0, b=2.0, lo="wall", hi="wall", f=1.0, K=2.0, omega=0.6,
                    Ulo=(0.2, 0.0), Uhi=(0.4, 0.0))
    else:                                       # rotating pipe: axis to wall, swirl, rotating frame
        r = y
        w = 1 - r**2
        K = 1 + 0.3 * r**2
        R = [0.8 * K, 0.8 * K * (1 + 0.6 * r**2), 0.75 * K * (1.4 - 0.2 * r**2), 0.15 * K * r**2, -0.25 * K * r,
             0.1 * K * r]
        R = [w**2 * v for v in R]
        k_over = (0.8 * K + 0.8 * K * (1 + 0.6 * r**2) + 0.75 * K * (1.4 - 0.2 * r**2)) / 2 * (1 + r)**2
        eps = 2 * nu * k_over + 3 * w
        U = [r * w * 2 + 0.7 * r, w * (3 + r**2)]
        al = w * (0.8 + 0.2 * r**2)
        args = dict(geom="cyl", a=0.0, b=1.0, lo="axis", hi="wall", f=1.0, omega=0.6, Uhi=(0.7, 0.0))
    return U + R + [eps, al], args


def run(kind, branch, grids, constants, nu=0.05, constraint=None, drive="f"):
    K_c = dict(m.C)
    K_c.update(constants)
    F, args = fields(kind, nu)
    if branch == "outer":
        F = F[:2] + [F[2] + 0.2, F[3] + 0.2, F[4] + 0.2] + F[5:]
    case = m.Case(nu=nu, stretch=1.2, constants=K_c, **args)
    p = dict(cyl=case.geom == "cyl", nu=nu, omega=case.omega, V=case.V, f=case.f, K=case.K, branch=branch)
    ops = operator(F, p, K_c)
    f_op = sp.lambdify(y, ops, "numpy", cse=True)
    f_ex = sp.lambdify(y, F, "numpy", cse=True)

    def ev(fun, yy):
        return np.stack([np.broadcast_to(np.asarray(v, float), yy.shape) for v in fun(yy)], axis=1)

    case.source = lambda yy: -ev(f_op, yy)
    if branch == "outer":
        for end, kind_, yw in (("lo", case.lo, case.a), ("hi", case.hi, case.b)):
            if kind_ == "wall":
                case.wall_values[end] = ev(f_ex, np.array([yw]))[0]
    if constraint is not None:
        ckind, comp = constraint
        case.drive = drive
        exact_drive = float(case.Uhi[0] if drive == "Uhi" else getattr(case, drive))
        u = sp.lambdify(y, F[comp], "numpy")
        if ckind.startswith("wall"):
            yw = case.a if ckind == "wall_lo" else case.b
            target = nu * float(sp.diff(F[comp], y).subs(y, yw).evalf())
        else:
            x, w = np.polynomial.legendre.leggauss(60)
            yy = case.a + (case.b - case.a) * (x + 1) / 2
            wt = w * (yy if ckind == "area" and case.geom == "cyl" else 1.0)
            target = float(np.sum(wt * u(yy)) / np.sum(wt))
        case.constraint = (ckind, comp, target)
    errs, drives = [], []
    for n in grids:
        if constraint is not None:                    # start the driving value 30% off
            if drive == "Uhi":
                case.Uhi = (1.3 * exact_drive, case.Uhi[1])
            else:
                setattr(case, drive, 1.3 * exact_drive)
        s = m.Solver(case, n)
        ex = ev(f_ex, s.yc)
        q, info = s.solve(ex.copy(), dt0=1.0, tol=1e-9, max_iter=60)
        scale = np.array([max(np.abs(ex[:, g]).max(), 1e-12) for _, g in GROUPS])
        e = [np.abs(q[:, g] - ex[:, g]).max() / sc for (_, g), sc in zip(GROUPS, scale)]
        errs.append((n, e, info["converged"]))
        if constraint is not None:
            drives.append(abs(s.get_drive() / exact_drive - 1))
    print("\n%s | branch %s" % (kind, branch))
    print("   n  " + "".join("%12s order" % g for g, _ in GROUPS))
    prev = None
    worst = []
    for n, e, conv in errs:
        line = "%5d " % n
        for j, v in enumerate(e):
            order = "" if prev is None else "%5.2f" % np.log2(prev[j] / max(v, 1e-30))
            line += " %11.3e %5s" % (v, order)
        print(line + ("" if conv else "  NOT CONVERGED"))
        if prev is not None:
            worst = [np.log2(prev[j] / max(e[j], 1e-30)) for j in range(len(e))]
        prev = e
    if constraint is not None:
        o = np.log2(drives[-2] / drives[-1])
        print("   driving value %s solved for: relative error on the grids %s, order %.2f"
              % (drive, " ".join("%.3e" % v for v in drives), o))
        worst = list(worst) + [o]
    return worst


KINDS = ["plane, two walls, transpiration + rotation", "plane, half channel with symmetry, rotation",
         "cylindrical, two walls (curved channel)", "cylindrical, axis to wall (rotating pipe)"]
BRANCHES = {"outer": dict(ct=0.0, ceta=0.0), "viscous": dict(ct=200.0, ceta=4000.0), "published": {}}

if __name__ == "__main__":
    grids = [40, 80, 160, 320]
    low = []
    for kind in KINDS:
        for branch, const in BRANCHES.items():
            low.append((min(run(kind, branch, grids, const)), kind, branch))
    print("\nflow-rate driving and wall-stress driving (the driving value is an unknown):")
    for kind, con, drive in ((KINDS[0], ("area", 0), "f"), (KINDS[2], ("gap", 0), "K"), (KINDS[3], ("area", 1), "f"),
                             (KINDS[0], ("wall_lo", 0), "Uhi"), (KINDS[0], ("wall_hi", 0), "Uhi"),
                             (KINDS[2], ("area", 0), "K")):
        low.append((min(run(kind, "published", grids, {}, constraint=con, drive=drive)), kind,
                    "drive %s by %s" % (drive, con[0])))
    print("\nlowest observed order on the finest pair, per case:")
    for o, kind, branch in low:
        print("  %5.2f  %s | %s" % (o, kind, branch))
