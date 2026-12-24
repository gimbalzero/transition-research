"""B1D free-shear solver, check (b): manufactured solutions (solver_verification_plan.md).

Smooth fields; source terms from this script's own statement of the similarity equations (rows_f7_f5t.md section 2),
by 6th-order differences of the analytic fields.  n = 100, 200, 400, 800.  Pass: max error / max field < 1e-3 at
n = 800 and observed order log2(e400 / e800) >= 1.8.  Errors are printed in units of 1e-4; no spreading rate is
printed.  Sharp fronts, the ambient sequence and the domain rule are not tested by this.
"""
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_free as free  # noqa: E402
from turbmom import b1d_splu_guard  # noqa: E402
b1d_splu_guard.install(free)       # SuperLU's breakdowns are a singular matrix (judge/b1d_splu_guard_gate.md)
sys.path.insert(0, str(ROOT / "tools"))
from b1d_free_tag import tag  # noqa: E402

H = 1e-3
XG, WG = np.polynomial.legendre.leggauss(40)
S_MADE = 0.12                                   # the manufactured wake eigenvalue


def D(f, x):
    return (45 * (f(x + H) - f(x - H)) - 9 * (f(x + 2 * H) - f(x - 2 * H)) + (f(x + 3 * H) - f(x - 3 * H))) / (60 * H)


def integral(f, x):
    """int_0^x f, one Gauss rule per point."""
    t = 0.5 * x[:, None] * (XG + 1)
    return 0.5 * x * np.sum(WG * f(t), axis=1)


def fields(kind, r):
    if kind == "mixing":
        lo = r / (1 - r)
        return dict(f=lambda x: lo + 0.5 * (1 + np.tanh(1.5 * x)), nt=lambda x: 0.05 * (1.3 + np.sin(0.9 * x + 0.5)),
                    k=lambda x: 0.02 * (1.3 + np.sin(1.1 * x)), w=lambda x: 2 * (1.6 + 0.6 * np.cos(1.3 * x)))
    f = (lambda x: np.exp(-math.log(2) * x**2)) if kind == "wake" else (lambda x: 1 / (1 + x**2) ** 2)
    return dict(f=f, nt=lambda x: 0.05 * (1.2 + np.cos(1.3 * x)), k=lambda x: 0.02 * (1.5 + np.cos(1.1 * x)),
                w=lambda x: 2 * (1.5 + 0.5 * np.cos(1.7 * x)))


def operator(flow, model, q, x):
    """left-hand sides of the similarity equations (each written as diffusion + sources + advection = 0)."""
    kind, m, _ = free.FLOWS[flow]
    p = (m + 1) / 2
    y = np.where(x == 0, 1e-4, x) if m else x
    f = q["f"](y)
    df = D(q["f"], y)
    F = integral(lambda t: np.abs(t) ** m * q["f"](t) if m else q["f"](t), y)
    jet, wake = kind == "jet", kind == "wake"
    a = p * F / y**m if jet else (S_MADE * y if wake else F)

    def nut(t):
        if model == "sa":
            return q["nt"](t)
        k, w = q["k"](t), q["w"](t)
        if model == "kw":
            return k / np.maximum(w, 0.875 * np.abs(D(q["f"], t)) / 0.3)
        return k / w

    def div(flux):
        return D(flux, y) / y**m if m else D(flux, y)

    out = {"f": div(lambda t: (t if m else 1.0) * nut(t) * D(q["f"], t)) + a * df
                + (p * f**2 if jet else (S_MADE * (m + 1) * f if wake else 0))}
    w_ = (lambda t: t) if m else (lambda t: 1.0)     # signed: |t| has a kink the stencil would straddle at the axis
    if model == "sa":
        n_, dn = q["nt"](y), D(q["nt"], y)
        decay = -(1 - p) * f if jet else (S_MADE * m if wake else -f)
        out["nt"] = (0.1355 * np.abs(df) * n_ + (div(lambda t: w_(t) * q["nt"](t) * D(q["nt"], t)) + 0.622 * dn**2) / (2 / 3)
                     + decay * n_ + a * dn)
        return out
    k, w = q["k"](y), q["w"](y)
    dk, dw = D(q["k"], y), D(q["w"], y)
    nu = nut(y)
    Pk = np.minimum(nu * df**2, 20 * 0.09 * w * k)
    if model == "kw":
        sk, sw, beta = 0.6, 0.5, 0.0708 * np.ones_like(y)
        Pw = 13 / 25 * df**2 * w / np.maximum(w, 0.875 * np.abs(df) / 0.3)
        if jet and m == 1:
            v_r = f - p * F / y**2
            chi = np.abs(0.25 * df**2 * v_r / (0.09 * w) ** 3)
            beta = beta * (1 + 85 * chi) / (1 + 100 * chi)
        X = 0.125 * np.maximum(dk * dw, 0) / w
    else:
        sk, sw, beta = 1.0, 0.856, 0.0828 * np.ones_like(y)
        al = 0.0828 / 0.09 - 0.856 * 0.41**2 / 0.3
        Pw = al * df**2
        X = 2 * 0.856 * dk * dw / w
    ck = 2 * p * f if jet else (S_MADE * 2 * (m + 1) if wake else 0)
    cw = (1 + p) * f if jet else (S_MADE * (m + 2) if wake else f)
    out["k"] = div(lambda t: w_(t) * sk * q["k"](t) / q["w"](t) * D(q["k"], t)) + Pk - 0.09 * w * k + ck * k + a * dk
    out["w"] = div(lambda t: w_(t) * sw * q["k"](t) / q["w"](t) * D(q["w"], t)) + Pw - beta * w**2 + X + cw * w + a * dw
    return out


