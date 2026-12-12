"""Manufactured-field validation of torque_score.py (frozen before the tool is used on DNS data). Only the column
layout (x positions, y grids) of the 29 Xiao periodic-hill cases is read; every value is manufactured.

Mean flow from a stream function (continuity exact): eta = y - c(x), c = c0 + c1 x + 0.05 sin 2x (c0, c1 fitted to
first fluid points + 0.4), psi = ln cosh(a eta)/a - 0.05 eta^2, a = 3 and 8. nu_t = 0.002 (1 + 0.3 sin 1.3x)
(0.3 + exp(-eta^2/0.2)); k = 0.03 (0.3 + exp(-eta^2/0.3)); R12 = -nu_t (U_y + V_x); N_B = -4 nu_t U_x.
Cases (data field -> closure), reference E from exact analytic cell integrals on the tool's own cells and masks:
  V1  data N = N_B             -> closure: boussinesq_oracle               ; need E <= 0.05, ratio in [0.95, 1.05]
  V2  data N = N_B             -> closure: R12 x (1 + 0.2 sin(1.1x) cos(2 eta)), N_B (analytic)
                                                                            ; need |E/E_ref - 1| <= 0.10
  V3  data N = N_B + D         -> closure: N_B, R12 (analytic, exact nu_t) ; need |E/E_ref - 1| <= 0.10
      D = A_a exp(-eta^2/0.2)(1 + 0.5 sin 1.7x), A_3 = 0.03, A_8 = 0.25
  V4  data N = N_B + D         -> closure: boussinesq_oracle               ; need |E/E_ref - 1| <= 0.10
Every check in both regions with >= 5 scored cases.
Version 2 adds grade-level checks of graded() (all 29 layouts, both regions, a = 3 and 8):
  G1  V1 (exact eddy viscosity, oracle) must grade PASS;
  G2  V3 and V4 (imposed N, E_ref 0.55-0.86) must not grade PASS.
History: version 1 (validate_v1.log) passed V1-V4; graded() then used a max(20%, 0.02) resolution rule, which a
smoke run showed marks the exact V1 closure inconclusive (x-variant floor up to 0.12); graded() now uses grade agreement.
Last line: "VALIDATION: PASS" or "VALIDATION: FAIL".
"""
import os
import sys
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import torque_score as TS  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, *([os.pardir] * 5)))
sys.path.insert(0, os.path.join(ROOT, "data", "periodic_hills_parameterized_xiao2020"))
import read_phx  # noqa: E402

X, Y, C0, C1 = sp.symbols("x y c0 c1")
GX, GW = np.polynomial.legendre.leggauss(40)


def fields(a):
    c = C0 + C1 * X + sp.Rational(1, 20) * sp.sin(2 * X)
    eta = Y - c
    psi = sp.log(sp.cosh(a * eta)) / a - sp.Rational(1, 20) * eta ** 2
    U, V = sp.diff(psi, Y), -sp.diff(psi, X)
    nut = sp.Rational(1, 500) * (1 + sp.Rational(3, 10) * sp.sin(sp.Rational(13, 10) * X)) * (sp.Rational(3, 10) + sp.exp(-eta ** 2 / sp.Rational(1, 5)))
    k = sp.Rational(3, 100) * (sp.Rational(3, 10) + sp.exp(-eta ** 2 / sp.Rational(3, 10)))
    R = -nut * (sp.diff(U, Y) + sp.diff(V, X))
    NB = -4 * nut * sp.diff(U, X)
    D = (sp.Rational(3, 100) if a == 3 else sp.Rational(1, 4)) * sp.exp(-eta ** 2 / sp.Rational(1, 5)) * (1 + sp.Rational(1, 2) * sp.sin(sp.Rational(17, 10) * X))
    Rp = R * (1 + sp.Rational(1, 5) * sp.sin(sp.Rational(11, 10) * X) * sp.cos(2 * eta))
    ex = dict(U=U, V=V, k=k, R=R, NB=NB, D=D, Rp=Rp)
    for n in ("R", "Rp"):
        ex[n + "y"], ex[n + "x"] = sp.diff(ex[n], Y), sp.diff(ex[n], X)
    return {n: sp.lambdify((X, Y, C0, C1), e, "numpy") for n, e in ex.items()}


