"""Periodic hill (ERCOFTAC UFR 3-30, Re_h 10595) set-up for the curvilinear solver (helper module, no log).

Geometry (ERCOFTAC knowledge base wiki, UFR 3-30 "Test Case" page, read 2026-12-11; Mellen et al. 2000, after
Almeida et al. 1993): hill height h = 1 (28 mm in the polynomials, which give y/h for x in mm), period 9h, channel
height 3.035h above the flat floor, hill crest at x = 0 and x = 9, the contour mirrored at x = 4.5h, flat floor
for 1.929h < x < 7.071h; upper wall flat and no-slip. Re = U_b h / nu = 10595 with U_b the bulk velocity over the
crest section, U_b = (1 / 2.035h) int_h^3.035h u dy; brought to 1 by rescaling the streamwise body force by U_b^-2
between converged solves (warm-started) until |U_b - 1| < 1e-5, then converged to 1e-8.

Grid: algebraic. Vertical lines y = y_b(x) + (3.035 - y_b(x)) s(eta) with s two-sided geometric (first cell
`dy1`), bent near the floor towards the wall normal: x = x_v - y_b'(x_v) (y - y_b) w(eta), w = 1 - eta / 0.25
for eta < 0.25 and 0 above, so the near-wall cells are close to orthogonal on the hill flanks. Streamwise points
clustered over the hill (x mapped by a sine stretching).
"""
import os
import sys
import time
import warnings

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import rans2d as R  # noqa: E402
from turbmom import rans2d_curv as C  # noqa: E402

RE = 10595.0
HTOP = 3.035
_POLY = [  # (x_mm upper bound, a0, a1, a2, a3), y/h = a0 + a1 x + a2 x^2 + a3 x^3 with x in mm (h = 28 mm)
    (9.0, 1.0, 0.0, 2.420e-4, -7.588e-5),
    (14.0, 0.8955, 3.484e-2, -3.629e-3, 6.749e-5),
    (20.0, 0.9213, 2.931e-2, -3.234e-3, 5.809e-5),
    (30.0, 1.445, -4.927e-2, 6.950e-4, -7.394e-6),
    (40.0, 0.6401, 3.123e-2, -1.988e-3, 2.242e-5),
    (54.0, 2.0139, -7.180e-2, 5.875e-4, 9.553e-7),
]


def hill(x):
    """Floor height y_b(x)/h for x/h in [0, 9]."""
    x = np.asarray(x, float)
    xm = np.where(x > 4.5, 9.0 - x, x) * 28.0
    y = np.zeros_like(xm)
    lo = -1.0
    for hi, a0, a1, a2, a3 in _POLY:
        m = (xm > lo) & (xm <= hi)
        y[m] = a0 + a1 * xm[m] + a2 * xm[m] ** 2 + a3 * xm[m] ** 3
        lo = hi
    y[xm <= 9.0] = np.minimum(1.0, y[xm <= 9.0])
    m = (xm > 40.0) & (xm <= 54.0)
    y[m] = np.maximum(0.0, y[m])
    return y


def grid(nx, ny, dy1):
    xi = np.linspace(0.0, 1.0, nx + 1)
    xv = 9.0 * (xi - 0.08 * np.sin(2 * np.pi * xi))          # cluster over the hills (x = 0, 9)
    yb = hill(xv)
    eps = 1e-5
    dyb = (hill(np.clip(xv + eps, 0, 9)) - hill(np.clip(xv - eps, 0, 9))) / (
        np.clip(xv + eps, 0, 9) - np.clip(xv - eps, 0, 9))
    s = R.two_sided(0.0, 1.0, ny, dy1 / 2.035)
    eta = np.linspace(0.0, 1.0, ny + 1)
    w = np.clip(1.0 - eta / 0.25, 0.0, 1.0)
    Y = yb[:, None] + (HTOP - yb[:, None]) * s[None, :]
    X = xv[:, None] - dyb[:, None] * (Y - yb[:, None]) * w[None, :]
    return X, Y


def solver(nx, ny, dy1, lu_reuse=10):
    X, Y = grid(nx, ny, dy1)
    nu = 1.0 / RE
    return C.Solver(X, Y, nu=nu, S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.WALL), periodic_x=True,
                    fx=0.0075, closure=C.SA(cfl=3.0), nut_relax=0.3, lu_reuse=lu_reuse, lin_tol=1e-10)


def bulk(s):
    """Crest-section bulk velocity: flux through the i = 0 faces / 2.035."""
    return s.F[s.fside == 0].sum() / (HTOP - 1.0)


def run(nx, ny, dy1, start=None, log=sys.stderr):
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    s = solver(nx, ny, dy1)
    if start is None:
        s.u[:] = 1.0
        s.set_state(s.get_state())
    else:
        s.fx = start.fx
        out = []
        for a in (start.u, start.v, start.p, start.st["nut"].ravel()):
            a = a.reshape(start.nx, start.ny)
            out.append(np.repeat(np.repeat(a, 2, 0), 2, 1).ravel())
        s.set_state(np.concatenate(out))

    t = time.time()
    it = 0
    for k in range(12):                       # body force: rescale by U_b^-2 between converged solves
        last = abs(bulk(s) - 1.0) < 1e-5 and k > 0
        tol = 1e-8 if last else 1e-6
        first = start is None and k == 0
        if not first:
            s.closure.cfl, s.nut_relax = 10.0, 0.5   # warm-started solves: larger SA pseudo-time step
        it += s.solve(iters=3000, tol=tol, cfl=(lambda q: min(50.0, 1.05**q)) if first else 50.0,
                      anderson=8, anderson_start=100 if first else 0, verbose=100)
        print(f"  [hill {nx}x{ny}] body force {s.fx:.6f} -> U_b {bulk(s):.6f}", file=log)
        if last:
            break
        s.fx *= bulk(s) ** -2
    dt = time.time() - t
    print(f"[hill {nx}x{ny}] {it} it, {dt:.0f} s, {dt / it:.2f} s/it, linear solves {s.lin_stats}", file=log)
    return s, it, dt


def results(s):
    x, _, tau = s.wall_shear("S")
    k = np.flatnonzero(np.sign(tau[1:]) != np.sign(tau[:-1]))
    z = x[k] - tau[k] * (x[k + 1] - x[k]) / (tau[k + 1] - tau[k])
    sep = z[(z > 0.0) & (z < 2.0)]
    reat = z[(z > 2.0) & (z < 8.5)]
    return dict(sep=sep[0] if len(sep) else np.nan, reat=reat[-1] if len(reat) else np.nan, zeros=z,
                ub=bulk(s), fx=s.fx, cf=2 * tau, x=x, hist=s.history[-1])
