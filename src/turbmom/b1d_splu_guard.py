"""SuperLU's two breakdowns on the free-shear solves, reported as the singular matrix the frozen solvers already handle.

Ruled on: reports/turbmom_ops/judge/b1d_splu_guard_gate.md (go with conditions); reports/turbmom_ops/b1d/splu_breakdown.md.
It does not remove every segfault: a pivot that vanishes during elimination still reaches SuperLU.

A column with no pivot (every entry zero or NaN) makes SuperLU record "singular" and factorize on with a broken
structure: it then raises "Factor is exactly singular", or "failed to factorize matrix" (its guard before a triangular
solve), or segfaults, depending on what lies in memory.  `guard(splu)`:
  - does not hand such a matrix to SuperLU (raised as singular);
  - turns "failed to factorize matrix" from any other matrix into the same.
Every other exception (memory, disk, unknown) goes through unchanged, and a solve that returns is SuperLU's own.
b1d.py and b1d_free.py are not edited: `install(module)` replaces the module's `splu`, as b1d_rc does for b1d
(that one refuses every non-finite entry; this one hands infinities over, on which SuperLU returns)."""
import numpy as np

BREAKDOWN = "failed to factorize matrix"


def no_pivot_column(A) -> bool:
    """does the sparse matrix have a column with no entry that is nonzero and not NaN?  (An infinite entry counts as a
    pivot: SuperLU returns on such matrices, and this guard changes nothing that returns.)"""
    A = A.tocsc()
    pivot = (A.data != 0) & ~np.isnan(A.data)
    return bool((np.diff(np.r_[0, np.cumsum(pivot)][A.indptr]) == 0).any())


def guard(splu):
    def guarded(A, *args, **kw):
        if no_pivot_column(A):
            raise RuntimeError("matrix treated as singular: a column with no pivot")
        try:
            return splu(A, *args, **kw)
        except RuntimeError as exc:
            if BREAKDOWN in str(exc):
                raise RuntimeError(f"matrix treated as singular: {exc}") from exc
            raise

    guarded.guards = splu
    return guarded


def install(*modules):
    """replace `splu` in each module, once."""
    for m in modules:
        if not hasattr(m.splu, "guards"):
            m.splu = guard(m.splu)
