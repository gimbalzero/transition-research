"""WITHDRAWN 2026-12-12 before it was run; replaced by t7r_cell_torque_hills.py (amendment 8).

cleanslate T7 (rows A37 section 3, A19), frozen in amendment 7. Screen-grade.

Data: data/periodic_hills_parameterized_xiao2020 (29 DNS, Re_H 5600; 21 vertical columns per case at x_sep + k L/20
across the main bubble as defined by its README; shared Cartesian y grid). For each case, columns k = 2..18:
x-derivatives by three-point non-uniform differences with neighbours k-1, k+1 (each interpolated linearly onto the
column's own y points); y-derivatives by centred differences on the column grid.
Region: y >= y_first + 0.05 (H units; immersed boundary) and |uv| >= 0.1 max|uv| of the column.
  T_tau_yy = d_yy uv, T_tau_xx = d_xx uv, T_N = d_xy (uu - vv)   (tau_ij = <u_i'u_j'>)
(a) thin-layer torque in the bubble:  F_N = rms(T_N)/rms(T_tau_yy), F_x = rms(T_tau_xx)/rms(T_tau_yy) per case;
    pass: median over cases F_N <= 0.10 and F_x <= 0.10; fail: median F_N >= 0.30.
(b) Boussinesq normal-stress difference (A19): nu_t = -uv/(dU/dy + dV/dx) at points with |dU/dy + dV/dx| >=
    0.1 max of the column; N_B = -4 nu_t dU/dx; E = rms(N_B - N)/rms(N) with N = uu - vv per case;
    pass: median E <= 0.30; fail: median E >= 0.70.
Resolution: recompute with x-neighbours k-2, k+2 (columns k = 3..17) and every other y point; any median statistic
changing by > 20% -> that sub-test inconclusive (second derivatives on columns ~0.2 H apart; declared tolerance).
"""
import sys
import os
import numpy as np
import cs_data as cd

sys.path.insert(0, os.path.join(cd.D, "periodic_hills_parameterized_xiao2020"))
import read_phx  # noqa: E402


def on(col, f, y):
    return np.interp(y, col["y"], col[f], left=np.nan, right=np.nan)


def ddx(cols, k, f, y, s):
    a, b, c = cols[k - s], cols[k], cols[k + s]
    xa, xb, xc = (float(np.atleast_1d(q["x"])[0]) for q in (a, b, c))
    fa, fb, fc = on(a, f, y), on(b, f, y), on(c, f, y)
    h1, h2 = xb - xa, xc - xb
    d1 = (-h2 / (h1 * (h1 + h2))) * fa + ((h2 - h1) / (h1 * h2)) * fb + (h1 / (h2 * (h1 + h2))) * fc
    d2 = 2 * (fa / (h1 * (h1 + h2)) - fb / (h1 * h2) + fc / (h2 * (h1 + h2)))
    return d1, d2


def ddy(y, f):
    return np.gradient(f, y), np.gradient(np.gradient(f, y), y)


def case_stats(cols, s, ystep):
    TN, Txx, Tyy, Nerr, Nref = [], [], [], [], []
    for k in (range(2, 19) if s == 1 else range(3, 18)):
        col = cols[k]
        y = col["y"][::ystep]
        uv, uu, vv, U, V = (col[f][::ystep] for f in ("uv", "uu", "vv", "U", "V"))
        N = uu - vv
        dUx, _ = ddx(cols, k, "U", y, s)
        dVx, _ = ddx(cols, k, "V", y, s)
        _, uvxx = ddx(cols, k, "uv", y, s)
        dNx = ddx(cols, k, "uu", y, s)[0] - ddx(cols, k, "vv", y, s)[0]
        uvy, uvyy = ddy(y, uv)
        Nxy = np.gradient(dNx, y)
        Uy = np.gradient(U, y)
        reg = (y >= y[0] + 0.05) & (np.abs(uv) >= 0.1 * np.nanmax(np.abs(uv)))
        reg &= np.isfinite(uvxx) & np.isfinite(Nxy)
        reg[[0, 1, -2, -1]] = False
        TN.append(Nxy[reg]); Txx.append(uvxx[reg]); Tyy.append(uvyy[reg])
        sh = Uy + dVx
        if not reg.any():
            continue
        ok = reg & np.isfinite(dUx) & np.isfinite(sh)
        if ok.any():
            ok &= np.abs(sh) >= 0.1 * np.nanmax(np.abs(sh[ok]))
        nut = -uv[ok] / sh[ok]
        NB = -4 * nut * dUx[ok]
        Nerr.append(NB - N[ok]); Nref.append(N[ok])
    rms = lambda a: float(np.sqrt(np.mean(np.concatenate(a) ** 2)))
    return rms(TN) / rms(Tyy), rms(Txx) / rms(Tyy), rms(Nerr) / rms(Nref)


def main():
    print(cd.header())
    print("# T7: thin-layer torque and Boussinesq N in 29 periodic-hill bubbles (A37 sec. 3, A19)")
    res, rest = [], []
    for name in read_phx.cases():
        cols = read_phx.case(name)["columns"]
        a = case_stats(cols, 1, 1)
        b = case_stats(cols, 2, 2)
        res.append(a); rest.append(b)
        print(f"{name}: F_N={a[0]:.3f} F_x={a[1]:.3f} E={a[2]:.3f}   (coarse: {b[0]:.3f} {b[1]:.3f} {b[2]:.3f})")
    m = np.median(np.array(res), axis=0)
    mt = np.median(np.array(rest), axis=0)
    ch = np.abs(mt - m) / m
    print(f"\nmedians: F_N={m[0]:.3f} F_x={m[1]:.3f} E={m[2]:.3f}; coarse {mt[0]:.3f} {mt[1]:.3f} {mt[2]:.3f}; "
          f"changes {100*ch[0]:.1f}% {100*ch[1]:.1f}% {100*ch[2]:.1f}%")
    if ch[0] > 0.2 or ch[1] > 0.2:
        va = "INCONCLUSIVE (resolution)"
    elif m[0] <= 0.10 and m[1] <= 0.10:
        va = "PASS"
    elif m[0] >= 0.30:
        va = "FAIL"
    else:
        va = "PARTIAL"
    vb = "INCONCLUSIVE (resolution)" if ch[2] > 0.2 else ("PASS" if m[2] <= 0.30 else ("FAIL" if m[2] >= 0.70 else "PARTIAL"))
    print(f"VERDICT T7a thin-layer torque in the bubble (screen-grade): {va}")
    print(f"VERDICT T7b Boussinesq normal-stress difference (screen-grade): {vb}")


if __name__ == "__main__":
    main()
