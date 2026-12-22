"""Screen S-RSM: budgets of the screen's own solves at points outside 5%, and the simulation stress profiles where the
committed data have them. Screen-grade. Run:  python validation/turbmom_b1d_rsm_screen_budgets.py

Each solve repeats the screen's (first start, n = 400); no other point is solved. Unconverged points are left out.
Stations are distances from a wall over the half width H (half gap, pipe radius). Stresses are in u_tau^2 and budget
terms in u_tau^4/nu, both with the SIMULATION's u_tau of that wall, so model and simulation share one scale.
Budget columns: P production by mean strain, F Coriolis, C convection by the mean flow (with its sign as it enters the
balance), Dt turbulent and Dv viscous diffusion, Ps and Pr the slow (g1, g1s) and rapid (g3-g5) parts of alpha^3 phi_h,
Pw (1 - alpha^3) phi_w, E minus the dissipation. P + F + C + Dt + Dv + Ps + Pr + Pw + E = 0.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm as m  # noqa: E402
from turbmom import b1d_rsm_screen as S  # noqa: E402

TERMS = ["P", "F", "C", "Dt", "Dv", "Ps", "Pr", "Pw", "E"]


def budgets(s, q):
    """(terms, n, 3, 3) of the discrete stress equations, and their sum's difference from the solver's residual."""
    c, K = s.case, s.case.constants
    x, gf, walls = s.extended(q)
    gc = s.cell_grad(x)
    f = s.fields(q, gc)
    n, R, eps, al, k, P = s.n, f["R"], f["eps"], f["al"], f["k"], f["P"]
    G = np.zeros((n, 3, 3))
    if s.cyl:
        G[:, 1, 0], G[:, 0, 1], G[:, 2, 0] = gc[:, 0], -q[:, 0] / s.yc, gc[:, 1]
    else:
        G[:, 0, 1], G[:, 2, 1] = gc[:, 0], gc[:, 1]
    Om = c.omega * m.LAM
    Pij = -(R @ np.swapaxes(G, 1, 2) + G @ np.swapaxes(R, 1, 2))
    Fij = -2 * (Om @ R + R @ Om.T)
    Sij = 0.5 * (G + np.swapaxes(G, 1, 2))
    W = 0.5 * (G - np.swapaxes(G, 1, 2)) + Om
    eye = np.eye(3)
    b = R / (2 * k)[:, None, None] - eye / 3
    a3 = (al**3)[:, None, None]
    Ps = a3 * (-(K["g1"] * eps + K["g1s"] * P)[:, None, None] * b)
    bS, bW = b @ Sij, b @ np.swapaxes(W, 1, 2)
    nb = np.sqrt(np.sum(b * b, axis=(1, 2)) + m.TINY)
    Pr = a3 * (((K["g3"] - K["g3s"] * nb) * k)[:, None, None] * Sij
               + (K["g4"] * k)[:, None, None] * (bS + np.swapaxes(bS, 1, 2)
                                                 - (2 / 3) * np.trace(bS, axis1=1, axis2=2)[:, None, None] * eye)
               + (K["g5"] * k)[:, None, None] * (bW + np.swapaxes(bW, 1, 2)))
    E = -((1 - a3) * R * (eps / k)[:, None, None] + a3 * ((2 / 3) * eps)[:, None, None] * eye)
    Pw = f["src"] - Pij - Fij - Ps - Pr - E
    # convection and diffusion: split the residual's transport by switching the turbulent diffusivity off
    total = m.sym_tensor(s.residual(q)[:, 2:8]) - f["src"]
    if s.cyl:
        LR = m.LAM @ R + R @ m.LAM.T
        C = -(q[:, 0] / s.yc)[:, None, None] * LR
    else:
        C = -c.V * m.sym_tensor(gc[:, 2:8])
    cmu = K["cmu"]
    K["cmu"] = 0.0
    Dv = m.sym_tensor(s.residual(q)[:, 2:8]) - s.fields(q, gc)["src"] - C
    K["cmu"] = cmu
    Dt = total - C - Dv
    return dict(zip(TERMS, [Pij, Fij, C, Dt, Dv, Ps, Pr, Pw, E]))


def at(s, v, y_wall, side):
    """Value at a distance y_wall from the lower (side 'lo') or upper wall."""
    d = s.yc - s.yf[0] if side == "lo" else s.yf[-1] - s.yc
    order = np.argsort(d)
    return float(np.interp(y_wall, d[order], v[order]))


def stresses(s, q, side, stations, ut, half, comps, dns=None):
    """Model (and simulation) stresses at the stations; comps: list of (name, column of q, sign, dns function)."""
    print("    %-7s %8s" % ("y/H", "y+") + "".join("  %6s model   sim" % n for n, _, _ in comps))
    for y in stations:
        line = "    %-7.3f %8.1f" % (y, y * half * ut / s.case.nu)
        for name, col, sign in comps:
            v = sign * at(s, q[:, col], y * half, side) / ut**2
            d = None if dns is None else dns(name, y)
            line += "  %12.3f %5s" % (v, "-" if d is None else "%.3f" % (d / ut**2))
        print(line)


def table(s, q, B, side, stations, ut, half, comp, label):
    i, j = comp
    unit = ut**4 / s.case.nu
    print("    budget of %s (u_tau^4/nu)" % label)
    print("    %-7s" % "y/H" + "".join("%9s" % t for t in TERMS))
    for y in stations:
        print("    %-7.3f" % y + "".join("%9.4f" % (at(s, B[t][:, i, j], y * half, side) / unit) for t in TERMS))


def ktable(s, q, B, side, stations, ut, half):
    unit = ut**4 / s.case.nu
    print("    budget of k (u_tau^4/nu)")
    print("    %-7s%9s%9s%9s%9s%9s" % ("y/H", "P", "C", "Dt", "Dv", "E"))
    for y in stations:
        v = [0.5 * sum(at(s, B[t][:, i, i], y * half, side) for i in range(3)) / unit for t in ("P", "C", "Dt", "Dv", "E")]
        print("    %-7.3f" % y + "".join("%9.4f" % x for x in v))


def solve(kind, case_of, p, weight=None):
    r = S.one_solve(kind, case_of, p, 400, 1.0, 1e-9, weight)
    assert r["ok"], (kind, p["name"])
    s, q = r["s"], r["q"]
    B = budgets(s, q)
    res = m.sym_tensor(s.residual(q)[:, 2:8])
    total = sum(B.values())
    print("    budget closure: largest |sum of terms - residual| %.1e, largest residual %.1e"
          % (np.abs(total - res).max(), np.abs(res).max()))
    return s, q, B


ST = [0.03, 0.1, 0.3, 0.7]

if __name__ == "__main__":
    print("== curved channel, Re_b 40000 (area-mean bulk velocity); H = half gap")
    for p in S.curved_points():
        a = p["file"]
        y = a[:, 1] / 0.5
        cols = dict(uu=a[:, 5]**2, vv=a[:, 6]**2, ww=a[:, 7]**2, uv=a[:, 8])
        for wall, side in (("convex", "lo"), ("concave", "hi")):
            if p["rc"] == 3.0:
                continue                          # area-mean second start unconverged: status of the point
        if p["rc"] == 3.0:
            print("\n-- %s: unconverged, no budget" % p["name"])
            continue
        print("\n-- %s" % p["name"], flush=True)
        s, q, B = solve("curved", S.curved_case, p, "area")
        err = {w: s.wall_stress(q)[i][0] for i, w in enumerate(("convex", "concave"))}
        for wall, side in (("convex", "lo"), ("concave", "hi")):
            e = 2 * abs(err[wall]) / p["dns"][wall] - 1
            if abs(e) <= 0.05:
                continue
            ut = np.sqrt(p["dns"][wall] / 2)
            sg = 1 if side == "lo" else -1

            def dns(name, st, side=side, sg=sg):
                yy = st * 0.5 if side == "lo" else 1 - st * 0.5
                return sg * np.interp(yy, a[:, 1], cols[name]) if name == "uv" else np.interp(yy, a[:, 1], cols[name])

            print("  %s wall, C_f error %+.1f%%" % (wall, 100 * e))
            # component order in q: theta theta (streamwise) = column 3, rr = 2, zz = 4, r theta = 5
            stresses(s, q, side, ST, ut, 0.5, [("uu", 3, 1), ("vv", 2, 1), ("ww", 4, 1), ("uv", 5, -sg)], dns)
            table(s, q, B, side, ST, ut, 0.5, (0, 1), "<u_r u_theta>")
            table(s, q, B, side, ST, ut, 0.5, (0, 0), "<u_r u_r>")
            ktable(s, q, B, side, ST, ut, 0.5)
        U = q[:, 0]
        print("  velocity peak: model %.3f at y/(2H) %.3f, simulation %.3f at %.3f"
              % (U.max(), s.yc[U.argmax()] - (p["rc"] - 0.5), a[:, 2].max(), a[a[:, 2].argmax(), 1]))

    print("\n== rotating channel, Re_b 20000 (no simulation profiles in the committed data); H = half gap")
    for p in S.rotating_channel_points():
        if p["Ro"] == 0.9:
            print("\n-- %s: unconverged, no budget" % p["name"])
            continue
        print("\n-- %s" % p["name"], flush=True)
        s, q, B = solve("rotch", S.rotating_channel_case, p)
        for wall, side, i in (("unstable", "lo", 0), ("stable", "hi", 1)):
            v = abs(s.wall_stress(q)[i][0])
            e = v / p["dns"][wall] - 1
            ut = np.sqrt(p["dns"][wall])
            sg = 1 if side == "lo" else -1
            print("  %s wall, friction error %+.1f%%" % (wall, 100 * e))
            stresses(s, q, side, ST, ut, 1.0, [("uu", 2, 1), ("vv", 3, 1), ("ww", 4, 1), ("uv", 5, -sg)])
            table(s, q, B, side, ST, ut, 1.0, (0, 1), "<uv>")
            ktable(s, q, B, side, ST, ut, 1.0)

    print("\n== rotating pipe, N = 1 (N = 2 and 4 unconverged; 0.25 and 0.5 inside 5%); H = R")
    p = [x for x in S.rotating_pipe_points() if x["N"] == 1.0][0]
    base = [x for x in S.rotating_pipe_points() if x["N"] == 0.0][0]
    for pt in (base, p):
        d = S.numeric(S.DATA / "rotating_pipe_dns" / ("stats_inn_Retau1140_N%g.dat" % pt["N"]))
        ut = np.sqrt(pt["lam_dns"] / 8)
        yd = 1 - d[:, 1] / pt["Re_tau"]
        cols = dict(uu=d[:, 7]**2, vv=d[:, 6]**2, ww=d[:, 5]**2, uv=np.abs(d[:, 8]))
        order = np.argsort(1 - yd)

        def dns(name, st, cols=cols, yd=yd, order=order, ut=ut):
            return float(np.interp(st, (1 - yd)[order], cols[name][order])) * ut**2

        print("\n-- N %g (uu axial, vv radial, ww azimuthal, uv |<u_r u_z>|)" % pt["N"], flush=True)
        s, q, B = solve("pipe", S.rotating_pipe_case, pt)
        stresses(s, q, "hi", ST, ut, 1.0, [("uu", 4, 1), ("vv", 2, 1), ("ww", 3, 1), ("uv", 6, 1)], dns)
        table(s, q, B, "hi", ST, ut, 1.0, (0, 2), "<u_r u_z>")
        table(s, q, B, "hi", ST, ut, 1.0, (0, 0), "<u_r u_r>")
        ktable(s, q, B, "hi", ST, ut, 1.0)

    print("\n== plane Couette, Re_tau 700; simulation profiles at 509 and 989 (no solve there); H = half gap")
    p = S.couette_points()[0]
    s, q, B = solve("couette", S.couette_case, p)
    ut = 1.0
    half = s.yc < 1.0
    yp = s.yc[half] * 700
    for name in ("coue507.dat", "coue986.dat"):
        d = S.numeric(S.DATA / "couette_dns" / name)
        print("\n  against %s: columns y+, then model and simulation U+, uu, vv, ww, -uv" % name)
        for y in (15.0, 50.0, 100.0, 200.0, 400.0):
            mod = [np.interp(y, yp, q[half, 0])] + [np.interp(y, yp, q[half, c]) * sg for c, sg in
                                                  ((2, 1), (3, 1), (4, 1), (5, -1))]
            sim = [np.interp(y, d[:, 1], d[:, 2]), np.interp(y, d[:, 1], d[:, 3])**2,
                   np.interp(y, d[:, 1], d[:, 4])**2, np.interp(y, d[:, 1], d[:, 5])**2, -np.interp(y, d[:, 1], d[:, 6])]
            print("    %6.0f" % y + "".join("  %7.3f %7.3f" % (a_, b_) for a_, b_ in zip(mod, sim)))
        ym = d[-1, 1] / d[-1, 0]
        print("    centre: model U_c+ %.3f, vv %.3f, -uv %.3f; simulation (last row, y+ %.0f) U+ %.3f, vv %.3f, -uv %.3f"
              % (0.5 * s.case.Uhi[0], np.interp(700, s.yc * 700, q[:, 3]), -np.interp(700, s.yc * 700, q[:, 5]),
                 d[-1, 1], d[-1, 2], d[-1, 4]**2, -d[-1, 6]))
    st = [0.02, 0.1, 0.3, 1.0]
    table(s, q, B, "lo", st, ut, 1.0, (0, 1), "<uv>")
    table(s, q, B, "lo", st, ut, 1.0, (1, 1), "<vv>")
    ktable(s, q, B, "lo", st, ut, 1.0)
