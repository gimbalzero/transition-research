"""R108 R1: manufactured fields on the real column layouts (hills: all 29; Coleman: case C layout). Screen-grade.

The vorticity identity T = U.grad(Omega) - nu lap(Omega) holds only for fields that satisfy the mean momentum
equation; manufactured fields do not. The exact cell integral of the manufactured residual G = U.grad(Omega)
- nu lap(Omega) - T (a body-force torque, sympy, 2-D Gauss-Legendre 20 x 20) is therefore subtracted from the
vorticity route, so that both routes estimate the same exact integral. G is always taken from the UNPERTURBED fields
(the "truth"); perturbations act only on the "data".
Fields (as torque_score/validate.py, field 1): psi = ln cosh(a eta)/a - 0.05 eta^2 (hills), exact Boussinesq stresses.
Coleman layout: psi = delta(x)[ln cosh(3 eta)/3 - 0.15 b(x)(1 - exp(-4 eta))], b = exp(-((x + 0.5)/0.7)^2),
delta = 0.08 + 0.03(x + 4), eta = y/delta (a recirculation where b ~ 1), nu = 1/80000; stresses as on the hills.
Variants: E1 exact; E2 U, V from psi + dpsi, dpsi = 0.01 sin(2 pi (x - x0)/L) sin(pi (y - y_lo)/(y_hi - y_lo)) (hills:
x0 = x_sep, L = bubble length, y_lo/y_hi = lowest first fluid point / highest column top of the case; Coleman:
x0 = -4, L = 6, y_lo = 0, y_hi = 0.3); E3 uu, vv, uv x (1 + 0.05 xi), xi ~ N(0, 1) per point (seed 108); E4 a = 8 at
s = 1 and s = 2 (E1 fields).
Frozen predictions (R108 section 4): valid check E1 <= 0.02, E2 <= 0.02, E3 >= E1 + 0.02, E4 ratio in [0.7, 1.3];
rival E (cancellation) E2 >= 0.05; truncation E4 ratio >= 2. Stop if E1 > 0.02 anywhere.
Statistic: median over cases of the per-case, per-region E_noise; Coleman: per region. E1 is judged on these medians
(R108 C3). For E1 the median error of each route against the exact cell integral of T is printed, to tell which code
an excess comes from; the one permitted fix may change only the identity code in r108/common.py (torque_score is
frozen at 0dd679c); an excess in the stress route is a null ("tool not fit"), not fixed here.
"""
import os
import sys
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as CM  # noqa: E402
import coleman_columns as CC  # noqa: E402

sys.path.insert(0, os.path.join(CM.DATA, "periodic_hills_parameterized_xiao2020"))
import read_phx  # noqa: E402

X, Y = sp.symbols("x y")
GX, GW = np.polynomial.legendre.leggauss(20)


def build(psi, nut_expr, k_expr, nu, dpsi_expr):
    U, V = sp.diff(psi, Y), -sp.diff(psi, X)
    R = -nut_expr * (sp.diff(U, Y) + sp.diff(V, X))
    N = -4 * nut_expr * sp.diff(U, X)
    T = sp.diff(N, X, Y) + sp.diff(R, Y, 2) - sp.diff(R, X, 2)
    Om = sp.diff(V, X) - sp.diff(U, Y)
    G = U * sp.diff(Om, X) + V * sp.diff(Om, Y) - nu * (sp.diff(Om, X, 2) + sp.diff(Om, Y, 2)) - T
    L = lambda e: sp.lambdify((X, Y), e, "numpy")
    d = dict(U=L(U), V=L(V), R=L(R), N=L(N), k=L(k_expr), G=L(G), T=L(T),
             Up=L(U + sp.diff(dpsi_expr, Y)), Vp=L(V - sp.diff(dpsi_expr, X)))
    return d


def cell_G(f, xa, xb, y1, y2, key="G"):
    xs = 0.5 * (xb - xa) * GX + 0.5 * (xb + xa)
    ys = 0.5 * (y2 - y1) * GX + 0.5 * (y2 + y1)
    XX, YY = np.meshgrid(xs, ys, indexing="ij")
    W = np.outer(GW, GW) * 0.25 * (xb - xa) * (y2 - y1)
    return float(np.sum(W * f[key](XX, YY)))


def columns_from(f, layout, variant, rng):
    cols = []
    for x, y in layout:
        xx = np.full_like(y, x)
        U = f["Up"](xx, y) if variant == "E2" else f["U"](xx, y)
        V = f["Vp"](xx, y) if variant == "E2" else f["V"](xx, y)
        N, R, k = f["N"](xx, y), f["R"](xx, y), f["k"](xx, y)
        uu, vv, uv = 2 * k / 3 + N / 2, 2 * k / 3 - N / 2, R
        if variant == "E3":
            uu = uu * (1 + 0.05 * rng.standard_normal(y.size))
            vv = vv * (1 + 0.05 * rng.standard_normal(y.size))
            uv = uv * (1 + 0.05 * rng.standard_normal(y.size))
        cols.append(dict(x=xx, y=y, U=U, V=V, uu=uu, vv=vv, uv=uv))
    return cols


