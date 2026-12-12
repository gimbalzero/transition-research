"""Synthetic check for T15 (part of the freeze). Only the y+ grid of the Pirozzoli pipe Re_tau 6008 file is read; the
profile is manufactured: U+ = ln(y+)/0.4 + 5 + 2 sin^2(pi eta/2)/0.4 (eta = y+/6008), whose exact Xi is computed
symbolically. Checks: (1) the three-point derivative gives Xi within
0.5% of exact at every point with 30 <= y+ and eta <= 0.25; (2) the plateau finder on the exact Xi returns a window
whose Xi spread is <= 5% and is the widest (brute-force comparison on a 400-point log grid).
Last line "SYNTHETIC CHECK: PASS" or "SYNTHETIC CHECK: FAIL"."""
import os
import sys
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cs_data as cd  # noqa: E402
import t15_overlap_layer as T  # noqa: E402

y = sp.symbols("y", positive=True)
eta = y / sp.Float(6007.9)
U = sp.log(y) / sp.Rational(2, 5) + 5 + 2 * sp.sin(sp.pi * eta / 2) ** 2 / sp.Rational(2, 5)
fU, fXi = sp.lambdify(y, U, "numpy"), sp.lambdify(y, y * sp.diff(U, y), "numpy")


def main():
    print(cd.header().replace("SCREEN-GRADE (cleanslate sketch lane)", "synthetic tooling check (cleanslate)"))
    p = cd._num(os.path.join(cd.D, "pipe_dns", "Pipe_profiles_Retau6000.dat"), 8)
    yp = p[:, 0]
    xi = yp * T.d1(fU(yp), yp)
    m = (yp >= 30) & (yp / 6007.9 <= 0.25)
    err = np.nanmax(np.abs(xi[m] / fXi(yp[m]) - 1))
    c1 = err <= 0.005
    yy = np.geomspace(30, 0.25 * 6007.9, 400)
    xe = fXi(yy)
    r = T.plateau(yy, yy / 6007.9, xe)
    best = 1.0
    for i in range(len(yy)):
        for j in range(i, len(yy)):
            seg = xe[i:j + 1]
            if (seg.max() - seg.min()) / (0.5 * (seg.max() + seg.min())) <= 0.05:
                best = max(best, yy[j] / yy[i])
    c2 = abs(r[2] / best - 1) < 1e-9
    print(f"(1) max relative Xi error on the pipe grid {err:.2e} -> {c1}")
    print(f"(2) plateau finder ratio {r[2]:.4f} vs brute force {best:.4f} -> {c2}")
    print("SYNTHETIC CHECK: PASS" if (c1 and c2) else "SYNTHETIC CHECK: FAIL")


if __name__ == "__main__":
    main()
