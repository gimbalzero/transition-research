"""Second 1-D code for SSG/LRR-RSM-w2012 (b1d/SPEC.md section 8, item 3), written from the NASA TMR page's text.

Only verification cases: six of b1d/solver_cases.json and three plane channels that are not rows. No scored row is
solved and nothing is compared with a target or data. Writes the .log beside this file.

    python validation/turbmom_b1d_ssglrr_tmr.py
"""
import json
import os
import sys
import warnings
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import numpy as np  # noqa: E402
from scipy.sparse.linalg import splu  # noqa: E402

from turbmom.b1d_ssglrr_tmr import Case  # noqa: E402

warnings.simplefilter("ignore", RuntimeWarning)  # rejected pseudo-time trial steps
GRIDS = (200, 400, 800)
OUT = []


def say(*a):
    line = " ".join(str(x) for x in a)
    OUT.append(line)
    print(line, flush=True)


def fmt(d):
    return "  ".join(f"{k} {v:.7g}" for k, v in d.items())


def curved_laminar(nu, R):
    """w = -G/(2 nu) r ln r + B r + C/r, w = 0 on both walls, int w r dr = R (H = 1)."""
    ri, ro = R - 0.5, R + 0.5
    basis = [lambda r: -r * np.log(r) / (2 * nu), lambda r: r, lambda r: 1 / r]

    def integral(n):                      # int basis_n r dr
        F = [lambda r: -(r ** 3 * np.log(r) / 3 - r ** 3 / 9) / (2 * nu), lambda r: r ** 3 / 3, lambda r: r]
        return F[n](ro) - F[n](ri)

    M = [[b(ri) for b in basis], [b(ro) for b in basis], [integral(n) for n in range(3)]]
    G, B, C = np.linalg.solve(M, [0.0, 0.0, R])

    def tau(r):                           # nu (w' - w/r)
        return nu * (-G / (2 * nu) - 2 * C / r ** 2)

    return {"Cf_convex": 2 * abs(tau(ri)), "Cf_concave": 2 * abs(tau(ro))}


def exact_laminar(flow, p):
    if flow == "channel":
        Ub = p["Re_tau"] / 3
        return {"Ub_plus": Ub, "Uc_plus": p["Re_tau"] / 2, "Cf": 2 / Ub ** 2}
    if flow in ("pipe", "rotating_pipe"):     # rotating pipe: solid-body swirl, Poiseuille axial flow
        lam = 64 / p["Re_b"]
        return {"lambda": lam, "Ub_plus": np.sqrt(8 / lam)}
    if flow == "couette":
        return {"Cf": 2 / p["Re_c"]}
    if flow == "rotating_channel":            # Coriolis goes into the pressure
        rt = np.sqrt(3 * p["Re_b"])
        return {"Retau_unstable": rt, "Retau_stable": rt}
    return curved_laminar(1 / p["Re_b"], p["R"])


def solve(flow, n, p, factor=1.0, mean="weighted", frame="walls", **kw):
    c = Case(flow, n, mean=mean, frame=frame, **p)
    q = c.solve(factor=factor, **kw)
    return c, q


