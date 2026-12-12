"""cleanslate T7u (rows A37 section 3, A19), frozen in amendment 11. SEMI-BLIND: the data layout, the mean-velocity
structure (struct_t7u_mean.log) and the T7r recirculation statistic were seen before this freeze. Screen-grade.

Torque T = (R11 - R22),12 + R12,22 - R12,11 (= Lap psi_3, PerotMoin1996 eq. 7), R_ij = <u_i'u_j'>. Cell integrals
over [x_j, x_{j+2}] x [y1, y2] need first derivatives only:
  I_N  = N(j+2,y2) - N(j+2,y1) - N(j,y2) + N(j,y1),  N = R11 - R22
  I_yy = int [R12,y(x,y2) - R12,y(x,y1)] dx   (Simpson on the non-uniform columns j, j+1, j+2; R12,y by np.gradient)
  I_xx = int [R12,x(x_{j+2},y) - R12,x(x_j,y)] dy   (R12,x three-point non-uniform from columns j-s, j, j+s; s = 1)
  I_T  = I_N + I_yy - I_xx
Scalar eddy viscosity on the same mean field at each corner: nu_t = -R12/(U,y + V,x), N_B = -4 nu_t U,x, I_NB its
corner sum; I_TB = I_T - I_N + I_NB.
REGION (mean velocity and geometry only): lower layer of column j+1 = from its first fluid point + 0.05 H to y_Um, the
height of the maximum of U over [first fluid point + 0.05, first fluid point + half the column height]. Cells 0.2 H
tall stacked from (highest first fluid point of columns j-2..j+4) + 0.05 H while y2 <= y_Um. Every such cell kept.
Split by U at the cell centre: recirculation (U < 0), separated shear layer (U >= 0). Recovery: not covered.
MASK for (b): all four corners |U,y + V,x| >= 0.1 x max |U,y + V,x| over column j+1's lower layer.
Per case and region (>= 5 cells; (b) needs >= 5 valid cells): F_N = rms I_N/rms I_yy, F_x = rms I_xx/rms I_yy,
E = rms(I_NB - I_N)/rms I_T; ungraded: rms I_TB/rms I_T, corr(I_TB, I_T). Medians over cases.
(a) pass: median F_N <= 0.10 and F_x <= 0.10; fail: median F_N >= 0.30.
(b) pass: median E <= 0.30; fail: median E >= 0.70; not evaluated if < 5 cases have >= 5 valid cells.
Resolution: (x) s = 2; (y) every other y point. A median moving by > max(20% of itself, 0.02) -> inconclusive.
Precondition: t7u_synthetic_check.log must end in "SYNTHETIC CHECK: PASS"; otherwise this test is not run.
"""
import os
import sys
import numpy as np

H_CELL = 0.2


def xof(c):
    return float(np.atleast_1d(c["x"])[0])


def prep(cols, ystep):
    out = []
    for c in cols:
        y = np.asarray(c["y"])[::ystep]
        d = {f: np.asarray(c[f])[::ystep] for f in ("U", "V", "uu", "vv", "uv")}
        d["y"], d["x"] = y, xof(c)
        d["uv_y"] = np.gradient(d["uv"], y)
        d["U_y"] = np.gradient(d["U"], y)
        d["N"] = d["uu"] - d["vv"]
        out.append(d)
    return out


def v(c, f, y):
    return np.interp(y, c["y"], c[f], left=np.nan, right=np.nan)


def dx(P, j, f, y, s):
    """Three-point first derivative at column j from columns j-s, j, j+s (non-uniform spacing)."""
    x0, x1, x2 = P[j - s]["x"], P[j]["x"], P[j + s]["x"]
    h0, h1 = x1 - x0, x2 - x1
    return (-h1 / (h0 * (h0 + h1)) * v(P[j - s], f, y) + (h1 - h0) / (h0 * h1) * v(P[j], f, y)
            + h0 / (h1 * (h0 + h1)) * v(P[j + s], f, y))


