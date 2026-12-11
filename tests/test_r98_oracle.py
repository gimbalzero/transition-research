"""Result 98: oracle dissipation length option of cpflow.solve. Default path must stay bit-identical; an oracle that
returns D7's own undamped dissipation length (2 x blend(1.43 y, cap)) must reproduce the default solve."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import cpflow as CP  # noqa: E402
from turbmom.klwidth import LW7, blend  # noqa: E402


def test_oracle_default_bit_identical():
    for kw in (dict(mode="tau", G=0.0, T1=1.0, U0=0, U2=0), dict(mode="G", G=1.0, U0=0, U2=0),
               dict(mode="G", G=0.3, U0=0, U2=1.0)):
        a = CP.solve(550.0, n=300, ret=550.0, **kw)
        b = CP.solve(550.0, n=300, ret=550.0, oracle=None, **kw)
        assert np.array_equal(a["U"], b["U"]) and np.array_equal(a["k"], b["k"])


def test_oracle_reproducing_d7_matches_default():
    for kw, cap in ((dict(mode="tau", G=0.0, T1=1.0, U0=0, U2=0), 1.0),    # pure Couette: W = 1 per region
                    (dict(mode="G", G=1.0, U0=0, U2=0), 0.5)):            # channel: W = int(1 - s) ds = 1/2
        a = CP.solve(550.0, n=400, ret=550.0, **kw)
        b = CP.solve(550.0, n=400, ret=550.0, oracle=lambda y, c=cap: 2.0 * blend(LW7 * y, c, 2.0), **kw)
        assert np.max(np.abs(b["U"] - a["U"])) < 1e-8 * np.max(np.abs(a["U"]) + 1)
        assert np.max(np.abs(b["k"] - a["k"])) < 1e-8 * np.max(a["k"])


def test_oracle_longer_length_raises_couette_friction():
    a = CP.solve(509.0, mode="tau", G=0.0, T1=1.0, U0=0, U2=0, n=400, ret=509.0)
    b = CP.solve(509.0, mode="tau", G=0.0, T1=1.0, U0=0, U2=0, n=400, ret=509.0, oracle=lambda y: 2 * LW7 * y)
    assert b["U"][-1, 0] < a["U"][-1, 0]          # no outer cap -> more mixing -> lower wall velocity at fixed tau_w


def test_oracle_rejects_eps_cap():
    try:
        CP.solve(550.0, mode="G", G=1.0, U0=0, U2=0, n=200, ret=550.0, eps_cap=1.0, oracle=lambda y: 2.86 * y)
    except ValueError:
        return
    raise AssertionError("oracle with eps_cap must be rejected")
