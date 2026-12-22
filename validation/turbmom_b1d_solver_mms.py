"""B1D 1-D solver, check (b): manufactured solutions (SPEC section 8; solver_verification_plan.md).

Smooth fields are chosen, and the source terms are computed here from this script's own statement of the equations
(solver_equations.md), by 6th-order differences of the analytic fields; nothing of the solver's residual is used for
them.  n = 100, 200, 400, 800.  Pass: every unknown has max error / max field < 1e-3 at n = 800 and observed order
log2(e400 / e800) >= 1.8.  Errors are printed in units of 1e-4.
"""
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d  # noqa: E402
from turbmom_b1d_solver_common import solver_tag  # noqa: E402

H = 1e-3


def D(f, r):
    return (45 * (f(r + H) - f(r - H)) - 9 * (f(r + 2 * H) - f(r - 2 * H)) + (f(r + 3 * H) - f(r - 3 * H))) / (60 * H)


def fields(kind, x0, x1, level):
    """level 'low': weak shear (limiters mostly inactive); 'high': strong shear (limiters active)."""
    s = lambda r: (r - x0) / (x1 - x0)
    amp = 0.3 if level == "low" else 6.0
    om0 = 8.0 if level == "low" else 2.0
    if kind == "pipe":                      # zero slope on the axis
        return dict(u=lambda r: 1 + amp * np.cos(1.8 * r), k=lambda r: 0.02 * (1.5 + np.cos(2.2 * r)),
                    om=lambda r: om0 * (1.5 + 0.5 * np.cos(2.6 * r)), nt=lambda r: 0.05 * (1 - r**2) * (1.2 + np.cos(2 * r)),
                    th=lambda r: 1 + 0.2 * np.cos(1.5 * r), w=lambda r: 0 * r)
    return dict(u=lambda r: amp * np.sin(1.3 * s(r) + 0.2) + 0.4 * s(r) + 0.3,
                w=lambda r: amp * np.sin(1.1 * s(r) + 0.4) + 0.5,
                k=lambda r: 0.02 * (1.3 + np.sin(2.1 * s(r) + 0.3)),
                om=lambda r: om0 * (1.6 + 0.6 * np.cos(2.7 * s(r))),
                nt=lambda r: 0.15 * s(r) * (1 - s(r)) * (1.3 + np.sin(2 * s(r) + 0.5)),
                th=lambda r: 1 + 0.2 * np.sin(1.7 * s(r) + 0.4))


