"""Screen S-RSM: analysis asked after the results. No constant is changed and no altered model is solved.

Run:  python validation/turbmom_b1d_rsm_screen_analysis.py
1. Structural equilibrium of the published model in homogeneous rotating shear and homogeneous curved shear (the
   solver's own model routine at alpha = 1): where a turbulent equilibrium exists, against the exact linear limits.
   No flow data is read.
2. The local rotation or curvature ratio and alpha in the screen's own channel solutions.
3. What the two starts did at Ro 0.9 and N 2 (longer iterations of the same solves).
4. The response of the friction to rotation and curvature, against the plane channel.
"""
import os
import sys

import numpy as np
from scipy.optimize import fsolve

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm as m  # noqa: E402
from turbmom import b1d_rsm_screen as S  # noqa: E402

TARGET = (m.C["ce2"] - 1) / (m.C["ce1"] - 1)          # P/eps at which the eps equation lets eps/k be steady


def equilibrium(kind, ratio, guess):
    """(b_nn, b_tt, b_nt, eps) with k = 1 and mean shear 1: stress anisotropy steady and P/eps = TARGET."""
    if kind == "rotation":                                       # plane: x stream, y normal; ratio = Omega/S
        case = m.Case("plane", 0.0, 1.0, "wall", "wall", nu=1e-12, omega=ratio)
        s = m.Solver(case, 3)
        it, ins, pair = 0, 1, (0, 1)
    else:                                                        # curved: (r, theta, z); ratio = (U/r)/(dU/dr - U/r)
        case = m.Case("cyl", 0.5, 1.5, "wall", "wall", nu=1e-12)
        s = m.Solver(case, 3)
        it, ins, pair = 1, 0, (0, 1)

    def resid(z):
        bn, bt, bnt, eps = z
        b = np.zeros((3, 3))
        b[ins, ins], b[it, it], b[2, 2] = bn, bt, -bn - bt
        b[it, ins] = b[ins, it] = bnt
        R = 2.0 * (b + np.eye(3) / 3)
        q = np.zeros((3, m.NV))
        q[:, 2:8] = m.pack(R[None])[0]
        q[:, 8], q[:, 9] = eps, 1.0
        gc = np.zeros((3, m.NV))
        if kind == "rotation":
            gc[:, 0] = 1.0
        else:
            r = s.yc[1]
            q[:, 0] = ratio * r
            gc[:, 0] = 1.0 + ratio
        f = s.fields(q, gc)
        rhs = f["src"][1]
        if kind == "curved":
            rhs = rhs - ratio * (m.LAM @ R + R @ m.LAM.T)
        struct = rhs - R * np.trace(rhs) / 2
        P = f["P"][1]
        return [struct[ins, ins], struct[it, it], struct[it, ins], P / eps - TARGET]

    sol, info, ier, _ = fsolve(resid, guess, full_output=True, xtol=1e-13)
    R = 2 * (np.array([[sol[0], sol[2], 0], [sol[2], sol[1], 0], [0, 0, -sol[0] - sol[1]]]) + np.eye(3) / 3)
    ok = ier == 1 and max(map(abs, info["fvec"])) < 1e-8 and sol[3] > 0 and np.linalg.eigvalsh(R).min() > 0
    return ok, sol


def branch(kind, step):
    """Follow the equilibrium from ratio 0 until it is lost; return the last ratio and the table."""
    ok, sol = equilibrium(kind, 0.0, [-0.1, 0.2, -0.15, 0.3])
    assert ok
    ratio, table = 0.0, [(0.0, sol)]
    d = step
    while abs(d) > 1e-4 and abs(ratio) < 1.5:
        ok, new = equilibrium(kind, ratio + d, sol)
        if ok and np.abs(new - sol).max() < 0.05:
            ratio, sol = ratio + d, new
            table.append((ratio, sol))
        else:
            d /= 2
    return ratio, table


def section1():
    print("1. homogeneous equilibrium of the published model, P/eps = (Ce2-1)/(Ce1-1) = %.4f" % TARGET)
    for kind, exact, name in (("rotation", "0 < Omega/S < 0.5", "Omega/S"),
                              ("curved", "-0.5 < (U/r)/g < 0, g = dU/dr - U/r", "(U/r)/g")):
        lo, tlo = branch(kind, -0.01)
        hi, thi = branch(kind, 0.01)
        print("  %s: equilibrium exists for %+.3f < %s < %+.3f; exact linear instability for %s"
              % (kind, lo, name, hi, exact))
        print("    %8s %10s %8s" % (name, "-uv/k", "S k/eps"))
        table = dict((round(r, 3), s) for r, s in tlo + thi)
        for r in (-0.2, -0.1, -0.05, -0.02, 0.0, 0.02, 0.05, 0.1, 0.25, 0.4, 0.5):
            key = min(table, key=lambda x: abs(x - r))
            if abs(key - r) < 0.006:
                sol = table[key]
                print("    %8.3f %10.4f %8.3f" % (key, abs(2 * sol[2]), 1 / sol[3]))


def solve(kind, case_of, p, factor=1.0, n=400, iters=400, weight=None):
    case = case_of(p, weight) if weight else case_of(p)
    s = m.Solver(case, n)
    q, info = s.solve(s.start(factor), max_iter=iters)
    return s, q, info


