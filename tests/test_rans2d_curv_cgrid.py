"""C-grid options of the curvilinear 2-D RANS solver (rans2d_curv.py, rans2d_airfoil.py): wake cut, far field,
implicit corrections. Defaults are covered by tests/test_rans2d_curv.py (unchanged)."""
import os
import sys
import warnings

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
sys.path.insert(0, os.path.join(HERE, "..", "validation"))
from turbmom import rans2d_airfoil as A  # noqa: E402
from turbmom import rans2d_curv as C  # noqa: E402

GRID = os.path.join(HERE, "..", "data", "tmr_naca4412", "n4412_449-129.p2dfmt.gz")


def _grid(k=4):
    X, Y = C.read_plot3d_2d(GRID)
    return X[::k, ::k], Y[::k, ::k]


def _kovasznay(kw, n=16, a=0.1):
    import turbmom_rans2d_curv_order as K
    X, Y = K.kgrid(n, a)
    dummy = C.Solver(X, Y, nu=1 / K.RE, **{k: C.CSide.uniform(n, C.INLET) for k in "WESN"})

    def side(k):
        xb, yb = dummy.boundary_points(k)
        return C.CSide(np.full(len(xb), C.INLET), K.ue(xb, yb), K.ve(xb, yb))
    s = C.Solver(X, Y, nu=1 / K.RE, **{k: side(k) for k in "WESN"}, **kw)
    s.solve(iters=300, tol=1e-12)
    return s


def test_implicit_corrections_same_discrete_solution():
    """rc_implicit / implicit_skew / prec_compact change only the iteration: same solution as the lagged default
    on a distorted grid; the implicit kappa scheme equals the deferred-correction kappa scheme."""
    s0 = _kovasznay({})
    for kw in ({"rc_implicit": True}, {"implicit_skew": True},
               {"implicit_skew": True, "prec_compact": True, "lin_tol": 1e-10, "lin_maxit": 50, "lin_restarts": 5}):
        s = _kovasznay(kw)
        assert np.abs(s.u - s0.u).max() < 1e-10 and np.abs(s.v - s0.v).max() < 1e-10, kw
    a = _kovasznay({"dc_kappa": 1 / 3})
    b = _kovasznay({"dc_kappa": 1 / 3, "dc_implicit": True, "implicit_skew": True})
    assert np.abs(a.u - b.u).max() < 1e-10 and np.abs(a.v - b.v).max() < 1e-10


def test_cgrid_cut_detection_and_closed_surface():
    X, Y = _grid(4)
    assert A.cgrid_split(X, Y) == 24
    af = A.Airfoil(X, Y, 13.87, 1e-3, C.Laminar())
    s = af.sol
    f = s._side_faces("S")
    f = f[np.argsort(s.fk[f])][af.wall]
    assert abs(s.Sx[f].sum()) < 1e-12 and abs(s.Sy[f].sum()) < 1e-12      # closed airfoil surface
    assert abs(af.chord - 1.0) < 1e-3
    # the two copies of each cut face carry opposite fluxes
    s.u[:], s.v[:] = 1.0, 0.3
    s.set_state(s.get_state())
    fc = np.flatnonzero(s.fcut)
    fc = fc[np.argsort(s.fk[fc])]
    assert np.abs(s.F[fc] + s.F[fc[::-1]]).max() < 1e-14 * np.abs(s.F[fc]).max() + 1e-15


def test_cgrid_preserves_uniform_flow():
    """Free stream through the C-grid (airfoil faces replaced by inflow faces at the free-stream velocity, far
    field without vortex): the uniform state is the discrete solution, reached from a perturbed start across the
    wake cut, with all C-grid options on."""
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    X, Y = _grid(4)
    nx, ny = X.shape[0] - 1, X.shape[1] - 1
    al = 13.87
    ff = A.FarField(al, 1e-3, vortex=False)
    nw = A.cgrid_split(X, Y)
    kind = np.full(nx, C.INLET)
    kind[:nw] = C.CUT
    kind[nx - nw:] = C.CUT
    S = C.CSide(kind, np.full(nx, ff.ux), np.full(nx, ff.uy))
    s = C.Solver(X, Y, nu=1e-3, S=S, N=ff.side(X, Y, "N"), W=ff.side(X, Y, "W"), E=ff.side(X, Y, "E"),
                 bc_hook=ff, implicit_skew=True, p_extrap="line", dc_implicit=True, dc_kappa=1 / 3)
    rng = np.random.default_rng(1)
    s.u[:] = ff.ux + 0.05 * rng.standard_normal(s.nc)
    s.v[:] = ff.uy + 0.05 * rng.standard_normal(s.nc)
    s.set_state(s.get_state())
    s.solve(iters=60, tol=1e-11)
    assert np.abs(s.u - ff.ux).max() < 1e-8 and np.abs(s.v - ff.uy).max() < 1e-8
    assert np.abs(s.p - s.p.mean()).max() < 1e-8


def test_farfield_vortex_velocity():
    ff = A.FarField(0.0, 1e-6, vortex=True, x0=0.25)
    ff.gamma = 2 * np.pi
    u, v = ff.velocity(np.array([0.25, 1.25]), np.array([1.0, 0.0]))
    assert np.allclose(u, [2.0, 1.0]) and np.allclose(v, [0.0, -1.0])     # clockwise circulation: lift up
