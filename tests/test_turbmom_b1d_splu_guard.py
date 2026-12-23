"""The splu guard: the two breakdowns become "singular", everything else goes through."""
import sys
from pathlib import Path

import numpy as np
import pytest
import scipy.sparse as sp
from scipy.sparse.linalg import splu

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_free, b1d_splu_guard as G  # noqa: E402

A = sp.csc_matrix(np.array([[4.0, 1.0, 0.0], [1.0, 3.0, 1.0], [0.0, 1.0, 2.0]]))
ABORT = "failed to factorize matrix at line 413 in file ../scipy/sparse/linalg/_dsolve/SuperLU/SRC/dpanel_bmod.c\n"


def fails(exc):
    def f(*a, **k):
        raise exc
    return f


def test_a_solve_that_returns_is_superlus_own():
    b = np.arange(3.0)
    assert np.array_equal(G.guard(splu)(A).solve(b), splu(A).solve(b))


@pytest.mark.parametrize("dead", [0.0, np.nan])
def test_a_column_with_no_pivot_never_reaches_superlu(dead):
    B = A.tolil()
    B[:, 1] = np.array([[dead], [dead], [dead]])
    with pytest.raises(RuntimeError, match="singular") as e:
        G.guard(fails(AssertionError("SuperLU was called")))(B.tocsc())
    b1d_free.singular(e.value)                     # the frozen solver takes it


def test_a_partly_nan_or_infinite_matrix_is_still_handed_over():
    for v in (np.nan, np.inf):
        B = A.copy()
        B[0, 0] = v
        assert not G.no_pivot_column(B)


def test_the_factorization_breakdown_is_named_singular():
    with pytest.raises(RuntimeError, match="matrix treated as singular: failed to factorize") as e:
        G.guard(fails(RuntimeError(ABORT)))(A)
    b1d_free.singular(e.value)
    with pytest.raises(RuntimeError):              # without the guard the frozen solver lets it end the run
        b1d_free.singular(RuntimeError(ABORT))


@pytest.mark.parametrize("exc", [MemoryError(), OSError("disk full"), RuntimeError("Malloc fails for A[]."),
                                 RuntimeError("SUPERLU_MALLOC fails for marker[]"), RuntimeError("something new")])
def test_everything_else_goes_through(exc):
    with pytest.raises(type(exc)) as e:
        G.guard(fails(exc))(A)
    assert e.value is exc


def test_install_once():
    class M:
        splu = staticmethod(splu)
    m = M()
    G.install(m)
    first = m.splu
    G.install(m)
    assert m.splu is first and first.guards is splu
