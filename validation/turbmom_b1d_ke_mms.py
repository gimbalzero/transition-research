"""Launder-Sharma, SPEC section 8 check 2: manufactured solutions, planar and in r, with the observed order.

Smooth fields that meet the model's wall behaviour (sqrt(k) and eps linear at a wall, so mu_t = 0 there) are chosen.  The
sources are computed here from this script's own statement of the equations (baseline_ke.md), by 6th-order differences
of the analytic fields; nothing of the solver's residual is used for them.  n = 100, 200, 400, 800.  Pass, as for the
frozen models: every unknown has max error / max field < 1e-3 at n = 800 and observed order log2(e400 / e800) >= 1.8.
Errors are printed in units of 1e-4.
"""
import math

import numpy as np

from turbmom_b1d_ke_common import tag
from turbmom_b1d_solver_mms import D
from turbmom import b1d_ke  # noqa: F401
from turbmom import b1d

PI = math.pi


def fields(kind, x0, x1, amp):
    s = lambda r: (r - x0) / (x1 - x0)
    th = lambda r: 1 + 0.2 * np.sin(1.7 * s(r) + 0.4)
    if kind == "walls":                       # zero k and eps at both ends
        shape = lambda r: np.sin(PI * s(r))
        u = lambda r: amp * np.sin(1.3 * s(r) + 0.2) + 0.4 * s(r) + 0.3
        w = lambda r: amp * np.sin(1.1 * s(r) + 0.4) + 0.5
    elif kind == "pipe":                      # symmetry on the axis (s = 0), wall at s = 1
        shape = lambda r: np.cos(PI / 2 * r)
        u = lambda r: 1 + amp * np.cos(1.8 * r)
        w = lambda r: amp * r * np.cos(1.2 * r)                                    # odd about the axis
    else:                                     # couette: wall at s = 0, u - u_c odd about s = 1
        shape = lambda r: np.sin(PI / 2 * s(r))
        u = lambda r: 1 - amp * np.sin(PI / 2 * (1 - s(r)))
        w = lambda r: 0 * r
    t = (lambda r: 1 - s(r)) if kind == "couette" else s              # zero slope at the symmetry end
    q = lambda r: shape(r) * np.sqrt(0.02 * (1.3 + 0.3 * np.cos(2.1 * t(r) ** 2)))     # sqrt(k), smooth across a wall
    k = lambda r: q(r) ** 2
    eps = lambda r: 0.03 * shape(r) * (1.4 + 0.4 * np.cos(1.6 * t(r) ** 2))
    return dict(u=u, w=w, th=th, k=k, p=eps, q=q)


def operator(su, f, r):
    """the continuous equations, left-hand sides, at points r (never at a wall)."""
    m, V = su.m, su.V
    rr = np.where(r == 0, 1e-3, r) if m else r

    def rho(y):
        return su.comp["p"] / f["th"](y) if su.comp else np.ones_like(y)

    def mu(y):
        if not su.comp:
            return np.full_like(y, su.nu)
        t = f["th"](y)
        return su.nu * t**1.5 * 1.41 / (t + 0.41)

    def mut(y):
        k, e = f["k"](y), f["p"](y)
        Re_t = rho(y) * k**2 / (mu(y) * e)
        return rho(y) * 0.09 * np.exp(-3.4 / (1 + Re_t / 50) ** 2) * k**2 / e

    def div(flux, y):
        return D(flux, y) / y**m

    L = {}
    conv = lambda g: V * D(f[g], rr) if V else 0.0
    S2 = 0.0
    E2 = 0.0
    d2 = lambda g: D(lambda y: D(f[g], y), rr)
    if "u" in su.mom:
        S2 = S2 + D(f["u"], rr) ** 2
        E2 = E2 + d2("u") ** 2
        src = (1 - f["u"](rr) ** 2) if su.sink else su.G
        L["u"] = div(lambda y: y**m * (mu(y) + mut(y)) * D(f["u"], y), rr) + src - conv("u")
    if "w" in su.mom:
        S2 = S2 + (D(f["w"], rr) - f["w"](rr) / rr) ** 2
        E2 = E2 + d2("w") ** 2
        src = su.G if su.mom == ("w",) else su.Gw
        L["w"] = D(lambda y: y**2 * (mu(y) + mut(y)) * y * D(lambda z: f["w"](z) / z, y), rr) / rr + src
    if su.comp:
        L["th"] = (div(lambda y: y**m * (mu(y) / su.comp["Pr"] + mut(y) / 0.9) * D(f["th"], y), rr)
                   + 0.4 * su.comp["M"] ** 2 * (mu(rr) + mut(rr)) * D(f["u"], rr) ** 2)
    k, e, R, muv, mt = f["k"](rr), f["p"](rr), rho(rr), mu(rr), mut(rr)
    Re_t = R * k**2 / (muv * e)
    P = mt * S2
    Dk = 2 * muv * D(f["q"], rr) ** 2
    Ee = 2 * muv * mt / R * E2
    f2 = 1 - 0.3 * np.exp(-Re_t**2)
    L["k"] = div(lambda y: y**m * (mu(y) + mut(y) / 1.0) * D(f["k"], y), rr) + P - R * e - Dk - conv("k")
    L["p"] = (div(lambda y: y**m * (mu(y) + mut(y) / 1.3) * D(f["p"], y), rr) + 1.44 * P * e / k
              - 1.92 * f2 * R * e**2 / k + Ee - conv("p"))
    if su.sink:
        u = f["u"](rr)
        L["k"] = L["k"] - 2 * u * (k - b1d_ke.SINK_K_FLOOR)
        L["p"] = L["p"] - 4 * u * e + 2 * u * 0.09 * k * b1d.SINK_OMEGA_FLOOR
    return L