def corrected(rows, f, P):
    for r in rows:
        xa, xb = P[r["j"]]["x"], P[r["j"] + 2]["x"]
        if np.isfinite(r["Iv"]):
            r["Iv"] = r["Iv"] - cell_G(f, xa, xb, r["y1"], r["y2"])
        r["Tex"] = cell_G(f, xa, xb, r["y1"], r["y2"], key="T")
    return rows


def route_errors(rows, reg):
    """C3 diagnostic: each route against the exact cell integral of T (which code an E1 excess comes from)."""
    ok = [r for r in rows if r["reg"] == reg and r["ok"] and np.isfinite(r["Tex"])]
    if len(ok) < 5:
        return np.nan, np.nan
    T = np.array([r["Tex"] for r in ok])
    rms = lambda z: float(np.sqrt(np.mean(z ** 2)))
    return (rms(np.array([r["Is"] for r in ok]) - T) / rms(T), rms(np.array([r["Iv"] for r in ok]) - T) / rms(T))


def hills(a, variant, s, rng):
    out = {"shear": [], "recirc": []}
    routes = {"shear": [], "recirc": []}
    for name in read_phx.cases():
        cs = read_phx.case(name)
        layout = [(float(np.atleast_1d(c["x"])[0]), np.asarray(c["y"])) for c in cs["columns"]]
        xs = np.array([q[0] for q in layout])
        y0 = np.array([q[1][0] for q in layout])
        c1, c0 = np.polyfit(xs, y0 + 0.4, 1)
        c = c0 + c1 * X + sp.Rational(1, 20) * sp.sin(2 * X)
        eta = Y - c
        psi = sp.log(sp.cosh(a * eta)) / a - sp.Rational(1, 20) * eta ** 2
        nut = sp.Rational(1, 500) * (1 + sp.Rational(3, 10) * sp.sin(sp.Rational(13, 10) * X)) * (sp.Rational(3, 10) + sp.exp(-eta ** 2 / sp.Rational(1, 5)))
        k = sp.Rational(3, 100) * (sp.Rational(3, 10) + sp.exp(-eta ** 2 / sp.Rational(3, 10)))
        ylo, yhi = float(y0.min()), float(max(q[1][-1] for q in layout))
        L = cs["x_reat"] - cs["x_sep"]
        dpsi = sp.Rational(1, 100) * sp.sin(2 * sp.pi * (X - cs["x_sep"]) / L) * sp.sin(sp.pi * (Y - ylo) / (yhi - ylo))
        f = build(psi, nut, k, sp.Rational(1, 5600), dpsi)
        P = CM.prepare(columns_from(f, layout, variant, rng), s)
        rows = corrected(CM.evaluate(P, CM.hill_cells(P, s, 0.2), 1 / 5600, s), f, P)
        for reg in out:
            st = CM.region_stats(rows, reg)
            if st is not None and np.isfinite(st["E"]):
                out[reg].append(st["E"])
                routes[reg].append(route_errors(rows, reg))
    if variant == "E1":
        for reg, v in routes.items():
            arr = np.array(v, float)
            print(f"   [C3 diagnostic a={a} {reg}: median error against exact: stress route {np.nanmedian(arr[:, 0]):.4f}, "
                  f"vorticity route {np.nanmedian(arr[:, 1]):.4f}]" if len(arr) else f"   [C3 diagnostic {reg}: no cases]")
    return {reg: (float(np.median(v)) if v else np.nan, len(v)) for reg, v in out.items()}