def operator(model, su, f, r, wallfn):
    """the continuous equations, left-hand sides, at points r."""
    m, V = su.m, su.V
    rr = np.where(r == 0, 1e-4, r) if m else r
    M = su.comp["M"] if su.comp else 0.0
    Pr = su.comp["Pr"] if su.comp else 1.0
    sink = su.sink

    def rho(y):
        return su.comp["p"] / f["th"](y) if su.comp else np.ones_like(y)

    def mu(y):
        if not su.comp:
            return np.full_like(y, su.nu)
        t = f["th"](y)
        return su.nu * t**1.5 * 1.41 / (t + 0.41)

    def strain(y):
        S2, W2 = 0.0, 0.0
        if "u" in su.mom:
            du = D(f["u"], y)
            S2, W2 = S2 + du**2, W2 + (du - su.vort_shift) ** 2
        if "w" in su.mom:
            dw, om_ = D(f["w"], y), f["w"](y) / y
            S2, W2 = S2 + (dw - om_) ** 2, W2 + (dw + om_) ** 2
        return np.sqrt(S2), np.sqrt(W2)

    def sst(y):
        k, om, d = f["k"](y), f["om"](y), wallfn(y)
        kdw = D(f["k"], y) * D(f["om"], y)
        CD = np.maximum(2 * rho(y) * 0.856 * kdw / om, 1e-20)
        a = np.sqrt(k) / (0.09 * om * d)
        b = 500 * mu(y) / rho(y) / (d**2 * om)
        arg1 = np.minimum(np.maximum(a, b), 4 * rho(y) * 0.856 * k / (CD * d**2))
        F1 = np.tanh(np.minimum(arg1, 50) ** 4)
        F2 = np.tanh(np.minimum(np.maximum(2 * a, b), 50) ** 2)
        return F1, F2, kdw

    def mut(y):
        if model == "sa":
            nt = f["nt"](y)
            chi = nt / (mu(y) / rho(y))
            if su.ks:
                chi = chi + 0.5 * su.ks / (wallfn(y) + 0.03 * su.ks)
            return rho(y) * nt * chi**3 / (chi**3 + 7.1**3)
        k, om = f["k"](y), f["om"](y)
        S, W = strain(y)
        if model == "kw":
            return rho(y) * k / np.maximum(om, 0.875 * S / 0.3)
        return rho(y) * 0.31 * k / np.maximum(0.31 * om, W * sst(y)[1])

    def div(flux, y):
        return D(flux, y) / y**m

    L = {}
    conv = lambda g: V * D(f[g], rr)
    S, W = strain(rr)
    if "u" in su.mom:
        src = (1 - f["u"](rr) ** 2) if sink else su.G
        L["u"] = div(lambda y: y**m * (mu(y) + mut(y)) * D(f["u"], y), rr) + src - (conv("u") if V else 0)
    if "w" in su.mom:
        L["w"] = D(lambda y: y**2 * (mu(y) + mut(y)) * y * D(lambda z: f["w"](z) / z, y), rr) / rr + su.G
    if su.comp:
        L["th"] = (div(lambda y: y**m * (mu(y) / Pr + mut(y) / 0.9) * D(f["th"], y), rr)
                   + 0.4 * M**2 * (mu(rr) + mut(rr)) * D(f["u"], rr) ** 2)
    if model == "sa":
        nt, d, nu = f["nt"](rr), wallfn(rr), mu(rr) / rho(rr)
        chi = nt / nu
        if su.ks:
            d = d + 0.03 * su.ks
            chi = chi + 0.5 * su.ks / d
        fv1 = chi**3 / (chi**3 + 7.1**3)
        fv2 = 1 - (nt / (nu + nt * fv1) if su.ks else chi / (1 + chi * fv1))
        ft2 = 1.2 * np.exp(-0.5 * chi**2)
        Sb = nt * fv2 / (0.41**2 * d**2)
        St = np.where(Sb >= -0.7 * W, W + Sb, W + W * (0.49 * W + 0.9 * Sb) / ((0.9 - 1.4) * W - Sb))
        St = np.maximum(St, 1e-10)
        rf = np.minimum(nt / (St * 0.41**2 * d**2), 10)
        g = rf + 0.3 * (rf**6 - rf)
        fw = g * (65 / (g**6 + 64)) ** (1 / 6)
        cw1 = 0.1355 / 0.41**2 + 1.622 / (2 / 3)
        L["nt"] = (0.1355 * (1 - ft2) * St * nt - (cw1 * fw - 0.1355 * ft2 / 0.41**2) * (nt / d) ** 2
                   + 1.5 * (div(lambda y: y**m * (mu(y) / rho(y) + f["nt"](y)) * D(f["nt"], y), rr)
                            + 0.622 * D(f["nt"], rr) ** 2) - (conv("nt") if V else 0))
        return L
    k, om, R = f["k"](rr), f["om"](rr), rho(rr)
    dk, dom = D(f["k"], rr), D(f["om"], rr)
    mt = mut(rr)
    if model == "kw":
        gk = lambda y: mu(y) + 0.6 * rho(y) * f["k"](y) / f["om"](y)
        gw = lambda y: mu(y) + 0.5 * rho(y) * f["k"](y) / f["om"](y)
        Pk = np.minimum(mt * S**2, 1.8 * R * om * k)
        Pw = 0.52 * R * S**2 * om / np.maximum(om, 0.875 * S / 0.3)
        beta, X = 0.0708, 0.125 * R / om * np.maximum(dk * dom, 0)
    else:
        def blend(y, a, b):
            F1 = sst(y)[0]
            return F1 * a + (1 - F1) * b
        gk = lambda y: mu(y) + blend(y, 0.85, 1.0) * mut(y)
        gw = lambda y: mu(y) + blend(y, 0.5, 0.856) * mut(y)
        al = lambda be, sw: be / 0.09 - sw * 0.41**2 / 0.3
        Pk = np.minimum(mt * W**2, 1.8 * R * om * k)
        Pw = blend(rr, al(0.075, 0.5), al(0.0828, 0.856)) * R * W**2
        beta = blend(rr, 0.075, 0.0828)
        X = 2 * (1 - sst(rr)[0]) * R * 0.856 * dk * dom / om
    dec = 2 * f["u"](rr) if sink else 0.0
    L["k"] = (div(lambda y: y**m * gk(y) * D(f["k"], y), rr) + Pk - 0.09 * R * om * k - dec * k
              - (V * dk if V else 0))
    L["om"] = (div(lambda y: y**m * gw(y) * D(f["om"], y), rr) + Pw - beta * R * om**2 + X - dec * om
               - (V * dom if V else 0))
    return L


