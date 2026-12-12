"""Synthetic check for T12 (part of the T12 freeze, amendment 23). Uses ONLY the layout of Coleman case C (station x
positions and the y grid); every field is manufactured. Screen-grade tooling check.
Fields (x, y in units of Y): delta(x) = 0.08 + 0.03 (x + 4), eta = y/delta;
  U = tanh(4 eta)(1 - 0.3 exp(-(x + 0.5)^2)); R12 = -0.003 eta exp(-2 eta^2)(1 + 0.3 sin 1.2x);
  R11 = 0.006 exp(-2 eta^2)(1 + 0.4 sin 1.5x); P = 0.05 sin 0.8x + 0.004 eta^2 cos 1.1x; nu = 1/80000.
Regions from a manufactured C_f with zeros at x = -1.44 and 0.40 (case C's values from its README).
Reference F1, F2 from exact sympy derivatives on the same layer points. Pass: in every region, the medians of F1 and F2
are within 5% of their references (base grid). Last line "SYNTHETIC CHECK: PASS" or "SYNTHETIC CHECK: FAIL".
"""
import os
import sys
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cs_data as cd  # noqa: E402
import t12_thin_layer as T  # noqa: E402

sys.path.insert(0, os.path.join(cd.D, "separation_bubble_coleman2018"))
import read_crs  # noqa: E402

X, Y = sp.symbols("x y")
NU = 1 / 80000
dl = sp.Rational(2, 25) + sp.Rational(3, 100) * (X + 4)
eta = Y / dl
U = sp.tanh(4 * eta) * (1 - sp.Rational(3, 10) * sp.exp(-(X + sp.Rational(1, 2)) ** 2))
R12 = -sp.Rational(3, 1000) * eta * sp.exp(-2 * eta ** 2) * (1 + sp.Rational(3, 10) * sp.sin(sp.Rational(6, 5) * X))
R11 = sp.Rational(6, 1000) * sp.exp(-2 * eta ** 2) * (1 + sp.Rational(2, 5) * sp.sin(sp.Rational(3, 2) * X))
P = sp.Rational(1, 20) * sp.sin(sp.Rational(4, 5) * X) + sp.Rational(4, 1000) * eta ** 2 * sp.cos(sp.Rational(11, 10) * X)
L = lambda e: sp.lambdify((X, Y), e, "numpy")
f = dict(U=L(U), R12=L(R12), R11=L(R11), P=L(P), dl=L(dl + 0 * Y), R11x=L(sp.diff(R11, X)), Px=L(sp.diff(P, X)),
         dtau=L(sp.diff(NU * sp.diff(U, Y) - R12, Y)))


def main():
    print(cd.header().replace("SCREEN-GRADE (cleanslate sketch lane)", "synthetic tooling check (cleanslate)"))
    print(f"# sympy {sp.__version__}; only the layout of Coleman case C is read")
    cols = read_crs.columns("C")
    S = []
    for k in sorted(cols):
        x = float(np.atleast_1d(cols[k]["x"])[0])
        y = np.asarray(cols[k]["y"])
        xx = np.full_like(y, x)
        S.append(dict(x=x, y=y, U=f["U"](xx, y), uu=f["R11"](xx, y), uv=f["R12"](xx, y), P=f["P"](xx, y)))
    xcf = np.linspace(-4, 2, 2001)
    cf = (xcf + 1.44) * (xcf - 0.40)  # positive outside the bubble (v1 had the sign reversed and crashed; log kept)
    d995 = f["dl"](xcf, 0 * xcf)
    med, n, _ = T.case_medians(S, NU, xcf, cf, d995, 1, 1)
    xs = np.array([q["x"] for q in S])
    _, _, reg = T.regions(xs, xcf, cf)
    ref = {r: [] for r in ("upstream", "bubble", "recovery")}
    for i in range(2, len(S) - 2):
        y = S[i]["y"]
        delta = float(np.interp(xs[i], xcf, d995))
        lay = (y > 0) & (y <= delta)
        lay[0] = False
        xx = np.full_like(y, xs[i])
        den = f["dtau"](xx, y)
        rms = lambda z: float(np.sqrt(np.mean(z[lay] ** 2)))
        Px = f["Px"](xx, y)
        ref[reg[i]].append((rms(f["R11x"](xx, y)) / rms(den), rms(Px - f["Px"](xs[i], delta)) / rms(den)))
    ok = True
    for r in ref:
        F1r, F2r = np.median(np.array(ref[r]), axis=0)
        F1, F2 = med[r][0], med[r][1]
        c = [abs(F1 / F1r - 1) <= 0.05, abs(F2 / F2r - 1) <= 0.05, n[r] >= 5]
        print(f"{r}: stations {n[r]}; F1 {F1:.4f} ref {F1r:.4f}; F2 {F2:.4f} ref {F2r:.4f}; checks {c}")
        ok &= all(c)
    print("SYNTHETIC CHECK: PASS" if ok else "SYNTHETIC CHECK: FAIL")


if __name__ == "__main__":
    main()
