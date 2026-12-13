"""R110 Q1: the torque tool's own truncation on the standard hill's layout (Xiao alph10-9-3036 columns), stress route
against the exact cell integral of T on manufactured fields (torque_score/validate.py field 1, a = 3 and a = 8),
per region. SEMI-BLIND: R108's C3 diagnostic printed medians over all 29 layouts (0.005-0.06). Screen-grade.
T_s = max over a of rms(I_T,s - I_T,exact)/rms(I_T,exact), per region; needs >= 5 cells
(R108 route_errors, reused unchanged). Same manufactured field as R108 E1 (no dpsi: E1 does not use it).
"""
import os
import sys
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
R108 = os.path.join(HERE, os.pardir, "r108")
sys.path.insert(0, R108)
import common as CM  # noqa: E402
import r1_manufactured as R1  # noqa: E402

sys.path.insert(0, os.path.join(CM.DATA, "periodic_hills_parameterized_xiao2020"))
import read_phx  # noqa: E402

CASE = "alph10-9-3036"
X, Y = R1.X, R1.Y


def run(a):
    cs = read_phx.case(CASE)
    layout = [(float(np.atleast_1d(c["x"])[0]), np.asarray(c["y"])) for c in cs["columns"]]
    xs = np.array([q[0] for q in layout]); y0 = np.array([q[1][0] for q in layout])
    c1, c0 = np.polyfit(xs, y0 + 0.4, 1)
    c = c0 + c1 * X + sp.Rational(1, 20) * sp.sin(2 * X)
    eta = Y - c
    psi = sp.log(sp.cosh(a * eta)) / a - sp.Rational(1, 20) * eta ** 2
    nut = sp.Rational(1, 500) * (1 + sp.Rational(3, 10) * sp.sin(sp.Rational(13, 10) * X)) * (sp.Rational(3, 10) + sp.exp(-eta ** 2 / sp.Rational(1, 5)))
    k = sp.Rational(3, 100) * (sp.Rational(3, 10) + sp.exp(-eta ** 2 / sp.Rational(3, 10)))
    f = R1.build(psi, nut, k, sp.Rational(1, 5600), 0 * X)
    P = CM.prepare(R1.columns_from(f, layout, "E1", None), 1)
    rows = R1.corrected(CM.evaluate(P, CM.hill_cells(P, 1, 0.2), 1 / 5600, 1), f, P)
    out = {}
    for reg in ("shear", "recirc"):
        n = len([r for r in rows if r["reg"] == reg and r["ok"] and np.isfinite(r["Tex"])])
        out[reg] = (R1.route_errors(rows, reg)[0], n)  # R108's own C3 code; nan if fewer than 5 cells
        sub = [r for r in rows if 0.9 <= r["xc"] <= 4.1]
        out[reg + "_x1to4"] = (R1.route_errors(sub, reg)[0], len([r for r in sub if r["reg"] == reg and r["ok"]]))
    return out


def main():
    sys.path.insert(0, os.path.join(HERE, os.pardir, "sketches"))
    import cs_data as cd
    import json
    print(cd.header())
    print(f"# R110 Q1: stress-route truncation against exact on the {CASE} layout (semi-blind)")
    res = {a: run(a) for a in (3, 8)}
    Ts = {}
    for reg in ("shear", "recirc"):
        vals = [res[a][reg][0] for a in (3, 8)]
        Ts[reg] = float(np.nanmax(vals)) if np.isfinite(vals).any() else float("nan")
        sub = reg + "_x1to4"
        print(f"   [reported only, cells centred in x/H 0.9-4.1: a=3 {res[3][sub][0]:.4f} ({res[3][sub][1]}), "
              f"a=8 {res[8][sub][0]:.4f} ({res[8][sub][1]})]")
        print(f"{reg}: a=3 {res[3][reg][0]:.4f} (cells {res[3][reg][1]}), a=8 {res[8][reg][0]:.4f} (cells {res[8][reg][1]}) -> T_s {Ts[reg]:.4f}")
    json.dump(Ts, open(os.path.join(HERE, "q1_truncation.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
