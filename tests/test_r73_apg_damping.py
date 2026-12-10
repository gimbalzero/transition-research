"""Result 73: the adverse-gradient damping option leaves favourable / zero-gradient wall flows bit-identical."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import sigma as SG  # noqa: E402

ON = dict(closure="principle", const={"Bp_adv": 7.1 * 2.9})


def _par(tau_fn, upper, **kw):
    s = np.linspace(0, 1, 301); y = 1 - np.cos(np.pi * s / (2 if upper == "symmetry" else 1))
    tau = tau_fn(y)
    a = SG.parallel(y, tau, 1 / 550.0, upper, None, closure="principle")["U"]
    b = SG.parallel(y, tau, 1 / 550.0, upper, None, **ON)["U"]
    return a, b


def test_channel_bit_identical():
    a, b = _par(lambda y: 1 - y, "symmetry")
    assert np.array_equal(a, b)


def test_couette_and_cp_bit_identical():
    a, b = _par(lambda y: np.ones_like(y), "wall")
    assert np.array_equal(a, b)
    a, b = _par(lambda y: 1.0 - 0.64 * y, "wall")      # Couette-Poiseuille, stress sign change inside the gap
    assert np.array_equal(a, b)


def test_adverse_wall_changes_length():
    y = np.linspace(0, 1, 50)
    l0 = SG.length(y, np.ones(50), y * 500, y, np.full(50, SG.INF))
    l1 = SG.length(y, np.ones(50), y * 500, y, np.full(50, SG.INF), const={"Bp_adv": 20.59}, pplus=0.01)
    assert np.all(l1[1:] > l0[1:])
