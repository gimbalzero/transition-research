"""Fast checks of the curvilinear 2-D RANS solver (src/turbmom/rans2d_curv.py)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import rans2d as R  # noqa: E402
from turbmom import rans2d_curv as C  # noqa: E402


def _distorted(n, a=0.05):
    xi, et = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1), indexing="ij")
    w = np.sin(2 * np.pi * xi) * np.sin(2 * np.pi * et)
    return -0.5 + 1.5 * xi + 1.5 * a * w, -0.5 + et + a * w


def test_gradients_exact_for_linear_fields():
    X, Y = _distorted(12, 0.06)
    s = C.Solver(X, Y, nu=1.0, **{k: C.CSide.uniform(12, C.WALL) for k in "WESN"})
    f = 2.0 * s.xe - 3.0 * s.ye + 0.5
    gx, gy = s.cell_grad(f.ravel())
    assert np.allclose(gx, 2.0, atol=1e-10) and np.allclose(gy, -3.0, atol=1e-10)
    cx, cy = s.central_grad(f)
    assert np.allclose(cx, 2.0, atol=1e-10) and np.allclose(cy, -3.0, atol=1e-10)


def test_poiseuille_sheared_grid_second_order():
    errs = []
    for ny in (10, 20):
        X, Y = C.cartesian_vertices(np.linspace(0, 1, 5), np.linspace(-1, 1, ny + 1))
        X = X + 0.3 * Y
        s = C.Solver(X, Y, nu=1.0, S=C.CSide.uniform(4, C.WALL), N=C.CSide.uniform(4, C.WALL), periodic_x=True,
                     fx=1.0)
        s.solve(iters=50, tol=1e-12)
        errs.append(np.abs(s.u - 0.5 * (1 - s.yc.ravel() ** 2)).max())
        assert np.abs(s.v).max() < 1e-12
    assert 1.9 < np.log2(errs[0] / errs[1]) < 2.1


def test_kovasznay_distorted_grid_order():
    re = 40.0
    lam = re / 2 - np.sqrt(re**2 / 4 + 4 * np.pi**2)
    ue = lambda x, y: 1 - np.exp(lam * x) * np.cos(2 * np.pi * y)            # noqa: E731
    ve = lambda x, y: lam / (2 * np.pi) * np.exp(lam * x) * np.sin(2 * np.pi * y)  # noqa: E731
    errs = []
    for n in (12, 24):
        X, Y = _distorted(n)
        d = C.Solver(X, Y, nu=1 / re, **{k: C.CSide.uniform(n, C.INLET) for k in "WESN"})
        sides = {}
        for k in "WESN":
            xb, yb = d.boundary_points(k)
            sides[k] = C.CSide(np.full(n, C.INLET), ue(xb, yb), ve(xb, yb))
        s = C.Solver(X, Y, nu=1 / re, **sides)
        s.solve(iters=200, tol=1e-10)
        w = s.vol.ravel() / s.vol.sum()
        errs.append(np.sqrt(np.sum(w * (s.u - ue(s.xc, s.yc).ravel()) ** 2)))
        assert np.abs(s._scatter(s.F))[1:].max() < 1e-10    # cell 0 carries the pressure-level row
    assert np.log2(errs[0] / errs[1]) > 1.8


def test_channel_matches_rans2d():
    """Same periodic channel (Re_tau 550, SA) in rans2d and rans2d_curv: identical to the iteration tolerance."""
    nx, ny, re = 4, 96, 550.0
    yf = R.two_sided(-1, 1, ny, 0.5 / re)
    xf = np.linspace(0, 0.4, nx + 1)
    a = R.Solver(xf, yf, nu=1 / re, S=R.Side.uniform(nx, R.WALL), N=R.Side.uniform(nx, R.WALL), periodic_x=True,
                 fx=1.0, closure=R.SA(cfl=1.0))
    a.solve(iters=4000, tol=1e-9, anderson=8)
    X, Y = C.cartesian_vertices(xf, yf)
    b = C.Solver(X, Y, nu=1 / re, S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.WALL), periodic_x=True,
                 fx=1.0, closure=C.SA(cfl=1.0, linearize="destruction"))
    b.solve(iters=4000, tol=1e-9, anderson=8)
    ua, ub = a.cell_u()[1], b.u.reshape(nx, ny)[1]
    assert np.abs(ub - ua).max() / ua.max() < 1e-6


def test_komega_channel_matches_rans2d():
    """Same periodic channel (Re_tau 550, k-omega 2006) in rans2d and rans2d_curv: identical to the iteration
    tolerance (port of KOmega2006, validation/turbmom_rans2d_curv_komega_channel.py)."""
    nx, ny, re = 4, 96, 550.0
    yf = R.two_sided(-1, 1, ny, 0.5 / re)
    xf = np.linspace(0, 0.4, nx + 1)
    a = R.Solver(xf, yf, nu=1 / re, S=R.Side.uniform(nx, R.WALL), N=R.Side.uniform(nx, R.WALL), periodic_x=True,
                 fx=1.0, closure=R.KOmega2006(cfl=1.0))
    a.solve(iters=4000, tol=1e-9, anderson=8)
    X, Y = C.cartesian_vertices(xf, yf)
    b = C.Solver(X, Y, nu=1 / re, S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.WALL), periodic_x=True,
                 fx=1.0, closure=C.KOmega2006(cfl=1.0))
    b.solve(iters=4000, tol=1e-9, anderson=8)
    ua, ub = a.cell_u()[1], b.u.reshape(nx, ny)[1]
    assert np.abs(ub - ua).max() / ua.max() < 1e-6


def test_curved_channel_inlet_outlet_mass_and_symmetry():
    """Laminar flow through a channel with a bump on the lower wall and a slip upper wall: the converged face
    fluxes conserve mass to round-off and the slip wall carries no normal flux."""
    nx, ny = 30, 12
    xf = np.linspace(-1, 2, nx + 1)
    X, Y = np.meshgrid(xf, np.linspace(0, 1, ny + 1), indexing="ij")
    bump = 0.1 * np.exp(-((X[:, :1] - 0.5) / 0.3) ** 2)
    Y = bump + (1 - bump) * Y
    s = C.Solver(X, Y, nu=0.02, W=C.CSide.uniform(ny, C.INLET, u=1.0), E=C.CSide.uniform(ny, C.OUTLET),
                 S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.SYM))
    s.solve(iters=200, tol=1e-10, cfl=50)
    fin = s.F[s._side_faces("W")].sum()
    fout = s.F[s._side_faces("E")].sum()
    assert abs(fout - fin) < 1e-10 * fin
    assert np.abs(s.F[s._side_faces("N")]).max() < 1e-12
    assert s.continuity_residual() < 1e-10


def test_lu_reuse_same_fixed_point():
    """GMRES preconditioned with a reused LU factor converges to the direct-solve solution (SA, curved channel)."""
    nx, ny = 24, 16
    X, Y = np.meshgrid(np.linspace(-1, 2, nx + 1), R.geometric(0.0, 1.0, ny, 2e-3), indexing="ij")
    bump = 0.1 * np.exp(-((X[:, :1] - 0.5) / 0.3) ** 2)
    Y = bump + (1 - bump) * Y
    out = []
    for k in (0, 6):
        s = C.Solver(X, Y, nu=1e-4, W=C.CSide.uniform(ny, C.INLET, u=1.0, nut=3e-4), E=C.CSide.uniform(ny, C.OUTLET),
                     S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.SYM), closure=C.SA(cfl=3.0),
                     nut_relax=0.5, lu_reuse=k)
        s.u[:] = 1.0
        s.set_state(s.get_state())
        s.solve(iters=600, tol=1e-10, cfl=50, anderson=8)
        out.append(s.u.copy())
        if k:
            assert s.lin_stats["gmres"] > 0
    assert np.abs(out[0] - out[1]).max() < 1e-7
