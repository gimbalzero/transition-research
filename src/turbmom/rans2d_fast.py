"""Faster linear algebra for the Cartesian 2-D RANS solver (src/turbmom/rans2d.py). Infrastructure only.

The default solver factorises every linear system (coupled u-v-p and each turbulence scalar) from scratch with
SuperLU (COLAMD ordering) in every outer iteration. This module provides an optional replacement, installed
through the solver's linear-solver hook ``Solver.linsolve``:

    from turbmom import rans2d, rans2d_fast
    s = rans2d.Solver(...)
    rans2d_fast.install(s)               # inexact lagged-LU GMRES (default eta 1e-3)
    s.solve(...)

What it does (per linear system kind: the coupled flow system and each scalar map separately):

1. Nested-dissection ordering of the unknowns computed once from their grid positions (geometric recursive
   bisection; separators are the unknowns within half a cell of the cut, which decouples the two halves for
   the MAC stencil). SuperLU then factorises the permuted matrix with its own ordering switched off and a
   small pivot threshold, which keeps fill near the nested-dissection value.
2. The LU factors are reused across outer iterations as a preconditioner for restarted GMRES on the current
   matrix, started from the current state. The matrix is refactorised when GMRES needed more than
   ``kmax`` iterations or did not converge within ``maxiter``.
3. The solve is inexact: GMRES stops when the residual of the linear system has dropped by the factor
   ``eta`` from its value at the current state. Because the start vector is the current state, that initial
   residual is the residual of the discrete steady equations (the pseudo-time term vanishes there), so a
   converged outer iteration satisfies exactly the same discrete equations as the default path. Only the
   path to the fixed point changes. ``eta=0`` (or tiny) gives an exact solve each iteration.

The converged state agrees with the default path to the outer tolerance (checked in
validation/turbmom_rans2d_fast.py), not bit-for-bit.

Robustness. The outer iteration (SA with Anderson acceleration at a large momentum CFL) is not unconditionally
stable: on some rounding paths the explicit cb2 |grad nu~|^2 source of the SA step grows without bound and the
state diverges, on either linear-solver path (reports/turbmom_ops/rans2d.md). install() therefore also switches on
the divergence guard of rans2d.Solver.solve (reset to the best iterate, Anderson history cleared, error after
repeated resets). A linear system with non-finite entries raises FloatingPointError (the guard's signal) instead
of SuperLU's misleading "exactly singular"; a finite matrix that the nested-dissection LU cannot pivot is solved
with the default path's direct solver.
"""
import time

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla


def nd_order(X, Y, leaf=64):
    """Geometric nested-dissection permutation of points (X, Y) given in half-cell index units (cell centres
    at integers, faces at half-integers). Unknowns with c - 0.5 <= q <= c form the separator of a cut at the
    cell-centre line q = c; for stencils of reach <= 1 cell this decouples q < c - 0.5 from q > c."""
    X, Y = np.asarray(X, float), np.asarray(Y, float)
    out = []                                          # post-order: both halves first, then the separator

    def rec(idx):
        if len(idx) <= leaf:
            out.append(idx)
            return
        x, y = X[idx], Y[idx]
        q = x if (x.max() - x.min()) >= (y.max() - y.min()) else y
        c = np.floor(np.median(q))
        lo, hi = q < c - 0.5, q > c
        if not lo.any() or not hi.any():
            out.append(idx)
            return
        rec(idx[lo])
        rec(idx[hi])
        out.append(idx[~lo & ~hi])

    rec(np.arange(len(X)))
    p = np.concatenate(out) if out else np.zeros(0, int)
    assert len(p) == len(X)
    return p


def flow_positions(s):
    """Positions of the coupled unknowns [u, v, p] of a rans2d.Solver in half-cell index units."""
    X = np.concatenate([s.mu.pos[:, 0] - 0.5, s.mv.pos[:, 0], s.mp.pos[:, 0]])
    Y = np.concatenate([s.mu.pos[:, 1], s.mv.pos[:, 1] - 0.5, s.mp.pos[:, 1]])
    return X, Y


def scalar_positions(s):
    I, J = np.meshgrid(np.arange(s.nx), np.arange(s.ny), indexing="ij")
    return I.ravel(), J.ravel()


def fgmres(A, b, x0, prec, atol, restart=40, maxiter=40):
    """Right-preconditioned restarted GMRES (modified Gram-Schmidt) on the true residual ||b - A x||.
    Returns (x, iterations, converged)."""
    x = x0.copy()
    its = 0
    while its < maxiter:
        r = b - A @ x
        beta = np.linalg.norm(r)
        if beta <= atol:
            return x, its, True
        m = min(restart, maxiter - its)
        V = np.empty((m + 1, len(b)))
        Z = np.empty((m, len(b)))
        H = np.zeros((m + 1, m))
        V[0] = r / beta
        g = np.zeros(m + 1)
        g[0] = beta
        cs, sn = np.zeros(m), np.zeros(m)
        k = 0
        for k in range(m):
            Z[k] = prec(V[k])
            w = A @ Z[k]
            for i in range(k + 1):
                H[i, k] = w @ V[i]
                w -= H[i, k] * V[i]
            H[k + 1, k] = np.linalg.norm(w)
            if H[k + 1, k] > 0:
                V[k + 1] = w / H[k + 1, k]
            for i in range(k):                        # apply the earlier Givens rotations
                t = cs[i] * H[i, k] + sn[i] * H[i + 1, k]
                H[i + 1, k] = -sn[i] * H[i, k] + cs[i] * H[i + 1, k]
                H[i, k] = t
            d = np.hypot(H[k, k], H[k + 1, k])
            cs[k], sn[k] = (H[k, k] / d, H[k + 1, k] / d) if d > 0 else (1.0, 0.0)
            H[k, k] = d
            H[k + 1, k] = 0.0
            g[k + 1] = -sn[k] * g[k]
            g[k] = cs[k] * g[k]
            its += 1
            if abs(g[k + 1]) <= atol or H[k, k] == 0:
                break
        kk = k + 1
        yk = np.linalg.solve(np.triu(H[:kk, :kk]) + np.diag((np.diag(H[:kk, :kk]) == 0) * 1.0), g[:kk])
        x = x + yk @ Z[:kk]
        if not np.all(np.isfinite(x)):
            return x, its, False
    r = b - A @ x
    return x, its, bool(np.linalg.norm(r) <= atol * 1.0000001)