def operator_check(n):
    """Cylindrical tensor diffusion of the code against the same operator evaluated in Cartesian components."""
    c = Case("curved_channel", n, Re_b=1000, R=2.0)
    A = np.array([[1.0, 0.3, -0.2], [0.3, 0.8, 0.5], [-0.2, 0.5, 1.2]])
    B = np.array([[0.4, -0.1, 0.2], [-0.1, 0.3, 0.1], [0.2, 0.1, 0.5]])

    def field(r):                  # cylindrical components (z, r, theta)
        return A * np.sin(1.3 * r) + B * r ** 2

    def gamma(r):
        return np.array([[1.0, 0, 0], [0, 1 + 0.2 * r, 0.3 * np.cos(r)], [0, 0.3 * np.cos(r), 2 - 0.1 * r ** 2]])

    def basis(x, y):               # columns: e_z, e_r, e_theta in Cartesian (x, y, z)
        r = np.hypot(x, y)
        return np.array([[0, x / r, -y / r], [0, y / r, x / r], [1, 0, 0]]), r

    def T(x, y):
        Q, r = basis(x, y)
        return Q @ field(r) @ Q.T

    h = 1e-4
    steps = (np.array([h, 0]), np.array([0, h]))

    def flux(k, x, y):             # Gam_kl d_l T_ij
        Q, r = basis(x, y)
        G = Q @ gamma(r) @ Q.T
        return sum(G[k, l] * (T(*(np.array([x, y]) + s)) - T(*(np.array([x, y]) - s))) / (2 * h)
                   for l, s in enumerate(steps))

    R = np.array([field(r) for r in c.x])
    Gam = np.array([gamma(r) for r in c.x])
    num = c.diffuse(R, Gam)
    worst = scale = 0.0
    for j in range(5, c.m - 5, max(1, c.m // 20)):
        r = c.x[c.i0 + j]
        exact = sum((flux(k, *(np.array([r, 0]) + s)) - flux(k, *(np.array([r, 0]) - s))) / (2 * h)
                    for k, s in enumerate(steps))
        Q = basis(r, 0.0)[0]
        exact = Q.T @ exact @ Q
        worst, scale = max(worst, np.abs(num[j] - exact).max()), max(scale, np.abs(exact).max())
    return worst / scale


def newton_correction(c, q):
    """One full Newton step from the solution: change of L = ln(om g^2), and of the stresses over max k."""
    dq = splu(c.jacobian(q).tocsc()).solve(c.residual(q))
    Y = np.abs(dq[:c.m * c.nv].reshape(c.m, c.nv))
    R = c.fields(q)[0]
    return max(Y[:, c.lcol:].max(), Y[:, :c.lcol].max() / (0.5 * np.trace(R, axis1=1, axis2=2)).max())


def case(name, flow, p, mean="weighted"):
    say(f"\n== {name}: " + " ".join(f"{k} {v}" for k, v in p.items() if k != "utau"))
    values = []
    grids = list(GRIDS)
    for n in grids:                              # doubled further while the last pair differs by more than the limit
        res = []
        for factor in (1.0, 10.0):
            c, q = solve(flow, n, p, factor, mean=mean)
            res.append((c.outputs(q), c, q))
        o, c, q = res[0]
        two = max(abs(res[1][0][k] / o[k] - 1) for k in o)
        mn, cs = c.diagnostics(q)
        corr = newton_correction(c, q)
        say(f"n {n:4d}  {fmt(o)}  | two starts differ {two:.1e}  max k/(om nu) {c.nut_max(q):.1f}"
            f"  min normal stress > 0: {mn > 0}  max correlation {cs:.3f}  Newton correction < 1e-6: "
            f"{bool(corr < 1e-6)}")
        values.append(o)
        if n == grids[-1] and n < 6400 and max(abs(o[k] / values[-2][k] - 1) for k in o) >= 2e-4:
            grids.append(2 * n)
    a, b, d = values[-3:]
    change = max(abs(d[k] / b[k] - 1) for k in d)
    say(f"       {grids[-2]} -> {grids[-1]} change {change:.1e} (limit 2e-4): {'ok' if change < 2e-4 else 'NOT CONVERGED'};"
        f" order {', '.join(f'{np.log2(abs((b[k] - a[k]) / (d[k] - b[k]))):.2f}' for k in d)}")
    say("  extrapolated  " + fmt({k: d[k] + (d[k] - b[k]) / 3 for k in d}))


def main():
    cases = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]
    names = ("channel", "pipe", "couette", "rotating_channel", "rotating_pipe", "curved_channel")
    par = {n: {k: v for k, v in cases[n].items() if k not in ("flow", "name")} for n in names}

    say("SSG/LRR-RSM-w2012, second code from the TMR text. Cross-diffusion max(.,0) as published, no floor on CD.")
    say("\nLaminar (stresses zero) against the exact solution, n = 400; largest relative error, limit 1e-4")
    for n in names:
        c = Case(n, 400, turb=False, **par[n])
        o, e = c.outputs(c.solve()), exact_laminar(n, par[n])
        err = max(abs(o[k] / e[k] - 1) for k in o)
        say(f"  {n:17s} {fmt(o)}  error {err:.1e} {'ok' if err < 1e-4 else 'FAIL'}")

    for n in names:
        case(n, n, par[n])
    for rt in (178.1, 392.2, 587.2):
        case(f"channel Re_tau {rt}", "channel", dict(Re_tau=rt, utau=1.0))

    say("\n== curved_channel with the plain gap mean, int w dr / H = 1 (printed beside, never scored)")
    c, q = solve("curved_channel", 800, par["curved_channel"], mean="gap")
    say("n  800  " + fmt(c.outputs(q)))

    say("\n== iteration tolerance tenfold tighter, n = 400: largest relative change (limit 2e-5)")
    for n in names:
        c, q = solve(n, 400, par[n])
        c2, q2 = solve(n, 400, par[n], tol=1e-9)
        o, o2 = c.outputs(q), c2.outputs(q2)
        say(f"  {n:17s} {max(abs(o2[k] / o[k] - 1) for k in o):.1e}")

    say("\n== F1 near the channel centre, n = 800 (CD = 0 on the symmetry plane, so zeta returns to its first branch)")
    c, q = solve("channel", 800, par["channel"])
    R, L, _ = c.fields(q)
    F1 = c.blend(R, L)[4]
    for y in (0.3, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
        say(f"  y {y:.1f}  F1 {np.interp(y, c.x, F1):.3f}")

    say("\n== reductions of the cylindrical and rotating operators, n = 400")
    c, q = solve("pipe", 400, par["pipe"])
    lam = c.outputs(q)["lambda"]
    c, q = solve("rotating_pipe", 400, dict(par["rotating_pipe"], Re_b=par["pipe"]["Re_b"], N=0.0))
    say(f"  rotating pipe at N = 0 against pipe: lambda {c.outputs(q)['lambda']:.7g} and {lam:.7g}")
    c, q = solve("rotating_channel", 400, dict(Re_b=20000, Ro=0.0, utau=0.05))
    o = c.outputs(q)
    rt = o["Retau_stable"]
    c2, q2 = solve("channel", 400, dict(Re_tau=float(rt), utau=1.0))
    say(f"  rotating channel at Ro = 0: walls {o['Retau_unstable']:.6g} {rt:.6g}; plane channel at that Re_tau gives "
        f"Re_b {c2.outputs(q2)['Ub_plus'] * rt:.6g} (20000)")
    cur, q = solve("curved_channel", 400, dict(Re_b=20000, R=2000.0, utau=0.05))
    o = cur.outputs(q)
    say(f"  curved channel at r_c/H = 2000, Re_b 20000 (H = 2 h): Cf {o['Cf_convex']:.6g} {o['Cf_concave']:.6g}")
    c3, q3 = solve("rotating_channel", 400, dict(Re_b=10000, Ro=0.0, utau=0.05))
    say(f"  plane channel with the same H and bulk velocity (h = H/2, Re_b h = 10000): Cf "
        f"{2 * (c3.outputs(q3)['Retau_stable'] / 10000) ** 2:.6g}")

    say("\n== cylindrical tensor diffusion, all components and cross terms, against a Cartesian evaluation")
    for n in (100, 200, 400):
        say(f"  n {n}  largest relative difference {operator_check(n):.1e}")
    c, q = solve("rotating_pipe", 400, par["rotating_pipe"])
    c2, q2 = solve("rotating_pipe", 400, par["rotating_pipe"], frame="inertial")
    say(f"  rotating pipe, frame of the walls and inertial frame: lambda {c.outputs(q)['lambda']:.7g} "
        f"{c2.outputs(q2)['lambda']:.7g}")

    Path(__file__).with_suffix(".log").write_text("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