class Sourced(b1d.Problem):
    """the solver, told the manufactured momentum source where its wall stress integrates the momentum balance over
    the half cell at a wall (the rough-wall omega condition uses that stress)."""
    q_u = None

    def wall_stress(self, name, F, g, mue):
        out = super().wall_stress(name, F, g, mue)
        if name == "u" and self.q_u is not None:
            for k, (i, s) in enumerate(((0, 1), (-1, -1))):
                out[k] += s * self.q_u[i] * self.vol[i] / (self.x[i] if self.su.m else 1.0)
        return out


def rough_omega(model, ut, nu, ks):
    """solver_equations.md sections 3 and 4, written again here."""
    kp = ut * ks / nu
    if model == "kw":
        sr = (200 / kp) ** 2 if kp <= 5 else 100 / kp + ((200 / kp) ** 2 - 100 / kp) * math.exp(5 - kp)
    else:
        sr = (50 / kp) ** 2 if kp <= 25 else 100 / kp
    return ut**2 * sr / nu


def run(name, model, su, f, n):
    P = Sourced(su, model, n)
    x = P.x
    walls = [e for e, kind in zip((su.x0, su.x1), su.bc) if kind == "wall"]
    wallfn = lambda y: np.min([np.abs(y - e) for e in walls], axis=0)
    if su.ks:       # two walls; the signed distance is smooth across them, so the stencils may step over a wall
        wallfn = lambda y: np.minimum(y - su.x0, su.x1 - y)
    exact = {v: (f["om"](x) ** (1.0 if su.ks else -0.5) if v == "p" else f[v](x)) for v in P.names}
    # the FD stencils must not step across a wall distance of zero
    xs = x.copy()
    for e, i in ((0, 0), (1, -1)):
        if su.bc[e] == "wall" and not su.ks:
            xs[i] = x[i] + (0.01 if e == 0 else -0.01)
    L = operator(model, su, f, xs, wallfn)
    Q = np.zeros((P.n, P.nv))
    for j, v in enumerate(P.names):
        if v == "p":        # the solver's unknown: omega on rough walls, omega^(-1/2) otherwise
            Q[:, j] = -L["om"] if su.ks else 0.5 * f["om"](xs) ** -1.5 * L["om"]
        else:
            Q[:, j] = -L[v]
    for e, i in ((0, 0), (1, -1)):
        for j, v in enumerate(P.names):
            if v == "nt" and su.ks:
                continue                # Robin: the field satisfies it; the half-cell row takes the interior source
            if su.bc[e] == "wall" or (v == "w" and x[i] == 0):
                target = su.ubc[e] if v == "u" else (1.0 if v == "th" else 0.0)
                if v == "p" and su.ks:
                    y = x[i : i + 1] if i == 0 else x[-1:]
                    k_, om_ = f["k"](y)[0], f["om"](y)[0]
                    du = D(f["u"], y)[0]
                    if model == "kw":
                        nut = k_ / max(om_, 0.875 * abs(du) / 0.3)
                    else:                                   # F2 = 1 at the wall
                        nut = 0.31 * k_ / max(0.31 * om_, abs(du))
                    ut = math.sqrt(abs((su.nu + nut) * du))
                    target = rough_omega(model, ut, su.nu, su.ks)
                Q[i, j] = exact[v][i] - target
    if "u" in P.names:
        inner = -operator(model, su, f, np.array([su.x0, su.x1]), wallfn)["u"] if su.ks else None
        if su.ks:
            P.q_u = np.zeros(P.n)
            P.q_u[0], P.q_u[-1] = inner[0], inner[1]
    F = {v: exact[v].copy() for v in P.names}
    g = {}
    ok, _ = P.newton(F, g, tol=1e-10, cfl=1e8, source=Q, maxit=60)
    err = {}
    for v in P.names:
        scale = np.max(np.abs(exact[v])) or 1.0
        err[v] = float(np.max(np.abs(F[v] - exact[v])) / scale)
    return ok, err