def simpson3(g, xs):
    h0, h1 = xs[1] - xs[0], xs[2] - xs[1]
    return (h0 + h1) / 6 * ((2 - h1 / h0) * g[0] + (h0 + h1) ** 2 / (h0 * h1) * g[1] + (2 - h0 / h1) * g[2])


def lower_layer(P, j, s):
    c = P[j]
    y = c["y"]
    low = (y >= y[0] + 0.05) & (y <= y[0] + 0.5 * (y[-1] - y[0]))
    i = np.where(low)[0][np.argmax(c["U"][low])]
    L = low & (y <= y[i])
    sh = c["U_y"][L] + dx(P, j, "V", y[L], s)
    return y[i], float(np.nanmax(np.abs(sh)))


def cells(P, s, dy_int):
    rows = []
    for j in range(2, 17):
        if j - s < 0 or j + 2 + s > 20:
            continue
        lo = max(P[i]["y"][0] for i in range(max(j - 2, 0), min(j + 5, 21))) + 0.05
        yUm, shmax = lower_layer(P, j + 1, s)
        c = P[j + 1]
        y1 = lo
        while y1 + H_CELL <= yUm:
            y2 = y1 + H_CELL
            ym = 0.5 * (y1 + y2)
            xs = [P[j]["x"], P[j + 1]["x"], P[j + 2]["x"]]
            g2 = [v(P[i], "uv_y", y2) - v(P[i], "uv_y", y1) for i in (j, j + 1, j + 2)]
            Iyy = simpson3(g2, xs)
            yy = np.arange(y1, y2 + 1e-12, dy_int)
            Ixx = np.trapezoid(dx(P, j + 2, "uv", yy, s) - dx(P, j, "uv", yy, s), yy)
            IN = v(P[j + 2], "N", y2) - v(P[j + 2], "N", y1) - v(P[j], "N", y2) + v(P[j], "N", y1)
            IT = IN + Iyy - Ixx
            NB, valid = {}, True
            for jj in (j, j + 2):
                for yc in (y1, y2):
                    sh = v(P[jj], "U_y", yc) + dx(P, jj, "V", yc, s)
                    if not np.isfinite(sh) or abs(sh) < 0.1 * shmax:
                        valid = False
                    NB[(jj, yc)] = -4 * (-v(P[jj], "uv", yc) / sh) * dx(P, jj, "U", yc, s)
            INB = NB[(j + 2, y2)] - NB[(j + 2, y1)] - NB[(j, y2)] + NB[(j, y1)]
            reg = "recirc" if v(c, "U", ym) < 0 else "shear"
            if np.all(np.isfinite([IN, Iyy, Ixx])):
                rows.append(dict(reg=reg, IN=IN, Iyy=Iyy, Ixx=Ixx, IT=IT,
                                 INB=INB if valid and np.isfinite(INB) else np.nan,
                                 j=j, y1=y1, y2=y2, xa=P[j]["x"], xb=P[j + 2]["x"]))
            y1 = y2
    return rows


def stats(rows, reg):
    r = [x for x in rows if x["reg"] == reg]
    if len(r) < 5:
        return None
    g = lambda k: np.array([x[k] for x in r], dtype=float)
    IN, Iyy, Ixx, IT, INB = g("IN"), g("Iyy"), g("Ixx"), g("IT"), g("INB")
    rms = lambda z: float(np.sqrt(np.mean(z ** 2)))
    m = np.isfinite(INB)
    if m.sum() >= 5:
        ITB = IT - IN + INB
        E = rms(INB[m] - IN[m]) / rms(IT[m])
        ratio = rms(ITB[m]) / rms(IT[m])
        corr = float(np.corrcoef(ITB[m], IT[m])[0, 1])
    else:
        E = ratio = corr = np.nan
    return dict(F_N=rms(IN) / rms(Iyy), F_x=rms(Ixx) / rms(Iyy), E=E, ratio=ratio, corr=corr, n=len(r), nB=int(m.sum()))


