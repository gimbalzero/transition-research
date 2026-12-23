"""Launder-Sharma free shear, SPEC section 8 check 2: manufactured solutions of the k-epsilon similarity equations
(baseline_ke.md section 5), planar and in r, with the observed order.  Fields, difference stencil and quadrature as the
frozen free-shear script's; the operator is written here from the page.  n = 100, 200, 400, 800.  Pass: max error / max
field < 1e-3 at n = 800 and observed order log2(e400 / e800) >= 1.8.  Errors in units of 1e-4; no spreading rate is
printed.  Sharp fronts, the ambient sequence and the domain rule are not tested by this."""
import math

import numpy as np

from turbmom_b1d_ke_free_common import FREE_ROOT, free, tag
import sys

sys.path[:0] = [str(FREE_ROOT / "validation"), str(FREE_ROOT / "tools")]
from turbmom_b1d_solver_free_mms import S_MADE, D, integral, fields  # noqa: E402


def operator(flow, q, x):
    kind, m, _ = free.FLOWS[flow]
    p = (m + 1) / 2
    y = np.where(x == 0, 1e-4, x) if m else x
    f = q["f"](y)
    df = D(q["f"], y)
    F = integral(lambda t: np.abs(t) ** m * q["f"](t) if m else q["f"](t), y)
    jet, wake = kind == "jet", kind == "wake"
    a = p * F / y**m if jet else (S_MADE * y if wake else F)
    eps = lambda t: 0.09 * q["k"](t) * q["w"](t)                 # positive fields; the model's eps
    nut = lambda t: 0.09 * q["k"](t) ** 2 / eps(t)
    w_ = (lambda t: t) if m else (lambda t: 1.0)

    def div(flux):
        return D(flux, y) / y**m if m else D(flux, y)

    k, e, nu = q["k"](y), eps(y), nut(y)
    P = nu * df**2
    ck = 2 * p * f if jet else (S_MADE * 2 * (m + 1) if wake else 0)
    ce = (3 * p + 1) * f if jet else (S_MADE * (3 * m + 4) if wake else f)
    return {
        "f": div(lambda t: (t if m else 1.0) * nut(t) * D(q["f"], t)) + a * df
             + (p * f**2 if jet else (S_MADE * (m + 1) * f if wake else 0)),
        "k": div(lambda t: w_(t) * nut(t) / 1.0 * D(q["k"], t)) + P - e + ck * k + a * D(q["k"], y),
        "w": div(lambda t: w_(t) * nut(t) / 1.3 * D(eps, t)) + (1.44 * P - 1.92 * e) * e / k + ce * e + a * D(eps, y),
    }, eps


def run(flow, n):
    kind, m, r = free.FLOWS[flow]
    layer = free.Layer(flow, "ke", 2.0, n)
    x = layer.x
    q = fields(kind, r)
    L, eps = operator(flow, q, x)
    exact = {v: (eps(x) if v == "w" else q[v](x)) for v in layer.names if v != "F"}
    if "F" in layer.names:
        exact["F"] = integral(lambda t: np.abs(t) ** m * q["f"](t) if m else q["f"](t), x)
    src = np.zeros((layer.n, len(layer.names)))
    lo, hi = layer.edge_f
    edge = free.Edge(omega=float(eps(x[-1:])[0]), k=float(q["k"](x[-1:])[0]), nt=0.0)
    for j, v in enumerate(layer.names):
        if v == "F":
            continue
        src[:, j] = -L[v]
        if v == "f" and kind != "mixing":                   # row i holds the balance of node i - 1; row 0: f(0) = 1
            src[:, j] = np.r_[exact[v][0] - 1.0, -L[v][:-1]]
            continue
        ends = [-1] + ([0] if kind == "mixing" or v == "f" else [])
        for i in ends:
            target = (hi if i == -1 else (lo if kind == "mixing" else 1.0)) if v == "f" else \
                {"k": edge.k, "w": edge.omega}[v]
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
    print("Launder-Sharma free-shear manufactured solutions: errors in units of 1e-4 at n = 100 200 400 800; "
          "order 400->800" + tag())
    bad = 0
    for flow in ("plane_jet", "round_jet", "plane_wake", "round_wake", "mixing_r03"):
        res = [run(flow, n) for n in ns]
        conv = all(o for o, _ in res)
        for v in res[0][1]:
            e = [r[1][v] for r in res]
            order = math.log2(e[2] / e[3]) if e[3] > 0 else float("inf")
            passed = conv and e[3] < 1e-3 and order >= 1.8
            bad += not passed
            print(f"{flow:11s} {v:3s} " + " ".join(f"{a / 1e-4:9.3f}" for a in e)
                  + f"  order {order:5.2f} {'PASS' if passed else 'FAIL'}" + ("" if conv else " (not converged)"))
    print(f"failed: {bad}")


if __name__ == "__main__":
    main()
