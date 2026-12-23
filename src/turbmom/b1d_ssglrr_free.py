"""SSG/LRR-omega free shear with a march in which only the transport equations carry a time derivative.

The equations and the procedure are those of b1d_ssglrr_layers.py (unchanged). Its damped iteration puts 1/dt on every
equation, so also on the algebraic ones (momentum, F), and each equation is paired with the unknown it is stored under.
Here 1/dt stands on the four omega and normal-stress equations and on the shear-stress equation, paired with its own
unknown; momentum, F and the wake's constraint are solved exactly in every step. See b1d/rsm_free_shear.md.

Only the cases outside frozen_inputs.json are accepted. Nothing here prints S or a width.
"""
from contextlib import contextmanager

import numpy as np
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import splu

from . import b1d_ssglrr_layers as L

OFF_ROWS = ("round_wake", "mixing_r03")


def mass(prob):
    """1 where the time derivative of an unknown (column) stands in an equation (row)."""
    n, nv, mix = prob.n, prob.NV, prob.kind == "mixing"
    pairs = [(nv * i + v, nv * i + v) for i in range(n) for v in (2, 3, 4, 6)]
    if mix:
        pairs += [(nv * i + 5, nv * i + 5) for i in range(n - 1)]
    else:                                          # the shear equation of face j is stored in row (j, f)
        pairs += [(nv * j, nv * (j - 1) + 5) for j in range(1, n)]
    rows, cols = zip(*pairs)
    return csc_matrix((np.ones(len(rows)), (rows, cols)), shape=(n * nv, n * nv))


def march(prob, q, tol=1e-9, max_iter=1500, dt0=0.05, cap=1e3):
    """(q, info). Backward Euler, one Newton step each, the step length following the relative change."""
    q = np.array(q, float, order="C")
    M, dt, g0 = mass(prob), dt0, prob.g.copy()
    for it in range(1, max_iter + 1):
        sc = prob.scale(q)
        r = prob.residual(q)
        lu = splu((M / dt - prob.jacobian(q, r, sc)).tocsc())
        dq = lu.solve(r.ravel())
        dg = np.zeros(prob.g.size)
        if prob.g.size:
            B, E, D, C0 = prob.borders(q, r, sc)
            X = lu.solve(B)
            dg = np.linalg.solve(D + E @ X, -C0 - E @ dq)
            dq = dq + X @ dg
        dq = dq.reshape(q.shape)
        change = float(np.max(np.abs(dq) / (np.abs(q) + 100 * sc)))
        if not np.isfinite(change):
            dt *= 0.3
            if dt < 1e-10:
                break
            continue
        w = min(1.0, 0.3 / max(change, 1e-30))
        q = prob.limit(q + w * dq, q)
        prob.g = prob.g + w * dg
        if change < tol and dt > 50:
            return q, dict(converged=True, iters=it)
        dt = min(cap, max(1e-4, dt * min(max(0.1 / max(change, 1e-30), 0.5), 1.5)))
    prob.g = g0
    return q, dict(converged=False, iters=max_iter)


class Marched(L.FreeShear):
    def robust(self, q, tol=1e-9, T=1.0):
        return march(self, q, tol=tol)


@contextmanager
def marched():
    """b1d_ssglrr_layers' free-shear procedure with this march in place of its iteration."""
    original = L.FreeShear
    L.FreeShear = Marched
    try:
        yield L
    finally:
        L.FreeShear = original


def run(flow, factor, n=100, **kw):
    if flow not in OFF_ROWS:
        raise ValueError(f"{flow}: only {', '.join(OFF_ROWS)} are solved here; the others are frozen inputs")
    with marched():
        return L.free_run(flow, factor, n=n, **kw)


def refine(o, n, tol=1e-9):
    with marched():
        return L.free_refine(o, n, tol=tol)
