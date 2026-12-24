"""Idea 20: the one repair, a grid check and a second way of solving. Near-wall length only, stress prescribed. Run after ten_b_checks.py.
Repair, no new constant: the strength q2 that sets the viscous part of the width is carried by the same eddies, with the same reach sqrt(C) kappa y, as the width.
In a pipe the carried thing is either the width or the angle it spans (long eddies that move in or out keep their angle)."""
import os
import sys

import numpy as np
from scipy.integrate import solve_bvp
from scipy.linalg import solve_banded

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../../tools"))
from b1d_row_guard import RowGuard  # noqa: E402

K, A, P, Q, A0 = .401, 25.2, .639, .352, 29.05
probe = np.array([5., 10., 15., 25., 40.])


def carry(h, src, kind, C, n):                       # src - v + (1/r)(r C kappa^2 y^2 v')' = 0, no flux at either end
    f = np.linspace(0, 1, n + 1)
    f = h * (f**2 * .5 + .5 * (1 - (1 - f)**2))       # fine at both ends
    y = .5 * (f[1:] + f[:-1])
    r = 1 - f / h if kind == "pipe" else np.ones(n + 1)
    v = .5 * (r[1:] + r[:-1]) * np.diff(f)
    D = r[1:-1] * C * (K * f[1:-1])**2 / np.diff(y)
    a = np.zeros((3, n))
    a[1] = v
    a[1, :-1] += D
    a[1, 1:] += D
    a[0, 1:] = a[2, :-1] = -D
    return y, solve_banded((1, 1), a, v * src(y))


def length(h, kind, C, n=8000, strength=True, angle=False):
    stress = (lambda y: 1 - y / h) if kind != "couette" else (lambda y: np.ones_like(y))
    y, q2 = carry(h, stress, kind, C, n)
    if not strength:
        q2 = stress(y)
    rr = 1 - y / h if angle else np.ones(n)
    y, L2 = carry(h, lambda z: (A0**2 / q2 + z**2) / rr**2, kind, C, n)
    L2 = L2 * rr**2
    tau = stress(y)
    fac = tau**P * (tau**Q if kind == "pipe" else 1)
    lw = K * y * y / np.sqrt(L2)
    return y, tau, lw, lw * fac, q2


def bulk(h, y, tau, l, kind):
    S = 2 * tau / (1 + np.sqrt(1 + 4 * l * l * tau))
    U = np.concatenate([[S[0] * y[0]], S[0] * y[0] + np.cumsum(.5 * (S[1:] + S[:-1]) * np.diff(y))])
    w = 2 * tau / h if kind == "pipe" else np.ones_like(y) / h
    return np.trapezoid(U * w, y), U[-1]


g = RowGuard("ideas-b 20 repair")
print("ln(length) differences at y+ 5, 10, 15, 25, 40. Known: channel shorter by 0.2 to 0.35 at Re_tau 109 to 150, y+ 5 to 15, Couette flow not; pipe less channel -0.04 to -0.08 near 181")
print(f"exact, constant stress: width^2 = A0^2 + y^2/(1 - 6 C kappa^2), so a log layer exists only for C below 1/(6 kappa^2) = {1 / (6 * K * K):.3f}; the channel's energy budget asks for 4.0 to 5.5")
for C in (.5, 4.74):
    for n in (2000, 8000):
        for strength in (False, True):
            for h in ((109, 138) if C < 1 else (109,)):   # stopped by the guard and dropped: 150 at C 1 (0.8% from an annulus row), 138 at C 4.74 (1.8% from an open-channel row)
                res = {}
                for kind, angle in (("plane", False), ("couette", False), ("pipe", False), ("pipe", True)):
                    pre = {"plane": {"Re_tau": h}, "pipe": {"Re_b": 2 * h * 14.7}, "couette": {"Re_c": h * (np.log(h) / K + 5)}}[kind]
                    with g.solve(kind, **pre) as s:
                        y, tau, lw, l, q2 = length(h, kind, C, n, strength, angle)
                        ub, uc = bulk(h, y, tau, l, kind)
                        s.result(**{"plane": {"Re_tau": h, "Re_b": ub * h}, "pipe": {"Re_b": 2 * ub * h}, "couette": {"Re_c": uc * h}}[kind])
                    res[kind, angle] = np.log(np.interp(probe, y, l))
                    res[kind, angle, "q"] = q2[-1]
                f = lambda v: " ".join(f"{q:+.3f}" for q in v)
                print(f"C {C} n {n} {'strength carried' if strength else 'local strength  '} Re_tau {h}: channel-Couette {f(res['plane', False] - res['couette', False])}"
                      f" | pipe-channel, width {f(res['pipe', False] - res['plane', False])} | angle {f(res['pipe', True] - res['plane', False])}")
g.close()

print("second way (collocation, Re_tau 138, C 0.5, strength carried), width over A0 at the probes")
h, C = 138., .5


def rhs(y, u):
    k = C * (K * np.maximum(y, 1e-9))**2
    return np.array([u[1] / k, u[0] - (1 - y / h), u[3] / k, u[2] - (A0**2 / u[0] + y**2)])


e = .05
y0 = np.concatenate([np.geomspace(e, 20, 200), np.linspace(20.5, h, 200)])
b = solve_bvp(rhs, lambda a, b: np.array([a[1] - e * (a[0] - 1), b[1], a[3] - e * (a[2] - A0**2 / a[0]), b[3]]), y0, np.array([np.full(400, .7), 0 * y0, np.full(400, 1500.), 0 * y0]), tol=1e-7, max_nodes=100000)
y, q2 = carry(h, lambda z: 1 - z / h, "plane", C, 8000)
_, L2 = carry(h, lambda z: A0**2 / q2 + z**2, "plane", C, 8000)
print("   collocation", b.status, np.round(np.sqrt(b.sol(probe)[2]) / A0, 5), " finite volumes", np.round(np.sqrt(np.interp(probe, y, L2)) / A0, 5))
