"""Result 99: nut_scale option of cpflow.solve (reading A: s nu_t wherever nu_t appears). The default path must stay
bit-identical; a unit multiplier must reproduce it bit for bit; a multiplier above one must raise Couette friction."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import cpflow as CP  # noqa: E402

CASES = (dict(mode="tau", G=0.0, T1=1.0, U0=0, U2=0), dict(mode="G", G=1.0, U0=0, U2=0),
         dict(mode="G", G=0.3, U0=0, U2=1.0), dict(mode="tau", G=0.0, T1=1.0, U0=0, U2=0, cap="none"))


def test_nut_scale_default_bit_identical():
    for kw in CASES:
        a = CP.solve(550.0, n=300, ret=550.0, **kw)
        b = CP.solve(550.0, n=300, ret=550.0, nut_scale=None, **kw)
        c = CP.solve(550.0, n=300, ret=550.0, nut_scale=lambda y: np.ones_like(y), **kw)
        for q in ("U", "k", "nut", "tau"):
            assert np.array_equal(a[q], b[q]) and np.array_equal(a[q], c[q])


def test_nut_scale_raises_couette_friction():
    kw = dict(mode="tau", G=0.0, T1=1.0, U0=0, U2=0, n=400, ret=509.0, cap="none")
    a = CP.solve(509.0, **kw)
    b = CP.solve(509.0, nut_scale=lambda y: 1.0 + 0.3 * np.clip((y - 0.35) / 0.1, 0, 1), **kw)
    assert b["U"][-1, 0] < a["U"][-1, 0]          # T1 = 1 fixed: higher nu_t, smaller wall-speed difference
