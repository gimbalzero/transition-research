"""The rotation/curvature side columns (turbmom.b1d_rc): the block leaves the frozen solver as it was, straight flows
are untouched, and the factor has its limits."""
import numpy as np
import pytest

from turbmom import b1d, b1d_rc


def test_frozen_solver_is_restored():
    before = b1d.Problem, b1d.setup, b1d.outputs
    with pytest.raises(RuntimeError):
        with b1d_rc.corrected():
            assert b1d.Problem is b1d_rc.RCProblem
            raise RuntimeError
    assert (b1d.Problem, b1d.setup, b1d.outputs) == before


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