def quad(g, lo, hi):
    t = 0.5 * (hi - lo) * GX + 0.5 * (hi + lo)
    return 0.5 * (hi - lo) * np.sum(GW * g(t))


def exact_IT(f, cc, r, Nn, Rn, plusD):
    A = lambda x, y: (x, y) + cc
    N = lambda x, y: f[Nn](*A(x, y)) + (f["D"](*A(x, y)) if plusD else 0.0)
    IN = N(r["xb"], r["y2"]) - N(r["xb"], r["y1"]) - N(r["xa"], r["y2"]) + N(r["xa"], r["y1"])
    Iyy = quad(lambda x: f[Rn + "y"](*A(x, r["y2"])) - f[Rn + "y"](*A(x, r["y1"])), r["xa"], r["xb"])
    Ixx = quad(lambda y: f[Rn + "x"](*A(r["xb"], y)) - f[Rn + "x"](*A(r["xa"], y)), r["y1"], r["y2"])
    return IN + Iyy - Ixx


def run(a, case):
    f = fields(a)
    plusD = case in ("V3", "V4")
    acc = {"shear": [], "recirc": []}
    for name in read_phx.cases():
        layout = read_phx.case(name)["columns"]
        xs = np.array([float(np.atleast_1d(c["x"])[0]) for c in layout])
        y0 = np.array([c["y"][0] for c in layout])
        c1, c0 = np.polyfit(xs, y0 + 0.4, 1)
        cc = (c0, c1)
        cols = []
        for c, x in zip(layout, xs):
            y = np.asarray(c["y"])
            A = (np.full_like(y, x), y) + cc
            N = f["NB"](*A) + (f["D"](*A) if plusD else 0.0)
            kk = f["k"](*A)
            cols.append(dict(x=np.full_like(y, x), y=y, U=f["U"](*A), V=f["V"](*A), uv=f["R"](*A),
                             uu=2 * kk / 3 + N / 2, vv=2 * kk / 3 - N / 2))
        if case in ("V1", "V4"):
            clo = TS.boussinesq_oracle
        elif case == "V2":
            clo = lambda ctx: {"N": f["NB"](ctx["x"], ctx["y"], *cc), "R12": f["Rp"](ctx["x"], ctx["y"], *cc)}
        else:
            clo = lambda ctx: {"N": f["NB"](ctx["x"], ctx["y"], *cc), "R12": f["R"](ctx["x"], ctx["y"], *cc)}
        rows = TS.cells(TS.prepare(cols, clo), 1)
        ref = []
        for r in rows:
            ITd = exact_IT(f, cc, r, "NB", "R", plusD)
            if case == "V2":
                ITc = exact_IT(f, cc, r, "NB", "Rp", False)
            else:
                ITc = exact_IT(f, cc, r, "NB", "R", False)
            ref.append(dict(r, IT=ITd, ITc=ITc if np.isfinite(r["ITc"]) else np.nan))
        for reg in acc:
            s1, s2 = TS.case_stats(rows, reg), TS.case_stats(ref, reg)
            if s1 is not None and s2 is not None and np.isfinite(s1["E"]):
                acc[reg].append((s1, s2))
    ok = True
    for reg, lst in acc.items():
        E = float(np.median([p[0]["E"] for p in lst])) if lst else np.nan
        Er = float(np.median([p[1]["E"] for p in lst])) if lst else np.nan
        ratio = float(np.median([p[0]["ratio"] for p in lst])) if lst else np.nan
        checks = [len(lst) >= 5]
        if case == "V1":
            checks += [E <= 0.05, 0.95 <= ratio <= 1.05]
        else:
            checks += [abs(E / Er - 1) <= 0.10]
        print(f"a={a} {case} {reg}: scored cases {len(lst)}; E {E:.4f} ref {Er:.4f}; ratio {ratio:.4f}; checks {checks}")
        ok &= all(checks)
    return ok


