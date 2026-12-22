"""ASBM yardstick column (src/turbmom/b1d_asbm.py): the closure's log-layer state and the refusal of frozen rows."""
import numpy as np
import pytest

from turbmom import b1d_asbm as B


def test_log_layer_state_of_the_report():
    """TF-85 eq. 3.68-3.69 and 4.69: r12 = -0.15 with P/eps = 1."""
    s = B.closure(1 / 0.3, 1 / 0.3, 0.0, 1.0, 1.0)
    assert float(s["r12"]) == pytest.approx(-0.1468, abs=2e-4)
    assert float(s["r11"]) == pytest.approx(0.507, abs=2e-3)
    assert float(s["r11"] + s["r22"] + s["r33"]) == pytest.approx(1.0, abs=1e-12)


def test_wall_state_has_no_normal_velocity():
    s = B.closure(2.0, 2.0, 0.0, 1.0, 0.0)  # psi = 1 - Phi = 0
    assert float(s["r22"]) == 0.0 and float(s["r12"]) == 0.0


@pytest.mark.parametrize("flow, inputs", [("channel", dict(Re_tau=186.33725)), ("couette", dict(Re_c=3000.018409551063)),
                                          ("pipe", dict(Re_D=17000.0))])
def test_frozen_rows_are_refused(flow, inputs):
    with pytest.raises(RuntimeError, match="frozen"):
        B.solve(flow, **inputs)


def test_channel_solves():
    r = B.solve("channel", n=100, Re_tau=700.0)
    assert r["converged"]
    assert r["out"]["Ub_plus"] == pytest.approx(18.78, abs=0.05)
    assert np.isfinite(r["x"]).all()