def cases():
    S = b1d.Setup
    nu, ut = 0.01, (3.0, 3.0)
    base = {
        "planar": (lambda: S(0, 1, ("wall", "wall"), nu, ut, 1.0, ubc=(0.3, 0.9), G=1.0), "wall"),
        "cylindrical": (lambda: S(1, 2, ("wall", "wall"), nu, ut, 0.5, m=1, G=1.0), "wall"),
    }
    for geo, (mk, kind) in base.items():
        for level in ("low", "high"):
            yield f"{geo} {level}", mk(), kind, level
    yield "pipe axis low", S(0, 1, ("sym", "wall"), nu, ut, 1.0, m=1, G=1.0), "pipe", "low"
    for level in ("low", "high"):
        yield f"azimuthal {level}", S(1, 2, ("wall", "wall"), nu, ut, 0.5, m=1, mom=("w",), G=0.5), "wall", level
    yield "transpiration low", S(0, 1, ("wall", "wall"), nu, ut, 1.0, G=1.0, V=0.05), "wall", "low"
    yield "compressible planar", S(0, 1, ("wall", "wall"), nu, ut, 1.0, G=1.0, comp=dict(M=2.0, Pr=0.72, p=1.1)), "wall", "low"
    yield "compressible cylindrical", S(1, 2, ("wall", "wall"), nu, ut, 0.5, m=1, G=1.0,
                                        comp=dict(M=2.0, Pr=0.71, p=1.1)), "wall", "low"
    yield "similarity (sink)", S(0, 1, ("wall", "wall"), nu, ut, 1.0, G=0.0, sink=True), "wall", "low"


def rough_cases():
    """rough walls: S-A Robin condition and the k-omega / SST omega condition on a rough wall."""
    S = b1d.Setup
    nu, ut, ks = 0.01, (3.0, 3.0), 1.0
    for geo, mk in (("planar", lambda: S(0, 1, ("wall", "wall"), nu, ut, 1.0, ubc=(0.3, 0.9), G=1.0, ks=ks)),
                    ("cylindrical", lambda: S(1, 2, ("wall", "wall"), nu, ut, 0.5, m=1, G=1.0, ks=ks))):
        for level in ("low", "high"):
            yield f"{geo} rough {level}", mk(), "wall", level


def main():
    ns = (100, 200, 400, 800)
    print("B1D manufactured solutions: max error / max field, units of 1e-4, at n = 100 200 400 800; order 400->800" + solver_tag())
    bad = 0
    for name, su, kind, level in list(cases()) + list(rough_cases()):
        f = fields(kind, su.x0, su.x1, level)
        if su.ks:           # nu~ that satisfies d(nu~)/dn = nu~ / (0.03 ks) at both walls
            f["nt"] = lambda r, a=su.x0, h=0.03 * su.ks: 0.15 * (h + (r - a) * (1 - (r - a)))
        for model in b1d.MODELS:
            res = [run(name, model, su, f, n) for n in ns]
            conv = all(r[0] for r in res)
            for v in res[0][1]:
                e = [r[1][v] for r in res]
                if e[-1] < 1e-9:                              # exact to round-off (the zero swirl field)
                    print(f"{name:26s} {model:4s} {v:3s} exact to round-off PASS")
                    continue
                order = math.log2(e[2] / e[3])
                passed = conv and e[3] < 1e-3 and order >= 1.8
                bad += not passed
                print(f"{name:26s} {model:4s} {v:3s} " + " ".join(f"{x / 1e-4:9.3f}" for x in e)
                      + f"  order {order:5.2f} {'PASS' if passed else 'FAIL'}" + ("" if conv else " (not converged)"),
                      flush=True)
    print(f"failed: {bad}")


if __name__ == "__main__":
    main()
