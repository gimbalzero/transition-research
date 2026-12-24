"""After the judge's ruling on the first ten: idea 14 and 18 against -b_12 at R = -1 and -1/2, idea 12's limits in an annulus, and the row guard on the data read."""
import os
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.special import iv, j0

HERE = os.path.dirname(os.path.abspath(__file__))
print("-b_12 over plain shear at R = -1, -1/2, +1/2; simulated (Brethouwer 2005, as printed in the inventor's page): 0.60, 2.21, -0.07")
for al in (.406, .455, .504):
    g = 1 - 1.5 * al
    X = lambda R: al + R * (2 * al - g - 1) - 2 * g * R * R
    print(f"   14, cross-plane share {al}: " + ", ".join(f"{np.sqrt(max(X(R), 0) / al):.2f}" for R in (-1, -.5, .5)))


def pop(X, B):
    t = np.linspace(0, X, 2001)
    z = 2 * np.sqrt(abs(B)) * t
    e = t * t / 4 if abs(B) < 1e-9 else ((1 - j0(z)) if B > 0 else (1 - iv(0, z))) / (4 * B)
    return e[-1] / X, 1 + np.trapezoid(e, t) / X


def ratio(lives, w, B, x):
    a = np.array([pop(X * x, B) for X in lives])
    return (w @ a[:, 0]) / (w @ a[:, 1])


for lives, w in (([1.48], [1.]), ([1.62], [1.]), ([1.28, 5.87], [.965, .035])):
    lives, w = np.array(lives), np.array(w)
    c = ratio(lives, w, 0, 1)
    out = []
    for R in (-1, -.5, .5):
        B, f = R * (1 + R), lambda x: x * ratio(lives, w, B, x) - c
        xs = np.geomspace(.3, 5, 60)
        v = [f(x) for x in xs]
        k = next((i for i in range(59) if v[i] < 0 <= v[i + 1]), None)
        out.append("none" if k is None else f"{ratio(lives, w, B, brentq(f, xs[k], xs[k + 1])) / c:.2f}")
    print(f"   18, lives {lives}, shares {w}: " + ", ".join(out))
print("12, annulus: length over kappa y, inner wall r ln(r/a)/y and outer wall r ln(b/r)/y, at 1/4 and 1/2 of the gap; version 1's (r/r_w)^0.352 in brackets")
for al in (.001, .02, .1, .5, .9, .99):
    s = []
    for q in (.25, .5):
        r1, r2 = 1 + q * (1 / al - 1), 1 - q * (1 - al)
        s.append(f"y/gap {q}: inner {r1 * np.log(r1) / (r1 - 1):.2f} ({r1**.352:.2f}), outer {-r2 * np.log(r2) / (1 - r2):.3f} ({r2**.352:.3f})")
    print(f"   r_i/r_o {al}: " + "; ".join(s))
sys.path.insert(0, os.path.join(HERE, "../../../../tools"))
from b1d_row_guard import NearRow, RowGuard  # noqa: E402

DATA = os.path.join(HERE, "../../../../data/wall_budget_dns")
print("row guard on the data sets read for 11 and 12 (parameters only)")
T = lambda f: np.loadtxt(os.path.join(DATA, f), comments=("%", "#"))
for kind, tag in (("plane", "1000"), ("plane", "5200"), ("plane", 547), ("pipe", "360"), ("pipe", "550"), ("pipe", "1000")):
    if tag == 547:
        num = {"Re_tau": 547.}
    elif kind == "plane":
        m = T(f"channel_lee_moser/LM_Channel_{tag}_mean_prof.dat")
        h = np.interp(.5, m[:, 0], m[:, 1]) / .5
        num = {"Re_tau": h, "Re_b": np.trapezoid(m[:, 2], m[:, 0]) * h}
    else:
        a = T(f"pipe_el_khoury/pipe_{tag}.dat")
        a = a[np.argsort(a[:, 1])]
        y, S = a[:, 1], abs(a[:, 6])
        h = np.interp(.5, a[:, 0], y) / .5
        U = np.concatenate([[0], np.cumsum(.5 * (S[1:] + S[:-1]) * np.diff(y))])
        num = {"Re_b": 2 * h * np.trapezoid(2 * U * (1 - y / h), y / h)}
    g = RowGuard(f"read {kind} {tag}")
    try:
        with g.solve(kind, **num) as q:
            q.result(**num)
    except NearRow as e:
        print("   ->", e)
