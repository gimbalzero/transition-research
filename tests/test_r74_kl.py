"""Result 74: the new closure 'kl' is off by default; existing closures are bit-identical to the pre-R74 code
(reference values computed with sigma.py at commit 5de0646)."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import sigma as SG  # noqa: E402


def test_default_paths_unchanged():
    assert SG.similarity.__defaults__ is not None
    a = SG.similarity("plane_jet", closure="principle", n=401, iters=200)
    # frozen on one CPU; relative 1e-12 absorbs last-bit differences between CPUs (see test_r91_normal_stress)
    assert abs(a["S"] / 0.18142496441033593 - 1) <= 1e-12
    b = SG.similarity("plane_jet", closure="komega", n=401, iters=200)
    assert abs(b["S"] / 0.10660797438293884 - 1) <= 1e-12


def test_kl_plane_wake_calibration():
    r = SG.similarity("plane_wake", closure="kl", kl=dict(C=0.1374, CD=0.8371, sk=1.0), L=8.0, n=1001,
                      iters=3000, inner=100, tol=1e-10)
    assert abs(r["S"] / 0.085 - 1) < 0.01 and abs(np.sqrt(r["K"].max()) / 0.38 - 1) < 0.01