def build_cases(a, plusD):
    f = fields(a)
    out = []
    for name in read_phx.cases():
        layout = read_phx.case(name)["columns"]
        xs = np.array([float(np.atleast_1d(c["x"])[0]) for c in layout])
        y0 = np.array([c["y"][0] for c in layout])
        c1, c0 = np.polyfit(xs, y0 + 0.4, 1)
        cols = []
        for c, x in zip(layout, xs):
            y = np.asarray(c["y"])
            A = (np.full_like(y, x), y, c0, c1)
            N = f["NB"](*A) + (f["D"](*A) if plusD else 0.0)
            kk = f["k"](*A)
            cols.append(dict(x=np.full_like(y, x), y=y, U=f["U"](*A), V=f["V"](*A), uv=f["R"](*A),
                             uu=2 * kk / 3 + N / 2, vv=2 * kk / 3 - N / 2))
        out.append((name, cols, (c0, c1)))
    return f, out


def grade_checks(a):
    ok = True
    f, cs = build_cases(a, False)
    v, _ = TS.graded([(n, c) for n, c, _ in cs], TS.boussinesq_oracle)
    for reg in v:
        good = v[reg]["verdict"] == "PASS"
        print(f"a={a} G1 V1 {reg}: E base/x/y {v[reg]['base']['E']:.3f}/{v[reg]['xres']['E']:.3f}/"
              f"{v[reg]['yres']['E']:.3f} grades {v[reg]['grades']} verdict {v[reg]['verdict']}; check {good}")
        ok &= good
    f, cs = build_cases(a, True)
    exact = lambda cc: (lambda ctx: {"N": f["NB"](ctx["x"], ctx["y"], *cc), "R12": f["R"](ctx["x"], ctx["y"], *cc)})
    for label, clo_of in (("V4", lambda cc: TS.boussinesq_oracle), ("V3", exact)):
        per_case = []
        for n, c, cc in cs:
            per_case.append((n, c, clo_of(cc)))
        # graded() takes one closure; for V3 the closure depends on the case, so wrap it
        if label == "V4":
            v, _ = TS.graded([(n, c) for n, c, _ in per_case], TS.boussinesq_oracle)
        else:
            lookup = {n: clo for n, _, clo in per_case}
            current = {}

            def clo(ctx):
                return current["f"](ctx)
            vals = {}
            for variant, (s, ys) in {"base": (1, 1), "xres": (2, 1), "yres": (1, 2)}.items():
                res = {"shear": [], "recirc": []}
                for n, c, _ in per_case:
                    current["f"] = lookup[n]
                    rows = TS.cells(TS.prepare(c, clo, s, ys), s)
                    for reg in res:
                        st = TS.case_stats(rows, reg)
                        if st is not None and np.isfinite(st["E"]):
                            res[reg].append(st["E"])
                vals[variant] = {r: float(np.median(e)) for r, e in res.items()}
            v = {}
            for reg in ("shear", "recirc"):
                g = [TS._grade(vals[k][reg], 0.30, 0.70) for k in ("base", "xres", "yres")]
                v[reg] = {"base": {"E": vals["base"][reg]}, "xres": {"E": vals["xres"][reg]},
                          "yres": {"E": vals["yres"][reg]}, "grades": g,
                          "verdict": g[0] if len(set(g)) == 1 else "INCONCLUSIVE (resolution)"}
        for reg in v:
            good = v[reg]["verdict"] != "PASS"
            print(f"a={a} G2 {label} {reg}: E base/x/y {v[reg]['base']['E']:.3f}/{v[reg]['xres']['E']:.3f}/"
                  f"{v[reg]['yres']['E']:.3f} grades {v[reg]['grades']} verdict {v[reg]['verdict']}; check {good}")
            ok &= good
    return ok


def main():
    print(f"# python {sys.version.split()[0]}, numpy {np.__version__}, sympy {sp.__version__}")
    print("# torque_score manufactured-field validation; only the Xiao column layout is read")
    ok = True
    for a in (3, 8):
        for case in ("V1", "V2", "V3", "V4"):
            ok &= run(a, case)
        ok &= grade_checks(a)
    print("VALIDATION: PASS" if ok else "VALIDATION: FAIL")


if __name__ == "__main__":
    main()
