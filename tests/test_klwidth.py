"""R87: the constant-free width W of src/turbmom/klwidth.py reduces to h/2 (channel), R/3 (pipe) and h/2 on both
sides of a very thin-curvature annulus; the channel solve is grid-converged."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import numpy as np
from turbmom import klwidth as K


def test_widths_and_convergence():
    a = K.solve("channel", 1000.0, "tau", n=600)
    assert np.allclose(a["W"], (0.5, 0.5), rtol=1e-6)
    b = K.solve("channel", 1000.0, "tau", n=1200)
    assert abs(a["Ub_plus"] / b["Ub_plus"] - 1) < 1e-3
    p = K.solve("pipe", 1000.0, "tau", n=600)
    assert abs(p["W"][0] - 1 / 3) < 1e-12 and abs(p["tw"][0] - 1) < 1e-9
    r = K.solve("annulus", 2500.0, "bulk", n=800, ri=190.0)
    assert np.allclose(r["W"], (0.5, 0.5), rtol=5e-3) and r["converged"]
