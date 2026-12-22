"""Launder-Sharma yardstick (src/turbmom/b1d_ke.py): it adds a model and leaves the frozen ones alone."""
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "validation")]
import turbmom_b1d_ke_mms as mms  # noqa: E402
from turbmom import b1d, b1d_ke  # noqa: E402


def test_other_models_get_the_frozen_problem():
    su = b1d.setup(dict(flow="channel", Re_tau=300))
    for model in b1d.MODELS:
        assert type(b1d.Problem(su, model, 20)) is b1d_ke._Frozen
    assert type(b1d.Problem(su, "ke", 20)) is b1d_ke.KEProblem


def test_rough_walls_have_no_form():
    su = b1d.setup(dict(flow="rough_pipe", Re_D=5e5, r_over_k=45))
    with pytest.raises(NotImplementedError):
        b1d.Problem(su, "ke", 20)


def test_damping_at_the_wall_and_far_from_it():
    assert b1d_ke.f_mu(np.array([0.0]))[0] == pytest.approx(np.exp(-3.4))
    assert b1d_ke.f_2(np.array([0.0]))[0] == pytest.approx(0.7)
    assert b1d_ke.f_2(np.array([1e6]))[0] == 1.0


def test_manufactured_solution_is_second_order():
    name, su, kind, amp = next(c for c in mms.cases() if c[0] == "swirling pipe low")
    fields = mms.fields(kind, su.x0, su.x1, amp)
    coarse, fine = (mms.run(su, fields, n) for n in (100, 200))
    assert coarse[0] and fine[0]
    for v in fine[1]:
        assert np.log2(coarse[1][v] / fine[1][v]) > 1.8, (name, v)


def test_momentum_without_eddy_viscosity_is_the_frozen_laminar_one():
    """baseline_ke.md section 11: why the frozen laminar check is inherited."""
    for case in (dict(flow="channel", Re_tau=300), dict(flow="annulus", alpha=0.3, R_b=8000),
                 dict(flow="curved_channel", Re_b=30000, R=5.0)):
        su = b1d.setup(case)
        lam, ke = b1d.Problem(su, "lam", 40), b1d.Problem(su, "ke", 40)
        fields, g = ke.start(1.0)
        ke.eddy = lambda F, rho, mu, S, W: (np.zeros(ke.n), {})
        mean = {name: fields[name] for name in lam.names}
        a, b = lam.residual(mean, dict(g)), ke.residual(fields, dict(g))
        for j, name in enumerate(lam.names):
            assert np.array_equal(a[:, j], b[:, ke.names.index(name)]), (case["flow"], name)