def run(flow, model, n):
    kind, m, r = free.FLOWS[flow]
    layer = free.Layer(flow, model, 2.0, n)
    x = layer.x
    q = fields(kind, r)
    exact = {v: q[v](x) for v in layer.names if v != "F"}
    if "F" in layer.names:
        exact["F"] = integral(lambda t: np.abs(t) ** m * q["f"](t) if m else q["f"](t), x)
    L = operator(flow, model, q, x)
    src = np.zeros((layer.n, len(layer.names)))
    lo, hi = layer.edge_f
    edge = free.Edge(omega=float(q["w"](x[-1:])[0]), k=float(q["k"](x[-1:])[0]), nt=float(q["nt"](x[-1:])[0]))
    for j, v in enumerate(layer.names):
        if v == "F":
            continue                                        # the integral of f: left to the scheme
        src[:, j] = -L[v]
        if v == "f" and kind != "mixing":                   # row i holds the balance of node i - 1; row 0: f(0) = 1
            src[:, j] = np.r_[exact[v][0] - 1.0, -L[v][:-1]]
            continue
        ends = [-1] + ([0] if kind == "mixing" or v == "f" else [])
        for i in ends:
            if v == "f":
                target = hi if i == -1 else (lo if kind == "mixing" else 1.0)
            else:
                target = {"nt": edge.nt, "k": edge.k, "w": edge.omega}[v]     # the solver's one value for both edges
            src[i, j] = exact[v][i] - target
    U = {v: exact[v].copy() for v in layer.names}
    g = {"S": S_MADE} if kind == "wake" else {}
    ok, _ = layer.newton(U, g, edge, tol=1e-10, cfl=1e9, maxit=60, source=src)
    err = {v: float(np.max(np.abs(U[v] - exact[v])) / np.max(np.abs(exact[v]))) for v in layer.names}
    if kind == "wake":
        err["S"] = abs(g["S"] / S_MADE - 1)
    return ok, err


def main():
    np.seterr(all="ignore")
    ns = (100, 200, 400, 800)
    print("B1D free-shear manufactured solutions: errors in units of 1e-4 at n = 100 200 400 800; order 400->800" + tag())
    bad = 0
    for flow in ("plane_jet", "round_jet", "plane_wake", "round_wake", "mixing_r03"):
        for model in ("sa", "kw", "sst"):
            res = [run(flow, model, n) for n in ns]
            conv = all(o for o, _ in res)
            for v in res[0][1]:
                e = [r[1][v] for r in res]
                order = math.log2(e[2] / e[3]) if e[3] > 0 else float("inf")
                passed = conv and e[3] < 1e-3 and order >= 1.8
                bad += not passed
                print(f"{flow:11s} {model:4s} {v:3s} " + " ".join(f"{a / 1e-4:9.3f}" for a in e)
                      + f"  order {order:5.2f} {'PASS' if passed else 'FAIL'}" + ("" if conv else " (not converged)"),
                      flush=True)
    print(f"failed: {bad}")


if __name__ == "__main__":
    main()
