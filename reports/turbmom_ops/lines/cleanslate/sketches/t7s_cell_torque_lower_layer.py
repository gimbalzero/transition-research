"""cleanslate T7s (rows A37 section 3, A19), frozen in amendment 10; re-freeze of T7r with two changes only:
(1) LOWER LAYER: cells must lie between (highest first fluid point of the nearby columns + 0.05 H) and y_top(j+1), the
    first height above column j+1's lower-half |R12| peak where |R12| < 0.1 x that peak; the keep rule becomes
    |R12(centre)| >= 0.1 x that lower-half peak. This excludes the core and the upper-wall layer.
(2) MASK for (b): corners need |U,y + V,x| >= 0.1 x |U,y + V,x| at column j+1's lower-half |R12| peak (the shear
    layer's own strain), not the column maximum.
Added, ungraded: rms(I_TB)/rms(I_T) and corr(I_TB, I_T) per region (median over cases), I_TB = I_T - I_N + I_NB.
Everything else as T7r (formation, regions by sign of U, statistics, pass/fail, resolution). Screen-grade.

Torque T = (R11 - R22),12 + R12,22 - R12,11 (= Lap psi_3 of Perot & Moin 1996, CTR SP, eq. 7), R_ij = <u_i'u_j'>.
Integrated over a rectangular cell [x_j, x_{j+2}] x [y1, y2] it needs no second derivative:
  I_N  = N(j+2,y2) - N(j+2,y1) - N(j,y2) + N(j,y1),                N = R11 - R22
  I_yy = int_{x_j}^{x_j+2} [R12,y(x,y2) - R12,y(x,y1)] dx          (trapezoid on columns j, j+1, j+2)
  I_xx = int_{y1}^{y2} [R12,x(x_{j+2},y) - R12,x(x_j,y)] dy        (R12,x centred with columns j-s, j+s)
  I_T  = I_N + I_yy - I_xx
Scalar eddy viscosity on the same mean field (A19), nu_t from the data's own R12 and strain at each corner:
  nu_t = -R12/(U,y + V,x), N_B = -4 nu_t U,x, I_NB = corner sum of N_B; the cell torque it implies differs from the
  data's only by I_NB - I_N (R12 is the data's by construction).
Data: data/periodic_hills_parameterized_xiao2020, 29 cases, 21 columns over the main bubble. Cells: x-edges at
columns j and j+2 (j = 2..16), height 0.2 H, stacked from (highest first fluid point of columns j-2..j+4) + 0.05 H.
Kept if |R12| at the cell centre (column j+1) >= 0.1 max|R12| of that column. Region by the centre's U:
recirculation (U < 0), separated shear layer (U >= 0). Recovery: not covered by these columns (graded "not covered").
Per case and region (>= 5 cells): F_N = rms I_N / rms I_yy, F_x = rms I_xx / rms I_yy; E = rms(I_NB - I_N)/rms I_T over
cells whose four corners have |U,y + V,x| >= 0.1 max of column j+1 (y above first fluid point + 0.05).
(a) pass: median F_N <= 0.10 and median F_x <= 0.10; fail: median F_N >= 0.30.
(b) pass: median E <= 0.30; fail: median E >= 0.70.
Resolution: (x) R12,x, U,x, V,x with columns j+-2 instead of j+-1; (y) every other y point for y-derivatives and
integrals. A median moving by more than max(20% of itself, 0.02 absolute) under either -> that sub-test and region
inconclusive. Pointwise forms are not
graded.
"""
import os
import sys
import numpy as np
import cs_data as cd

sys.path.insert(0, os.path.join(cd.D, "periodic_hills_parameterized_xiao2020"))
import read_phx  # noqa: E402

H_CELL = 0.2


def xof(c):
    return float(np.atleast_1d(c["x"])[0])


def prep(cols, ystep):
    out = []
    for c in cols:
        y = c["y"][::ystep]
        d = {f: c[f][::ystep] for f in ("U", "V", "uu", "vv", "uv")}
        d["y"], d["x"] = y, xof(c)
        d["uv_y"] = np.gradient(d["uv"], y)
        d["U_y"] = np.gradient(d["U"], y)
        d["N"] = d["uu"] - d["vv"]
        out.append(d)
    return out


def v(c, f, y):
    return np.interp(y, c["y"], c[f], left=np.nan, right=np.nan)


def dx(P, j, f, y, s):
    return (v(P[j + s], f, y) - v(P[j - s], f, y)) / (P[j + s]["x"] - P[j - s]["x"])


def cells(P, s, dy_int):
    rows = []
    for j in range(2, 17):
        if j - s < 0 or j + 2 + s > 20:
            continue
        lo = max(P[i]["y"][0] for i in range(max(j - 2, 0), min(j + 5, 21))) + 0.05
        c = P[j + 1]
        yc_ = c["y"]
        low = (yc_ >= yc_[0] + 0.05) & (yc_ <= yc_[0] + 0.5 * (yc_[-1] - yc_[0]))
        ip = np.where(low)[0][np.argmax(np.abs(c["uv"][low]))]
        uvmax = abs(c["uv"][ip])
        above = np.where((np.arange(len(yc_)) > ip) & (np.abs(c["uv"]) < 0.1 * uvmax))[0]
        top = yc_[above[0]] if len(above) else yc_[-1]
        shmax = abs(c["U_y"][ip] + dx(P, j + 1, "V", np.array([yc_[ip]]), s)[0])
        y1 = lo
        while y1 + H_CELL <= top:
            y2 = y1 + H_CELL
            ym = 0.5 * (y1 + y2)
            if abs(v(c, "uv", ym)) >= 0.1 * uvmax:
                xs = [P[j]["x"], P[j + 1]["x"], P[j + 2]["x"]]
                g2 = [v(P[i], "uv_y", y2) - v(P[i], "uv_y", y1) for i in (j, j + 1, j + 2)]
                Iyy = np.trapezoid(g2, xs)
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
                        nut = -v(P[jj], "uv", yc) / sh
                        NB[(jj, yc)] = -4 * nut * dx(P, jj, "U", yc, s)
                INB = NB[(j + 2, y2)] - NB[(j + 2, y1)] - NB[(j, y2)] + NB[(j, y1)]
                reg = "recirc" if v(c, "U", ym) < 0 else "shear"
                if np.all(np.isfinite([IN, Iyy, Ixx])):
                    rows.append((reg, IN, Iyy, Ixx, IT, INB if valid and np.isfinite(INB) else np.nan))
            y1 = y2
    return rows


