"""Checks of the optional fast linear solver of the 2-D RANS code (src/turbmom/rans2d_fast.py); about 20 s."""
import numpy as np
import scipy.sparse as sp

from turbmom import rans2d as R
from turbmom import rans2d_fast as F


def _step_solver(closure=None):
    """Small laminar backward step (Re_h 100) with a solid block, inlet and outlet."""
    xf = np.linspace(-2, 10, 49)
    yf = np.linspace(0, 2, 17)
    xc, yc = 0.5 * (xf[1:] + xf[:-1]), 0.5 * (yf[1:] + yf[:-1])
    ny = len(yc)
    solid = (xc[:, None] < 0) & (yc[None, :] < 1)
    prof = np.where(yc > 1, 4 * (yc - 1) * (2 - yc), 0.0)
    W = R.Side(np.where(yc > 1, R.INLET, R.WALL), prof, np.zeros(ny), {"nut": np.full(ny, 3e-3)})
    return R.Solver(xf, yf, 1e-2, W=W, E=R.Side.uniform(ny, R.OUTLET), S=R.Side.uniform(48, R.WALL),
                    N=R.Side.uniform(48, R.WALL), solid=solid, closure=closure)


def test_nd_order_is_permutation_and_decouples():
    s = _step_solver()
    X, Y = F.flow_positions(s)
    p = F.nd_order(X, Y, leaf=16)
    assert np.array_equal(np.sort(p), np.arange(len(X)))
    # the top-level cut separates: no matrix entry couples the two halves
    A, _ = s.assemble(cfl=50.0)
    q = X if X.max() - X.min() >= Y.max() - Y.min() else Y
    c = np.floor(np.median(q))
    lo, hi = q < c - 0.5, q > c
    C = sp.coo_matrix(A)
    assert not np.any(lo[C.row] & hi[C.col]) and not np.any(hi[C.row] & lo[C.col])


def test_fgmres_exact_preconditioner_one_iteration():
    rng = np.random.default_rng(0)
    A = sp.random(300, 300, density=0.02, random_state=1) + sp.eye(300) * 3
    A = A.tocsr()
    b = rng.standard_normal(300)
    lu = sp.linalg.splu(A.tocsc())
    x, its, ok = F.fgmres(A, b, np.zeros(300), lu.solve, 1e-10 * np.linalg.norm(b))
    assert ok and its == 1 and np.linalg.norm(A @ x - b) < 1e-9 * np.linalg.norm(b)


def test_default_path_untouched_and_fast_path_same_solution():
    a = _step_solver()
    assert a.linsolve is None
    a.solve(iters=400, tol=1e-10, anderson=5, cfl=50.0)
    b = _step_solver()
    h = F.install(b, eta=1e-2)
    b.solve(iters=400, tol=1e-10, anderson=5, cfl=50.0)
    assert h.stats()["flow"]["calls"] > 0
    assert np.max(np.abs(a.u - b.u)) < 1e-7 and np.max(np.abs(a.p - b.p)) < 1e-7
    # exact mode (eta 0) agrees as well
    c = _step_solver()
    F.install(c, eta=0)
    c.solve(iters=400, tol=1e-10, anderson=5, cfl=50.0)
    assert np.max(np.abs(a.u - c.u)) < 1e-7


def test_sa_scalar_hook_same_solution():
    sa = lambda: R.SA(cfl=3.0)  # noqa: E731
    a = _step_solver(sa())
    a.nut_relax = 0.3
    a.solve(iters=1500, tol=1e-9, anderson=8, cfl=50.0)
    b = _step_solver(sa())
    b.nut_relax = 0.3
    h = F.install(b)
    b.solve(iters=1500, tol=1e-9, anderson=8, cfl=50.0)
    assert "scalar" in h.stats()
    assert np.max(np.abs(a.st["nut"] - b.st["nut"])) / np.max(a.st["nut"]) < 1e-6
    assert np.max(np.abs(a.u - b.u)) < 1e-6
