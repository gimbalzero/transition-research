"""Result 90: the self-consistent geometric factor (kl["G"] = "self") is off by default, leaves plane flows
bit-identical to Result 74, and reproduces D18's exact pipe value."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import sigma as SG  # noqa: E402

KL = dict(C=0.1374, CD=0.8371, sk=1.0)


def test_plane_bit_identical():
    for kind in ("plane_jet", "plane_wake"):
        a = SG.similarity(kind, closure="kl", kl=KL, L=8.0, n=401, iters=300, inner=50, tol=1e-10)
        b = SG.similarity(kind, closure="kl", kl={**KL, "G": "self"}, L=8.0, n=401, iters=300, inner=50, tol=1e-10)
        assert a["S"] == b["S"] and np.array_equal(a["K"], b["K"]) and np.array_equal(a["N"], b["N"])
        assert "G" not in b


def test_round_jet_option_acts_and_default_off():
    a = SG.similarity("round_jet", closure="kl", kl=KL, L=20.0, n=401, iters=300, inner=50, tol=1e-10)
    b = SG.similarity("round_jet", closure="kl", kl={**KL, "G": "self"}, L=20.0, n=401, iters=300, inner=50, tol=1e-10)
    assert "G" not in a and 0.8 < b["G"] < 0.95 and b["S"] < a["S"]


def test_geom_factor_pipe_exact():
    y = np.linspace(0, 1, 20001)
    assert abs(SG.geom_factor(y, y) - 2 / 3) < 1e-6