def coleman(variant, s, rng):
    cols, _, _ = CC.load("C")
    layout = [(float(c["x"][0]), c["y"]) for c in cols]
    dl = sp.Rational(2, 25) + sp.Rational(3, 100) * (X + 4)
    eta = Y / dl
    b = sp.exp(-((X + sp.Rational(1, 2)) / sp.Rational(7, 10)) ** 2)
    psi = dl * (sp.log(sp.cosh(3 * eta)) / 3 - sp.Rational(3, 20) * b * (1 - sp.exp(-4 * eta)))
    nut = sp.Rational(1, 500) * dl * (sp.Rational(3, 10) + sp.exp(-(eta - 1) ** 2))
    k = sp.Rational(3, 100) * (sp.Rational(3, 10) + sp.exp(-(eta - 1) ** 2 / sp.Rational(3, 10)))
    dpsi = sp.Rational(1, 100) * sp.sin(2 * sp.pi * (X + 4) / 6) * sp.sin(sp.pi * Y / sp.Rational(3, 10))
    nu = sp.Rational(1, 80000)
    f = build(psi, nut, k, nu, dpsi)
    P = CM.prepare(columns_from(f, layout, variant, rng), s)
    Om_ex = sp.lambdify((X, Y), sp.diff(-sp.diff(psi, X), X) - sp.diff(sp.diff(psi, Y), Y), "numpy")
    dd, oo = [], []
    for c in P:
        m = np.isfinite(c["Om"]) & (c["y"] <= 0.3)
        dd.append(c["Om"][m] - Om_ex(np.full(m.sum(), c["x"]), c["y"][m])); oo.append(c["Om"][m])
    om_trunc = float(np.sqrt(np.mean(np.concatenate(dd) ** 2)) / np.sqrt(np.mean(np.concatenate(oo) ** 2)))
    xcf = np.linspace(-4, 2, 3001)
    Uy0 = sp.lambdify(X, sp.diff(sp.diff(psi, Y), Y).subs(Y, 0), "numpy")
    cf = Uy0(xcf)
    d995 = sp.lambdify(X, dl, "numpy")(xcf) * np.ones_like(xcf)
    cells, _ = CM.coleman_cells(P, s, 5, xcf, cf, d995)
    rows = corrected(CM.evaluate(P, cells, 1 / 80000, s), f, P)
    out = {}
    for reg in ("upstream", "recirc", "shear", "recovery"):
        st = CM.region_stats(rows, reg)
        out[reg] = (st["E"], st["n_ok"]) if st else (np.nan, 0)
    out["_om_trunc"] = (om_trunc, 0)
    return out


def main():
    sys.path.insert(0, os.path.join(HERE, os.pardir, "sketches"))
    import cs_data as cd
    print(cd.header())
    print(f"# sympy {sp.__version__}; R108 R1: manufactured fields on the real layouts (only layouts are read)")
    rng = np.random.default_rng(108)
    res = {}
    for a in (3, 8):
        for v in ("E1", "E2", "E3"):
            res[(a, v, 1)] = hills(a, v, 1, rng)
            print(f"hills a={a} {v} s=1: " + "  ".join(f"{r}: E_noise {m:.4f} (cases {n})" for r, (m, n) in res[(a, v, 1)].items()))
    res[(8, "E1", 2)] = hills(8, "E1", 2, rng)
    print("hills a=8 E1 s=2: " + "  ".join(f"{r}: E_noise {m:.4f} (cases {n})" for r, (m, n) in res[(8, "E1", 2)].items()))
    for v in ("E1", "E2", "E3"):
        res[("C", v)] = coleman(v, 1, rng)
        print(f"Coleman-layout {v} s=1: " + "  ".join(f"{r}: E_noise {m:.4f} (cells {n})" for r, (m, n) in res[("C", v)].items() if r != "_om_trunc")
              + f"  [Omega truncation level, numerical vs exact: {res[('C', v)]['_om_trunc'][0]:.4f}]")
    e1 = [m for a in (3, 8) for m, _ in res[(a, "E1", 1)].values()] + [m for r, (m, _) in res[("C", "E1")].items() if r != "_om_trunc" and np.isfinite(m)]
    stop = any((not np.isfinite(m)) or m > 0.02 for m in e1)
    e2 = [m for a in (3, 8) for m, _ in res[(a, "E2", 1)].values()] + [m for r, (m, _) in res[("C", "E2")].items() if r != "_om_trunc" and np.isfinite(m)]
    e3ok = all(res[(a, "E3", 1)][r][0] >= res[(a, "E1", 1)][r][0] + 0.02 for a in (3, 8) for r in ("shear", "recirc"))
    ratio = [res[(8, "E1", 2)][r][0] / res[(8, "E1", 1)][r][0] for r in ("shear", "recirc")]
    print(f"E4 ratio s2/s1 (a=8): shear {ratio[0]:.2f}, recirc {ratio[1]:.2f}")
    if stop:
        cls = "STOP: E1 > 0.02 somewhere (identity code not fit; fix, freeze, send before any data run)"
    elif max(e2) >= 0.05:
        cls = "IDENTITY LIMITED BY THE PRECISION OF U (rival E): E2 >= 0.05"
    elif max(e2) <= 0.02 and e3ok and all(0.7 <= q <= 1.3 for q in ratio):
        cls = "VALID STRESS-CONSISTENCY CHECK"
    else:
        cls = "PARTIAL (see the individual predictions)"
    if any(q >= 2 for q in ratio):
        cls += "; TRUNCATION DOMINATES at s=2 (E4 ratio >= 2)"
    print(f"R1 CLASSIFICATION (screen-grade): {cls}")
    import json
    with open(os.path.join(HERE, "r1_manufactured.json"), "w") as fh:
        json.dump(dict(classification=cls, stop=bool(stop), E2_max=float(max(e2)),
                       u_limited=bool(max(e2) >= 0.05), omega_trunc=res[("C", "E1")]["_om_trunc"][0]), fh, indent=1)


if __name__ == "__main__":
    main()