def section2():
    print("\n2. local ratio and alpha in the screen's solutions (first start, n = 400); H = half gap")
    print("   %-24s %-9s %6s %9s %6s" % ("point", "wall", "y/H", "ratio", "alpha"))
    for p in S.rotating_channel_points():
        if p["Ro"] == 0.9:
            continue
        s, q, info = solve("rotch", S.rotating_channel_case, p)
        x, _, _ = s.extended(q)
        dU = s.cell_grad(x)[:, 0]
        om = 0.5 * p["Ro"]
        for wall, d in (("unstable", s.yc), ("stable", 2 - s.yc)):
            sign = 1 if wall == "unstable" else -1
            for yh in (0.03, 0.1, 0.3):
                o = np.argsort(d)
                S_ = sign * float(np.interp(yh, d[o], dU[o]))
                al = float(np.interp(yh, d[o], q[o, 9]))
                print("   %-24s %-9s %6.2f %+9.3f %6.3f" % ("rotating " + p["name"], wall, yh, sign * om / S_, al))
    for p in S.curved_points():
        if p["rc"] not in (40.5, 20.0):
            continue
        s, q, info = solve("curved", S.curved_case, p, weight="area")
        x, _, _ = s.extended(q)
        dU = s.cell_grad(x)[:, 0]
        for wall in ("convex", "concave"):
            d = s.yc - (p["rc"] - 0.5) if wall == "convex" else (p["rc"] + 0.5) - s.yc
            for yh in (0.03, 0.1, 0.3):
                o = np.argsort(d)
                y = yh * 0.5
                u = float(np.interp(y, d[o], q[o, 0]))
                r = float(np.interp(y, d[o], s.yc[o]))
                g = float(np.interp(y, d[o], dU[o])) - u / r
                al = float(np.interp(y, d[o], q[o, 9]))
                print("   %-24s %-9s %6.2f %+9.4f %6.3f" % ("curved " + p["name"], wall, yh, (u / r) / g, al))


def response():
    """Friction with rotation or curvature over the plane channel's, model over model and simulation over
    simulation, at the points whose status is ok. Plane channel: the control (same bulk Reynolds number)."""
    plane_case = m.Case("plane", 0.0, 1.0, "wall", "sym", nu=1.0 / 20000.0, f=0.0025, utau=0.05, lref=1.0,
                        stretch=m.stretch_for(1000.0, 100), constraint=("area", 0, 1.0), drive="f")
    s = m.Solver(plane_case, 400)
    q, info = s.solve(s.start(1.0))
    assert info["converged"]
    plane = abs(s.wall_stress(q)[0][0])                              # u_tau^2/U_b^2; C_f is twice this
    print("\n4. friction over the plane channel's (model plane u_tau^2/U_b^2 %.6e, simulation 2.500e-03)" % plane)
    print("   %-24s %-9s %8s %8s %22s" % ("point", "wall", "model", "sim", "model change / sim change"))
    for kind, pts, case_of, weight, base_m, base_d, label in (
            ("rotch", S.rotating_channel_points(), S.rotating_channel_case, None, plane, 0.0025, "rotating "),
            ("curved", S.curved_points(), S.curved_case, "area", 2 * plane, 0.005, "curved ")):
        for p in pts:
            if p["name"] in ("Ro 0.9", "r_c/H 3"):                    # unconverged
                continue
            s, q, info = solve(kind, case_of, p, weight=weight)
            assert info["converged"]
            fr = S.friction(kind, s, q)
            for wall in fr:
                rm, rd = fr[wall] / base_m, p["dns"][wall] / base_d
                print("   %-24s %-9s %8.3f %8.3f %22.2f" % (label + p["name"], wall, rm, rd, (rm - 1) / (rd - 1)))


def section3():
    print("\n3. the two starts where a point is unconverged (n = 400); residual: rms of residual over (|q| + scale)")
    rot = [p for p in S.rotating_channel_points() if p["Ro"] == 0.9][0]
    pipe = [p for p in S.rotating_pipe_points() if p["N"] == 2.0][0]
    for name, kind, case_of, p in (("rotating channel Ro 0.9", "rotch", S.rotating_channel_case, rot),
                                   ("rotating pipe N 2", "pipe", S.rotating_pipe_case, pipe)):
        for factor in (1.0, 10.0):
            for iters in (400, 3000):
                s, q, info = solve(kind, case_of, p, factor, iters=iters)
                res = float(np.sqrt(np.mean((s.residual(q) / (np.abs(q) + s.scales(q)))**2)))
                k = 0.5 * q[:, 2:5].sum(axis=1)
                print("   %-24s start %4.0f  iterations %4d  %-13s residual %8.1e  largest k/U_b^2 %8.1e  %s"
                      % (name, factor, iters, "converged" if info["converged"] else "NOT CONVERGED", res, k.max(),
                         "  ".join("%s %.4e" % kv for kv in S.friction(kind, s, q).items())), flush=True)
                if info["converged"]:
                    break


if __name__ == "__main__":
    section1()
    section2()
    section3()
    response()
