"""cleanslate T12 (row A21, the thin-layer approximation), frozen in amendment 23. Screen-grade. Blind to values
(only the layout of the Coleman columns was looked at: 121 stations, Delta x ~ 0.05 Y, shared y grid, P present in
cases B and C).

Equation: steady 2-D mean x-momentum, U U_x + V U_y = -P_x + d_y(nu U_y - R12) - d_x R11 + nu U_xx (R_ij = <u_i'u_j'>,
P the mean kinematic pressure). The thin-layer form keeps U U_x + V U_y = -dP_e/dx + d_y(nu U_y - R12); it drops
(i) d_x R11 and (ii) the across-layer change of the pressure gradient, P_x(y) - P_x(edge) (which the y-momentum
equation ties to R22 and the curvature of the streamlines); nu U_xx is reported, ungraded.
Per station, over the layer 0 < y <= delta_99.5(x) (surface file):
  F1 = rms(d_x R11) / rms(d_y(nu U_y - R12)),   F2 = rms(P_x(y) - P_x(delta)) / rms(d_y(nu U_y - R12)).
Data: data/separation_bubble_coleman2018 (flat plate, suction/blowing on the top boundary; no wall curvature or
slope enters), cases B and C graded (P present); case A reported for F1 only (no P), ungraded.
Regions per case from the surface C_f: upstream (x < first downward zero of C_f), bubble (to the last upward zero),
recovery (after it). Stations 2..118 (x-derivatives need +-2 for the resolution variant).
Grade per region and case on the medians over stations: PASS if F1 <= 0.10 and F2 <= 0.10; FAIL if F1 >= 0.30 or
F2 >= 0.30; else PARTIAL; NEAR if a median is within 8% of a line. Base, x-variant (stations +-2) and y-variant
(every other y point) must agree, else INCONCLUSIVE (resolution); shared NEAR -> INCONCLUSIVE (near a line).
Region verdict: both cases' grades; the weaker if they differ.
Precondition: t12_synthetic_check.log ends in "SYNTHETIC CHECK: PASS".
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def d1(f0, f1, f2, x0, x1, x2):
    h0, h1 = x1 - x0, x2 - x1
    return -h1 / (h0 * (h0 + h1)) * f0 + (h1 - h0) / (h0 * h1) * f1 + h0 / (h1 * (h0 + h1)) * f2


def d2(f0, f1, f2, x0, x1, x2):
    h0, h1 = x1 - x0, x2 - x1
    return 2 * (f0 / (h0 * (h0 + h1)) - f1 / (h0 * h1) + f2 / (h1 * (h0 + h1)))


def station_stats(S, i, s, ystep, nu, delta):
    """S: list of station dicts with x (float), y, U, uu, uv, P arrays on a shared y grid."""
    a, b, c = S[i - s], S[i], S[i + s]
    y = b["y"][::ystep]
    sl = lambda q, f: q[f][::ystep]
    uu_x = d1(sl(a, "uu"), sl(b, "uu"), sl(c, "uu"), a["x"], b["x"], c["x"])
    P_x = d1(sl(a, "P"), sl(b, "P"), sl(c, "P"), a["x"], b["x"], c["x"]) if b["P"] is not None else None
    U_xx = d2(sl(a, "U"), sl(b, "U"), sl(c, "U"), a["x"], b["x"], c["x"])
    tau = nu * np.gradient(sl(b, "U"), y) - sl(b, "uv")
    den = np.gradient(tau, y)
    lay = (y > 0) & (y <= delta)
    lay[0] = False
    rms = lambda z: float(np.sqrt(np.mean(z[lay] ** 2)))
    F1 = rms(uu_x) / rms(den)
    F2 = np.nan
    if P_x is not None and np.isfinite(P_x).all():
        Pe = np.interp(delta, y, P_x)
        F2 = rms(P_x - Pe) / rms(den)
    F3 = rms(nu * U_xx) / rms(den)
    return F1, F2, F3


def regions(xs, xcf, cf):
    s = np.sign(cf)
    down = np.where((s[:-1] > 0) & (s[1:] <= 0))[0]
    up = np.where((s[:-1] < 0) & (s[1:] >= 0))[0]
    xsep, xre = xcf[down[0]], xcf[up[-1]]
    return xsep, xre, np.where(xs < xsep, "upstream", np.where(xs <= xre, "bubble", "recovery"))


def case_medians(S, nu, xcf, cf, d995, s, ystep):
    xs = np.array([q["x"] for q in S])
    xsep, xre, reg = regions(xs, xcf, cf)
    out = {r: [] for r in ("upstream", "bubble", "recovery")}
    for i in range(2, len(S) - 2):
        delta = float(np.interp(xs[i], xcf, d995))
        out[reg[i]].append(station_stats(S, i, s, ystep, nu, delta))
    med = {r: tuple(np.nanmedian(np.array(v), axis=0)) if v else (np.nan,) * 3 for r, v in out.items()}
    return med, {r: len(v) for r, v in out.items()}, (xsep, xre)


def grade1(m):
    F1, F2 = m[0], m[1]
    vals = [F1] + ([F2] if np.isfinite(F2) else [])
    if any(abs(v - L) <= 0.08 * L for v in vals for L in (0.10, 0.30)):
        return "NEAR"
    if any(v >= 0.30 for v in vals):
        return "FAIL"
    return "PASS" if all(v <= 0.10 for v in vals) else "PARTIAL"


def grade(gs):
    if len(set(gs)) > 1:
        return "INCONCLUSIVE (resolution)"
    return "INCONCLUSIVE (near a line)" if gs[0] == "NEAR" else gs[0]


ORDER = ["PASS", "PARTIAL", "INCONCLUSIVE (near a line)", "INCONCLUSIVE (resolution)", "FAIL"]


def main():
    sys.path.insert(0, HERE)
    import cs_data as cd
    syn = open(os.path.join(HERE, "t12_synthetic_check.log")).read().strip().splitlines()[-1]
    if syn != "SYNTHETIC CHECK: PASS":
        print("synthetic check not passed; T12 not run")
        return
    sys.path.insert(0, os.path.join(cd.D, "separation_bubble_coleman2018"))
    import read_crs
    print(cd.header())
    print("# T12: is the thin-layer x-momentum balance valid upstream of, inside and after a separation bubble? (A21)")
    verdicts = {}
    for case in ("A", "B", "C"):
        cols = read_crs.columns(case)
        S = []
        for k in sorted(cols):
            q = cols[k]
            P = None if np.isnan(q["P"]).all() else q["P"]
            S.append(dict(x=float(np.atleast_1d(q["x"])[0]), y=q["y"], U=q["U"], uu=q["uu"], uv=q["uv"], P=P))
        sf = read_crs.surface(case)
        nu = read_crs.nu(case)
        res = {key: case_medians(S, nu, sf["x"], sf["Cf"], sf["d995"], s, ys)
               for key, (s, ys) in {"base": (1, 1), "x": (2, 1), "y": (1, 2)}.items()}
        xsep, xre = res["base"][2]
        print(f"case {case}: x_sep {xsep:.3f}, x_reat {xre:.3f}; stations per region {res['base'][1]}")
        for r in ("upstream", "bubble", "recovery"):
            b, X, Y = res["base"][0][r], res["x"][0][r], res["y"][0][r]
            g = grade([grade1(b), grade1(X), grade1(Y)])
            print(f"  {r:9s}: median F1 {b[0]:.3f} (x {X[0]:.3f}, y {Y[0]:.3f})  F2 {b[1]:.3f} (x {X[1]:.3f}, y {Y[1]:.3f})"
                  f"  ungraded nu U_xx ratio {b[2]:.4f}  -> {g}" + ("" if case != "A" else "  (ungraded: no P)"))
            if case != "A":
                verdicts.setdefault(r, []).append(g)
    for r, gs in verdicts.items():
        v = max(gs, key=ORDER.index)
        print(f"VERDICT T12 {r} (screen-grade): {v}  (cases B, C: {gs})")


if __name__ == "__main__":
    main()