def run(cases, s, ystep):
    out = {"shear": [], "recirc": []}
    per = []
    for name, cols in cases:
        P = prep(cols, ystep)
        dyi = float(np.median(np.diff(P[10]["y"])))
        rows = cells(P, s, dyi)
        line = [name]
        for reg in out:
            st = stats(rows, reg)
            if st is None:
                line.append(f"{reg}: < 5 cells")
                continue
            out[reg].append(st)
            line.append(f"{reg}: F_N={st['F_N']:.3f} F_x={st['F_x']:.3f} E={st['E']:.3f} (cells {st['n']}, valid-B {st['nB']})")
        per.append("  ".join(line))
    med = {}
    for reg, lst in out.items():
        a = {k: np.array([x[k] for x in lst], dtype=float) for k in ("F_N", "F_x", "E", "ratio", "corr")}
        nB = int(sum(np.isfinite(a["E"])))
        med[reg] = {k: (float(np.nanmedian(a[k])) if np.isfinite(a[k]).any() else np.nan) for k in a}
        med[reg].update(cases=len(lst), casesB=nB)
    return med, per


def grade(base, xres, yres):
    lines = []
    for reg in ("shear", "recirc"):
        b, X, Y = base[reg], xres[reg], yres[reg]
        un = {}
        for k in ("F_N", "F_x", "E"):
            d = max(abs(X[k] - b[k]), abs(Y[k] - b[k]))
            un[k] = (not np.isfinite(d)) or d > max(0.2 * abs(b[k]), 0.02)
        lines.append(f"{reg}: cases {b['cases']} (with >= 5 valid-B cells: {b['casesB']}); median F_N={b['F_N']:.3f} "
                     f"F_x={b['F_x']:.3f} E={b['E']:.3f}; x-res {X['F_N']:.3f} {X['F_x']:.3f} {X['E']:.3f}; "
                     f"y-res {Y['F_N']:.3f} {Y['F_x']:.3f} {Y['E']:.3f}")
        lines.append(f"{reg}: UNGRADED torque comparison: median rms(I_TB)/rms(I_T) {b['ratio']:.3f}, "
                     f"median corr(I_TB, I_T) {b['corr']:.3f}")
        if un["F_N"] or un["F_x"]:
            va = "INCONCLUSIVE (resolution)"
        else:
            va = "PASS" if (b["F_N"] <= 0.10 and b["F_x"] <= 0.10) else ("FAIL" if b["F_N"] >= 0.30 else "PARTIAL")
        if b["casesB"] < 5:
            vb = "NOT EVALUATED (fewer than 5 cases with >= 5 valid cells)"
        elif un["E"]:
            vb = "INCONCLUSIVE (resolution)"
        else:
            vb = "PASS" if b["E"] <= 0.30 else ("FAIL" if b["E"] >= 0.70 else "PARTIAL")
        lines.append(f"VERDICT T7u(a) thin-layer torque, {reg} (screen-grade, semi-blind): {va}")
        lines.append(f"VERDICT T7u(b) scalar-eddy-viscosity torque, {reg} (screen-grade, semi-blind): {vb}")
    lines.append("VERDICT T7u recovery region: NOT COVERED")
    return lines


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, here)
    import cs_data as cd
    syn = open(os.path.join(here, "t7u_synthetic_check.log")).read().strip().splitlines()[-1]
    if syn != "SYNTHETIC CHECK: PASS":
        print("synthetic check not passed; T7u not run")
        return
    sys.path.insert(0, os.path.join(cd.D, "periodic_hills_parameterized_xiao2020"))
    import read_phx
    print(cd.header())
    print("# T7u: cell-integrated torque, lower layer by mean velocity, 29 periodic-hill bubbles (A37, A19); semi-blind")
    cases = [(n, read_phx.case(n)["columns"]) for n in read_phx.cases()]
    base, per = run(cases, 1, 1)
    for p in per:
        print(p)
    xres, _ = run(cases, 2, 1)
    yres, _ = run(cases, 1, 2)
    print()
    for line in grade(base, xres, yres):
        print(line)


if __name__ == "__main__":
    main()
