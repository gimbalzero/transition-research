"""Screen S-TERM (reports/turbmom_ops/b1d/screen_term_plan.md): the published closure on simulated stresses.

Run:  python validation/turbmom_b1d_rsm_term.py
Data only: no flow is solved, no constant fitted. Screen-grade.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm as m  # noqa: E402
from turbmom import b1d_rsm_screen as S  # noqa: E402

COMP = [("uv", None), ("vv", None), ("uu", None), ("ww", None)]
CH = S.DATA / "channel_dns"


def table(path, comment="%"):
    return np.array([[float(x) for x in line.split()] for line in open(path)
                     if line.strip() and not line.startswith(comment)])


def closure(cyl, r, U, dU, R, eps):
    """The solver's model routine at points r (alpha = 1): (production and curvature terms, pressure-strain, P_k) with
    stresses R (n, 3, 3) in (x, y, z) for the plane channel or (r, theta, z) for the curved one."""
    n = len(r)
    case = m.Case("cyl" if cyl else "plane", 0.5, 1.5, "wall", "wall", nu=1e-30)
    s = m.Solver(case, max(n, 3))
    s.n, s.yc = n, np.asarray(r, float)
    q = np.zeros((n, m.NV))
    q[:, 2:8] = m.pack(R)
    q[:, 8], q[:, 9] = eps, 1.0
    gc = np.zeros((n, m.NV))
    q[:, 0] = U if cyl else 0.0
    gc[:, 0] = dU
    f = s.fields(q, gc)
    G = np.zeros((n, 3, 3))
    if cyl:
        G[:, 1, 0], G[:, 0, 1] = dU, -U / r
    else:
        G[:, 0, 1] = dU
    exact = -(R @ np.swapaxes(G, 1, 2) + G @ np.swapaxes(R, 1, 2))
    if cyl:
        exact = exact - (U / r)[:, None, None] * (m.LAM @ R + R @ m.LAM.T)
    # src = P + phi - (2/3) eps I at alpha = 1
    P_full = -(R @ np.swapaxes(G, 1, 2) + G @ np.swapaxes(R, 1, 2))
    phi = f["src"] - P_full + (2.0 / 3.0) * np.asarray(eps)[:, None, None] * np.eye(3)
    return exact, phi, f["P"]


def stress(uu, vv, ww, uv, order):
    """(n, 3, 3) with order = indices of (streamwise, normal, span)."""
    i, j, k = order
    R = np.zeros((len(uu), 3, 3))
    R[:, i, i], R[:, j, j], R[:, k, k] = uu, vv, ww
    R[:, i, j] = R[:, j, i] = uv
    return R


def plane(Re, y_h):
    """Plane channel profile and budgets (wall units) at y/h."""
    a = table(CH / ("hoyas_jimenez_Re%d.prof" % Re))
    y, yp, U = a[:, 0], a[:, 1], a[:, 2]
    dU = np.gradient(U, yp)
    at = lambda v: np.interp(y_h, y, v)
    R = stress(at(a[:, 3]**2), at(a[:, 4]**2), at(a[:, 5]**2), at(a[:, 10]), (0, 1, 2))
    bud = {}
    for c in ("uu", "vv", "ww", "uv", "kbal"):
        b = table(CH / ("hoyas_jimenez_Re%d.bal.%s" % (Re, c)))
        bud[c] = {name: np.interp(y_h, b[:, 0], b[:, j]) for j, name in
                  enumerate(["yh", "yp", "diss", "prod", "ps", "pd", "td", "vd"])}
    return R, at(dU), bud, (y, yp, a)


IDX = {"uu": (0, 0), "vv": (1, 1), "ww": (2, 2), "uv": (0, 1)}


def control():
    print("1. plane channel: model term, simulated term, model minus simulation, each over P_k")
    y_h = np.array([0.1, 0.2, 0.3])
    for Re in (950, 2000):
        R, dU, bud, (y, yp, a) = plane(Re, y_h)
        eps = -bud["kbal"]["diss"]
        Pk = bud["kbal"]["prod"]
        _, phi, _ = closure(False, np.ones(3), np.zeros(3), dU, R, eps)
        k = 0.5 * np.trace(R, axis1=1, axis2=2)
        # turbulent diffusion (GGDH) on the simulated profile, T = k/eps
        h = yp[-1] / y[-1]
        fine = np.linspace(0.05, 0.4, 141)
        Rf, dUf, budf, _ = plane(Re, fine)
        ef = -budf["kbal"]["diss"]
        kf = 0.5 * np.trace(Rf, axis1=1, axis2=2)
        D = m.C["cmu"] / m.C["sk"] * (kf / ef) * Rf[:, 1, 1]
        print("  Re_tau %d; eps/P_k at y/h 0.1, 0.2, 0.3: %s" % (Re, " ".join("%.2f" % v for v in eps / Pk)))
        print("  %-4s %-6s %22s %22s %22s" % ("comp", "term", "y/h 0.1", "y/h 0.2", "y/h 0.3"))
        for c, (i, j) in IDX.items():
            sim_ps = bud[c]["ps"] + bud[c]["pd"]
            sim_eps = -bud[c]["diss"]
            iso = (2.0 / 3.0) * eps * (i == j)
            Td = np.gradient(D * np.gradient(Rf[:, i, j], fine * h), fine * h)
            for term, mod, sim in (("phi", phi[:, i, j], sim_ps), ("eps", iso, sim_eps),
                                   ("Tdiff", np.interp(y_h, fine, Td), bud[c]["td"])):
                print("  %-4s %-6s " % (c, term)
                      + " ".join("%6.2f %6.2f %+6.2f  " % (mo / p, si / p, (mo - si) / p)
                                 for mo, si, p in zip(mod, sim, Pk)))


def residual(exact, phi, eps, P):
    """E for the four equations, normalised as the plan says; (n, 4) in the order uv, vv, uu, ww."""
    def e(i, j, shear):
        v = exact[:, i, j] + phi[:, i, j] - (0.0 if shear else (2.0 / 3.0) * eps)
        return v / (np.abs(exact[:, i, j]) if shear else (2.0 / 3.0) * eps)
    return e


def balance():
    print("\n2. balance on the curved channel, Delta = E(curved) - E(plane, Re_tau 950); eps = P_k (0.8, 1.2)")
    stations = np.array([0.1, 0.15, 0.2, 0.3])
    Rc, dUc, _, _ = plane(950, stations)
    Pc = -Rc[:, 0, 1] * dUc
    exact0, phi0, _ = closure(False, np.ones(4), np.zeros(4), dUc, Rc, Pc)

    def E(exact, phi, eps, it, inn):
        out = {}
        for name, (i, j) in (("uv", (it, inn)), ("vv", (inn, inn)), ("uu", (it, it)), ("ww", (2, 2))):
            v = exact[:, i, j] + phi[:, i, j] - (0.0 if name == "uv" else (2.0 / 3.0) * eps)
            out[name] = v / (np.abs(exact[:, i, j]) if name == "uv" else (2.0 / 3.0) * eps)
        return out

    E0 = E(exact0, phi0, Pc, 0, 1)
    # plane: <uv> negative where dU/dy > 0; the shear residual is taken with the sign of the exact production
    E0["uv"] = E0["uv"] * np.sign(exact0[:, 0, 1])
    print("  plane control E itself: " + "; ".join(
        "%s %s" % (k, " ".join("%+.2f" % v for v in E0[k])) for k in ("uv", "vv", "uu", "ww")))
    out = {}
    print("  %-6s %-8s %-4s %s" % ("r_c/H", "wall", "comp", "Delta at y/H 0.1, 0.15, 0.2, 0.3   [eps 0.8, 1.2]"))
    for p in S.curved_points():
        a, rc = p["file"], p["rc"]
        y = a[:, 1]
        for wall in ("convex", "concave"):
            yy = stations * 0.5 if wall == "convex" else 1 - stations * 0.5
            at = lambda col: np.interp(yy, y, a[:, col])
            r = rc - 0.5 + yy
            U, dU = at(2), at(10)
            R = stress(at(5)**2, at(6)**2, at(7)**2, -at(8), (1, 0, 2))
            Pk = -R[:, 0, 1] * (dU - U / r)
            res = {}
            for f in (1.0, 0.8, 1.2):
                eps = f * Pk
                exact, phi, _ = closure(True, r, U, dU, R, eps)
                e = E(exact, phi, eps, 1, 0)
                e["uv"] = e["uv"] * np.sign(exact[:, 0, 1])
                res[f] = {k: e[k] - E0[k] for k in e}
            out[(rc, wall)] = res
            for k in ("uv", "vv", "uu", "ww"):
                print("  %-6g %-8s %-4s %s   [%s] [%s]" % (rc, wall, k,
                      " ".join("%+.2f" % v for v in res[1.0][k]),
                      " ".join("%+.2f" % v for v in res[0.8][k]), " ".join("%+.2f" % v for v in res[1.2][k])))
    return out


def verdict(out):
    print("\n3. the plan's lines, convex wall")
    fails = []
    for k in ("uv", "vv", "uu", "ww"):
        ok = True
        signs = []
        for rc in (6.0, 3.0):
            v = out[(rc, "convex")]
            sel = [i for i in range(4) if all(abs(v[f][k][i]) > 0.15 for f in (1.0, 0.8, 1.2))
                   and len({np.sign(v[f][k][i]) for f in (1.0, 0.8, 1.2)}) == 1]
            s = [np.sign(v[1.0][k][i]) for i in sel]
            same = max(s.count(1), s.count(-1)) if s else 0
            ok &= same >= 2
            signs.append(1 if s.count(1) >= s.count(-1) else -1)
        ok &= len(set(signs)) == 1
        ok &= np.max(np.abs(out[(6.0, "convex")][1.0][k])) > np.max(np.abs(out[(20.0, "convex")][1.0][k]))
        if ok:
            fails.append(k)
    top = max(np.max(np.abs(out[(rc, "convex")][1.0][k])) for rc in (6.0, 3.0) for k in ("uv", "vv", "uu", "ww"))
    print("  components meeting the 'fails' line: %s; largest |Delta| on the judged walls %.2f" % (fails or "none", top))
    print("  verdict: %s" % ("redistribution fails there" if fails else
                             "redistribution is not at fault there" if top < 0.07 else "the data can't say"))


if __name__ == "__main__":
    control()
    verdict(balance())