def stats(rows, reg):
    r = [x for x in rows if x[0] == reg]
    if len(r) < 5:
        return None
    a = np.array([x[1:] for x in r], dtype=float)
    rms = lambda z: float(np.sqrt(np.nanmean(z ** 2)))
    IN, Iyy, Ixx, IT, INB = a.T
    m = np.isfinite(INB)
    E = rms(INB[m] - IN[m]) / rms(IT[m]) if m.sum() >= 5 else np.nan
    ITB = IT - IN + INB
    ratio = rms(ITB[m]) / rms(IT[m]) if m.sum() >= 5 else np.nan
    corr = float(np.corrcoef(ITB[m], IT[m])[0, 1]) if m.sum() >= 5 else np.nan
    return rms(IN) / rms(Iyy), rms(Ixx) / rms(Iyy), E, len(r), int(m.sum()), ratio, corr


def run(s, ystep):
    out = {"shear": [], "recirc": []}
    per = []
    for name in read_phx.cases():
        cols = read_phx.case(name)["columns"]
        P = prep(cols, ystep)
        dyi = float(np.median(np.diff(P[10]["y"])))
        rows = cells(P, s, dyi)
        line = [name]
        for reg in out:
            st = stats(rows, reg)
            if st is not None:
                out[reg].append(st)
                line.append(f"{reg}: F_N={st[0]:.3f} F_x={st[1]:.3f} E={st[2]:.3f} (cells {st[3]}, valid-B {st[4]})")
            else:
                line.append(f"{reg}: < 5 cells")
        per.append("  ".join(line))
    med = {}
    for reg, lst in out.items():
        a = np.array([x[:3] for x in lst], dtype=float)
        r6 = np.array([x[5:7] for x in lst], dtype=float)
        med[reg] = (np.nanmedian(a[:, 0]), np.nanmedian(a[:, 1]), np.nanmedian(a[:, 2]), len(lst),
                    int(np.isfinite(a[:, 2]).sum()), np.nanmedian(r6[:, 0]), np.nanmedian(r6[:, 1]))
    return med, per


def main():
    print(cd.header())
    print("# T7s: cell-integrated torque (lower layer) and the scalar-eddy-viscosity N in 29 periodic-hill bubbles (A37, A19)")
    base, per = run(1, 1)
    for p in per:
        print(p)
    xres, _ = run(2, 1)
    yres, _ = run(1, 2)
    print()
    for reg in ("shear", "recirc"):
        b, X, Y = base[reg], xres[reg], yres[reg]
        dch = [max(abs(X[i] - b[i]), abs(Y[i] - b[i])) for i in range(3)]
        ch = [d / abs(b[i]) for i, d in enumerate(dch)]
        unres = [d > max(0.2 * abs(b[i]), 0.02) for i, d in enumerate(dch)]
        print(f"{reg}: ungraded torque comparison (cases with >= 5 valid cells: {b[4]}): median rms(I_TB)/rms(I_T) "
              f"{b[5]:.3f}, median corr(I_TB, I_T) {b[6]:.3f}")
        print(f"{reg}: cases {b[3]}; median F_N={b[0]:.3f} F_x={b[1]:.3f} E={b[2]:.3f}; x-res {X[0]:.3f} {X[1]:.3f} "
              f"{X[2]:.3f}; y-res {Y[0]:.3f} {Y[1]:.3f} {Y[2]:.3f}; max change {100*ch[0]:.1f}% {100*ch[1]:.1f}% "
              f"{100*ch[2]:.1f}%")
        if unres[0] or unres[1]:
            va = "INCONCLUSIVE (resolution)"
        else:
            va = "PASS" if (b[0] <= 0.10 and b[1] <= 0.10) else ("FAIL" if b[0] >= 0.30 else "PARTIAL")
        if not np.isfinite(b[2]) or b[4] < 5:
            vb = "NOT EVALUATED (fewer than 5 cases with >= 5 valid cells)"
        elif unres[2]:
            vb = "INCONCLUSIVE (resolution)"
        else:
            vb = "PASS" if b[2] <= 0.30 else ("FAIL" if b[2] >= 0.70 else "PARTIAL")
        print(f"VERDICT T7s(a) thin-layer torque, {reg} (screen-grade): {va}")
        print(f"VERDICT T7s(b) scalar-eddy-viscosity N, {reg} (screen-grade): {vb}")
    print("VERDICT T7s recovery region: NOT COVERED (no committed columns downstream of reattachment at this spacing)")


if __name__ == "__main__":
    main()
