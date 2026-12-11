"""Curvilinear 2-D RANS solver (src/turbmom/rans2d_curv.py): order of accuracy on skewed grids (laminar).

(a) Kovasznay flow, Re = 40: an exact steady Navier-Stokes solution (Kovasznay 1948), on [-0.5, 1] x [-0.5, 0.5]
    with Dirichlet velocity on all four sides (exact values at the boundary points of the ghost-cell scheme), on a
    uniform grid and on a sinusoidally distorted grid (non-orthogonal, skewed, non-uniform cells; amplitude 0.05).
    Errors are volume-weighted L2 norms against the exact solution at cell centroids (pressure: mean removed).
(b) Plane Poiseuille flow (periodic in x, body force) on a sheared grid of parallelogram cells (x = xi + 0.3 y):
    exact u = (1 - y^2)/2.
Observed order = log2(e_coarse / e_fine) between successive grid doublings. max|div| = largest cell mass imbalance
of the converged face fluxes, excluding the one cell whose continuity row fixes the pressure level; that cell
carries the net flux of the Dirichlet boundary data through the discrete boundary ("net bdry flux"), a
discretisation error that falls at second order.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import rans2d_curv as C  # noqa: E402

RE = 40.0
LAM = RE / 2 - np.sqrt(RE**2 / 4 + 4 * np.pi**2)


def ue(x, y):
    return 1 - np.exp(LAM * x) * np.cos(2 * np.pi * y)


def ve(x, y):
    return LAM / (2 * np.pi) * np.exp(LAM * x) * np.sin(2 * np.pi * y)


def pe(x, y):
    return 0.5 * (1 - np.exp(2 * LAM * x))


def kgrid(n, a):
    xi, et = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1), indexing="ij")
    w = np.sin(2 * np.pi * xi) * np.sin(2 * np.pi * et)
    return -0.5 + 1.5 * xi + a * 1.5 * w, -0.5 + et + a * w


def kovasznay(n, a):
    X, Y = kgrid(n, a)
    dummy = C.Solver(X, Y, nu=1 / RE, **{k: C.CSide.uniform(n, C.INLET) for k in "WESN"})

    def side(k):
        xb, yb = dummy.boundary_points(k)
        return C.CSide(np.full(len(xb), C.INLET), ue(xb, yb), ve(xb, yb))
    s = C.Solver(X, Y, nu=1 / RE, **{k: side(k) for k in "WESN"})
    it = s.solve(iters=300, tol=1e-11)
    w = s.vol.ravel() / s.vol.sum()
    xc, yc = s.xc.ravel(), s.yc.ravel()
    eu = np.sqrt(np.sum(w * (s.u - ue(xc, yc)) ** 2))
    ev = np.sqrt(np.sum(w * (s.v - ve(xc, yc)) ** 2))
    dp = s.p - pe(xc, yc)
    dp -= np.sum(w * dp)
    ep = np.sqrt(np.sum(w * dp**2))
    div = np.abs(s._scatter(s.F))
    return it, eu, ev, ep, div[1:].max(), s._scatter(s.F)[0]


def poiseuille(ny):
    nx = 6
    X, Y = C.cartesian_vertices(np.linspace(0, 1, nx + 1), np.linspace(-1, 1, ny + 1))
    X = X + 0.3 * Y
    s = C.Solver(X, Y, nu=1.0, S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.WALL), periodic_x=True,
                 fx=1.0)
    s.solve(iters=200, tol=1e-12)
    return np.abs(s.u - 0.5 * (1 - s.yc.ravel() ** 2)).max() / 0.5, np.abs(s.v).max()


def main():
    print("rans2d_curv: order of accuracy on skewed grids (laminar)")
    print("\n(a) Kovasznay flow Re 40, Dirichlet velocity on all sides; L2 errors (pressure mean removed)")
    print(f"  {'grid':>14} {'n':>4} {'iters':>5} {'e_u':>10} {'e_v':>10} {'e_p':>10} {'ord u':>6} {'ord v':>6}"
          f" {'ord p':>6} {'max|div|':>9} {'net bdry flux':>13}")
    for a, name in ((0.0, "uniform"), (0.05, "distorted 0.05")):
        prev = None
        for n in (16, 32, 64):
            it, eu, ev, ep, dv, net = kovasznay(n, a)
            if prev is None:
                o = f"{'':>6} {'':>6} {'':>6}"
            else:
                o = " ".join(f"{np.log2(p / q):6.2f}" for p, q in zip(prev, (eu, ev, ep)))
            dvs = "< 1e-10" if dv < 1e-10 else f"{dv:.1e}"
            nets = "< 1e-10" if abs(net) < 1e-10 else f"{net:.1e}"
            print(f"  {name:>14} {n:4d} {it:5d} {eu:10.3e} {ev:10.3e} {ep:10.3e} {o} {dvs:>9} {nets:>13}")
            prev = (eu, ev, ep)
    print("\n(b) Poiseuille, periodic, sheared grid x = xi + 0.3 y; max |u - u_exact| / u_max")
    prev = None
    for ny in (10, 20, 40):
        e, vmax = poiseuille(ny)
        o = "" if prev is None else f"  order {np.log2(prev / e):.2f}"
        vs = "< 1e-12" if vmax < 1e-12 else f"{vmax:.1e}"
        print(f"  ny {ny:3d}  error {e:.3e}  max|v| {vs}{o}")
        prev = e


if __name__ == "__main__":
    main()
