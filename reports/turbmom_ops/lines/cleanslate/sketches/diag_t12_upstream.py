"""POST-HOC DIAGNOSTIC for T12 (requested by the coordinator with the GO; not a frozen test). Screen-grade.
(a) Layer edge: delta_99.5 from the surface file is based on the generalised (vorticity-integrated) velocity
    (Coleman et al. 2018, eq. 3.1; README_source). F2 recomputed with the edge at 0.5, 0.8, 1.0, 1.2 delta.
(b) Upstream F1, F2 along x (case C), to see whether the upstream excess sits near separation or everywhere.
(c) How much of P_x(y) - P_x(delta) the thin-layer y-momentum accounts for: if P + R22 = const across the layer,
    P_x(y) - P_x(delta) = -(R22_x(y) - R22_x(delta)); ratio rms(that)/rms(measured).
"""
import os
import sys
import numpy as np
import cs_data as cd
import t12_thin_layer as T

sys.path.insert(0, os.path.join(cd.D, "separation_bubble_coleman2018"))
import read_crs  # noqa: E402


def main():
    print(cd.header().replace("SCREEN-GRADE", "POST-HOC DIAGNOSTIC, SCREEN-GRADE"))
    for case in ("B", "C"):
        cols = read_crs.columns(case)
        S = [dict(x=float(np.atleast_1d(cols[k]["x"])[0]), y=cols[k]["y"], U=cols[k]["U"], uu=cols[k]["uu"],
                  vv=cols[k]["vv"], uv=cols[k]["uv"], P=cols[k]["P"]) for k in sorted(cols)]
        sf = read_crs.surface(case)
        nu = read_crs.nu(case)
        xs = np.array([q["x"] for q in S])
        xsep, xre, reg = T.regions(xs, sf["x"], sf["Cf"])
        print(f"case {case}: x_sep {xsep:.3f}")
        for fac in (0.5, 0.8, 1.0, 1.2):
            vals = {r: [] for r in ("upstream", "bubble", "recovery")}
            for i in range(2, len(S) - 2):
                d = fac * float(np.interp(xs[i], sf["x"], sf["d995"]))
                vals[reg[i]].append(T.station_stats(S, i, 1, 1, nu, d)[:2])
            print(f"  (a) edge {fac:.1f} delta: " + "  ".join(
                f"{r}: F1 {np.median(np.array(v)[:, 0]):.3f} F2 {np.median(np.array(v)[:, 1]):.3f}" for r, v in vals.items()))
        line, rat = [], []
        for i in range(2, len(S) - 2):
            if reg[i] != "upstream":
                continue
            d = float(np.interp(xs[i], sf["x"], sf["d995"]))
            F1, F2, _ = T.station_stats(S, i, 1, 1, nu, d)
            if i % 6 == 2:
                line.append(f"x={xs[i]:.2f}: F1 {F1:.3f} F2 {F2:.3f}")
            a, b, c = S[i - 1], S[i], S[i + 1]
            y = b["y"]
            Px = T.d1(a["P"], b["P"], c["P"], a["x"], b["x"], c["x"])
            vvx = T.d1(a["vv"], b["vv"], c["vv"], a["x"], b["x"], c["x"])
            lay = (y > 0) & (y <= d)
            lay[0] = False
            meas = Px - np.interp(d, y, Px)
            thin = -(vvx - np.interp(d, y, vvx))
            rat.append(np.sqrt(np.mean(thin[lay] ** 2)) / np.sqrt(np.mean(meas[lay] ** 2)))
        print("  (b) upstream along x: " + "; ".join(line))
        print(f"  (c) upstream: rms(-dR22_x)/rms(P_x(y)-P_x(delta)) median {np.median(rat):.3f} "
              f"(range {np.min(rat):.3f}-{np.max(rat):.3f})")


if __name__ == "__main__":
    main()