def run(su, f, n):
    P = b1d.Problem(su, "ke", n)
    x = P.x
    exact = {v: f[v](x) for v in P.names}
    xs = x.copy()                              # the difference stencils must not touch a wall
    for e, i in ((0, 0), (1, -1)):
        if su.bc[e] == "wall":
            xs[i] = x[i] + (0.01 if e == 0 else -0.01)
    with np.errstate(all="ignore"):
        L = operator(su, f, xs)
    Q = np.zeros((P.n, P.nv))
    for j, v in enumerate(P.names):
        Q[:, j] = -L[v]
    for e, i in ((0, 0), (1, -1)):
        kind = su.bc[e]
        for j, v in enumerate(P.names):
            if (v in ("k", "p") and kind == "wall") or (v == "th" and kind == "wall"):
                Q[i, j] = exact[v][i] - (1.0 if v == "th" else 0.0)
            elif v == "u" and kind in ("wall", "fixed"):
                Q[i, j] = exact[v][i] - su.ubc[e]
            elif v == "w" and (kind == "wall" or x[i] == 0):
                Q[i, j] = exact[v][i]
    F = {v: exact[v].copy() for v in P.names}
    for v in ("k", "p"):
        for e, i in ((0, 0), (1, -1)):
            if su.bc[e] == "wall":
                F[v][i] = 0.0
    g = {}
    with np.errstate(all="ignore"):
        ok, _ = P.newton(F, g, tol=1e-9, cfl=1e8, source=Q, maxit=80)
    return ok, {v: float(np.max(np.abs(F[v] - exact[v])) / (np.max(np.abs(exact[v])) or 1.0)) for v in P.names}


def cases():
    S = b1d.Setup
    nu, ut = 0.01, (3.0, 3.0)
    for level, amp in (("low", 0.3), ("high", 2.0)):
        yield f"planar {level}", S(0, 1, ("wall", "wall"), nu, ut, 1.0, ubc=(0.3, 0.9), G=1.0), "walls", amp
        yield f"annulus {level}", S(1, 2, ("wall", "wall"), nu, ut, 0.5, m=1, G=1.0), "walls", amp
        yield f"pipe axis {level}", S(0, 1, ("sym", "wall"), nu, ut, 1.0, m=1, G=1.0), "pipe", amp
        yield f"azimuthal {level}", S(1, 2, ("wall", "wall"), nu, ut, 0.5, m=1, mom=("w",), G=0.5), "walls", amp
        yield f"swirling pipe {level}", S(0, 1, ("sym", "wall"), nu, ut, 1.0, m=1, mom=("u", "w"), G=1.0), "pipe", amp
    yield "couette centre", S(0, 1, ("wall", "fixed"), nu, ut, 1.0, ubc=(0.0, 1.0)), "couette", 0.3
    yield "transpiration", S(0, 1, ("wall", "wall"), nu, ut, 1.0, G=1.0, V=0.05), "walls", 0.3
    yield ("compressible planar", S(0, 1, ("wall", "wall"), nu, ut, 1.0, G=1.0, comp=dict(M=2.0, Pr=0.72, p=1.1)),
           "walls", 0.3)
    yield ("compressible cylindrical", S(1, 2, ("wall", "wall"), nu, ut, 0.5, m=1, G=1.0,
                                         comp=dict(M=2.0, Pr=0.71, p=1.1)), "walls", 0.3)
    yield "similarity (sink)", S(0, 1, ("wall", "wall"), nu, ut, 1.0, G=0.0, sink=True), "walls", 0.3


def main():
    ns = (100, 200, 400, 800)
    print("Launder-Sharma manufactured solutions: max error / max field, units of 1e-4, at n = 100 200 400 800; "
          "order 400->800" + tag())
    bad = 0
    for name, su, kind, amp in cases():
        f = fields(kind, su.x0, su.x1, amp)
        res = [run(su, f, n) for n in ns]
        conv = all(r[0] for r in res)
        for v in res[0][1]:
            e = [r[1][v] for r in res]
            order = math.log2(e[2] / e[3])
            passed = conv and e[3] < 1e-3 and order >= 1.8
            bad += not passed
            print(f"{name:26s} {v:3s} " + " ".join(f"{x / 1e-4:9.3f}" for x in e)
                  + f"  order {order:5.2f} {'PASS' if passed else 'FAIL'}" + ("" if conv else " (not converged)"),
                  flush=True)
    print(f"failed: {bad}")


if __name__ == "__main__":
    main()
