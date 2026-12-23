"""The rotation/curvature side columns (turbmom.b1d_rc): the block leaves the frozen solver as it was, straight flows
are untouched, and the factor has its limits."""
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
import scipy.sparse as sp

from turbmom import b1d, b1d_rc

ROOT = Path(__file__).resolve().parents[1]


def test_frozen_solver_is_restored():
    before = b1d.Problem, b1d.setup, b1d.outputs, b1d.splu
    with pytest.raises(RuntimeError):
        with b1d_rc.corrected():
            assert b1d.Problem is b1d_rc.RCProblem
            raise RuntimeError
    assert (b1d.Problem, b1d.setup, b1d.outputs, b1d.splu) == before


@pytest.mark.parametrize("model", b1d_rc.MODELS)
def test_straight_channel_bit_identical(model):
    case = dict(flow="channel", Re_tau=395, utau=1.0)
    a = b1d.refine(b1d.setup(case), model, 100, n0=100)
    with b1d_rc.corrected():
        b = b1d.refine(b1d.setup(case), model, 100, n0=100)
    assert a.converged and b.converged
    assert all(np.array_equal(a.F[k], b.F[k]) for k in a.F)


def test_factor_limits():
    one = np.ones(1)
    assert b1d_rc.factor("sa", one, one, 0 * one)[0] == 1.0                      # straight shear
    assert b1d_rc.factor("sa", 0 * one, 2 * one, 0 * one)[0] == -1.0             # solid-body rotation
    assert b1d_rc.factor("sst", 0 * one, 2 * one, 0 * one, one)[0] == 0.0
    assert b1d_rc.factor("sst", one, one, -10 * one, one)[0] == 1.25


def test_no_column_for_k_omega_or_other_families():
    with b1d_rc.corrected(), pytest.raises(ValueError):
        b1d.Problem(b1d.setup(dict(flow="channel", Re_tau=395, utau=1.0)), "kw", 50)
    with pytest.raises(ValueError):
        b1d_rc.run_case({}, [dict(family="F1")], "sa")


def breakdown(text):
    def raises(*args, **kw):
        raise RuntimeError(text)
    return raises


def test_non_finite_matrix_is_singular_and_not_factorised(monkeypatch):
    monkeypatch.setattr(b1d_rc, "_splu", breakdown("SuperLU must not be called"))
    with pytest.raises(RuntimeError, match="singular: non-finite") as seen:
        b1d_rc.guarded_splu(sp.csc_matrix(np.diag([1.0, np.nan])))
    assert b1d.numerical_failure(seen.value)


def test_factorisation_error_is_singular_and_others_pass(monkeypatch):
    A = sp.csc_matrix(np.eye(2))
    monkeypatch.setattr(b1d_rc, "_splu", breakdown("failed to factorize matrix at line 413 in file dpanel_bmod.c"))
    with pytest.raises(RuntimeError) as seen:
        b1d_rc.guarded_splu(A)
    assert b1d.numerical_failure(seen.value)
    monkeypatch.setattr(b1d_rc, "_splu", breakdown("something else"))
    with pytest.raises(RuntimeError, match="something else") as seen:
        b1d_rc.guarded_splu(A)
    assert not b1d.numerical_failure(seen.value)


@pytest.mark.parametrize("model", b1d_rc.MODELS)
def test_breakdown_is_a_failed_iteration(model, monkeypatch):
    """Newton reports no convergence, the march shortens its step and gives up, and nothing is raised."""
    monkeypatch.setattr(b1d_rc, "_splu", breakdown("failed to factorize matrix at line 413 in file dpanel_bmod.c"))
    with b1d_rc.corrected():
        P = b1d.Problem(b1d.setup(dict(flow="channel", Re_tau=395, utau=1.0)), model, 50)
        F, g = P.start(1.0)
        assert P.newton(F, g) == (False, 0)
        assert P.march(F, g, maxit=50) is False


@pytest.mark.parametrize("first,then", [("b1d_ke", "b1d_rc"), ("b1d_rc", "b1d_ke")])
def test_either_import_order_with_k_epsilon(first, then):
    """b1d_ke replaces b1d.Problem when imported; the column keeps the frozen class either way."""
    code = (f"from turbmom import {first}; from turbmom import {then}; from turbmom import b1d, b1d_rc, b1d_ke\n"
            "assert b1d_rc._Problem is b1d_ke._Frozen\n"
            "with b1d_rc.corrected():\n    assert b1d.Problem is b1d_rc.RCProblem\n"
            "assert b1d.Problem is b1d_ke._problem\n")
    subprocess.run([sys.executable, "-c", code], check=True, cwd=ROOT, env=dict(os.environ, PYTHONPATH=str(ROOT / "src")))