class LaggedLU:
    """Inexact GMRES with reused (lagged) nested-dissection LU factors as the preconditioner."""

    def __init__(self, perm, eta=1e-3, kmax=12, maxiter=40, restart=40, pivot=0.01):
        self.perm = perm
        self.eta, self.kmax, self.maxiter, self.restart, self.pivot = eta, kmax, maxiter, restart, pivot
        self.lu = None
        self.refactor = True
        self.stats = dict(calls=0, factors=0, gmres_its=0, fallbacks=0, direct=0, t_factor=0.0, t_gmres=0.0)

    def _factor(self, Ap):
        """Nested-dissection LU of the permuted matrix. Returns False (factors dropped) when SuperLU finds no
        pivot under the natural ordering and the small pivot threshold; the caller then solves directly."""
        t = time.time()
        try:
            self.lu = spla.splu(Ap, permc_spec="NATURAL", diag_pivot_thresh=self.pivot)
        except RuntimeError:                  # "Factor is exactly singular" under this ordering
            self.lu, self.refactor = None, True
            return False
        finally:
            self.stats["t_factor"] += time.time() - t
        self.stats["factors"] += 1
        self.refactor = False
        return True

    def _direct(self, A, b):
        """The default path's solve (SuperLU with COLAMD ordering and partial pivoting) of the current system."""
        self.stats["direct"] += 1
        return spla.spsolve(sp.csc_matrix(A), b)

    def __call__(self, A, b, x0):
        p = self.perm
        st = self.stats
        st["calls"] += 1
        A = sp.csc_matrix(A)
        if not (np.all(np.isfinite(A.data)) and np.all(np.isfinite(b))):
            # a non-finite system has no meaningful solution (SuperLU reports it as exactly singular): the outer
            # iteration has diverged; say so (rans2d.Solver.solve(guard=...) catches this and resets)
            raise FloatingPointError(f"rans2d_fast: non-finite linear system ({A.shape[0]} unknowns)")
        Ap = A[p][:, p].tocsc()
        bp = b[p]
        if self.refactor or self.lu is None or self.eta <= 0:
            if not self._factor(Ap):
                return self._direct(A, b)
            if self.eta <= 0:                 # exact mode: fresh factors and a direct solve every call
                y = self.lu.solve(bp)
                x = np.empty_like(y)
                x[p] = y
                return x
        y0 = x0[p]
        Ar = Ap.tocsr()                       # faster products than CSC
        r0 = np.linalg.norm(bp - Ar @ y0)
        if r0 == 0.0:
            return x0.copy()
        t = time.time()
        y, nit, ok = fgmres(Ar, bp, y0, self.lu.solve, max(self.eta, 1e-14) * r0, self.restart, self.maxiter)
        st["t_gmres"] += time.time() - t
        st["gmres_its"] += nit
        if not ok or not np.all(np.isfinite(y)):
            # stale factors: refactorise on the current matrix and solve directly
            st["fallbacks"] += 1
            if not self._factor(Ap):
                return self._direct(A, b)
            y = self.lu.solve(bp)
        elif nit > self.kmax:
            self.refactor = True
        x = np.empty_like(y)
        x[p] = y
        return x


class FastLinear:
    """The hook object installed as Solver.linsolve: one LaggedLU per system kind (flow, each scalar map)."""

    def __init__(self, solver, eta=1e-3, eta_scalar=None, leaf=64, **kw):
        self.s = solver
        self.eta = eta
        self.eta_scalar = eta if eta_scalar is None else eta_scalar
        self.leaf, self.kw = leaf, kw
        self.solvers = {}

    def __call__(self, A, b, x0, tag):
        key = "flow" if isinstance(tag, str) and tag == "flow" else id(tag)
        if key not in self.solvers:
            if key == "flow":
                perm = nd_order(*flow_positions(self.s), leaf=self.leaf)
                self.solvers[key] = LaggedLU(perm, eta=self.eta, **self.kw)
            else:
                perm = nd_order(*scalar_positions(self.s), leaf=self.leaf)
                self.solvers[key] = LaggedLU(perm, eta=self.eta_scalar, **self.kw)
        return self.solvers[key](A, b, x0)

    def stats(self):
        return {("flow" if k == "flow" else "scalar"): v.stats for k, v in self.solvers.items()}


def install(solver, guard=True, **kw):
    """Attach the fast linear solver to a rans2d.Solver (sets solver.linsolve) and return the hook object.
    guard: also switch on the divergence guard of rans2d.Solver.solve (True: its default settings, a dict: those
    settings, False: leave solver.guard as it is). The guard never changes a run in which it does not fire."""
    solver.linsolve = FastLinear(solver, **kw)
    if guard is not False and solver.guard is None:
        solver.guard = {} if guard is True else dict(guard)
    return solver.linsolve
