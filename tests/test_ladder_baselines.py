"""Test-ladder baselines: src/turbmom/baselines.py (textbook damped mixing length, bare floor) and the sigma option
ladder=dict(rule=...) that uses them (validation/turbmom_ladder.py); defaults unchanged."""
import ast
from pathlib import Path

import numpy as np

from turbmom import baselines as BL
from turbmom import sigma as SG

ROOT = Path(__file__).resolve().parents[1]


def test_baselines_share_no_constant_with_the_principle():
    src = (ROOT / "src/turbmom/baselines.py").read_text()
    tree = ast.parse(src)
    mods = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)} | \
           {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    assert mods <= {"__future__", "numpy"}, mods                    # no principle, no sigma
    assert BL.TEXTBOOK == dict(kappa=0.41, A=26.0, lam_w=0.09, lam_plane=0.125, lam_axi=0.11)


def test_textbook_wall_length_is_van_driest_capped():
    y = np.linspace(0, 1, 2001); nu = 1e-3; tw = 1.0
    dwp = y * np.sqrt(tw) / nu
    l = BL.parallel_length("textbook", y, dwp, y, "symmetry")
    ref = np.minimum(0.41 * y * (1 - np.exp(-dwp / 26.0)), 0.09 * 1.0)
    assert np.allclose(l, ref, rtol=0, atol=1e-15)
    l2 = BL.parallel_length("textbook", np.minimum(y, 1 - y), dwp, y, "wall")   # two walls: delta = half-gap
    assert np.isclose(l2.max(), 0.09 * 0.5)


def test_free_shear_length_is_constant_lambda_y_G():
    xi = np.linspace(0, 4, 4001); f = np.exp(-np.log(2) * xi**2)  # f(1) = 1/2
    x10 = np.sqrt(np.log(10) / np.log(2))                           # f = 0.1
    L = BL.similarity_length("textbook", xi, f, False)
    assert np.allclose(L, 0.125 * x10, rtol=1e-6)
    assert np.allclose(BL.similarity_length("textbook", xi, f, True), 0.11 * x10, rtol=1e-6)
    y = np.linspace(-1, 1, 4001); r = 0.5; u = r + (1 - r) * 0.5 * (1 + np.tanh(y / 0.1))
    l = BL.march_length("textbook", y, u, "stream", r, 1.0, 1e-7, None, False)
    w = 0.1 * 2 * np.arctanh(0.8)                                   # 10-90% width of the tanh profile
    assert np.allclose(l, 0.125 * w, rtol=1e-5)


def test_boundary_layer_cap_uses_delta99():
    y = np.linspace(0, 2, 4001); u = np.minimum(y, 1.0) ** (1 / 7)
    l = BL.march_length("textbook", y, u, "wall", 0.0, 1.0, 1e-4, 1.0, False)
    assert np.isclose(l.max(), 0.09 * 0.99 ** 7, rtol=1e-3)


def test_option_absent_leaves_the_solvers_unchanged():
    yp = np.concatenate([[0.0], np.geomspace(0.05, 550, 300)]); tau = 1 - yp / 550
    a = SG.parallel(yp, tau, 1.0, "symmetry", None, closure="principle")
    b = SG.parallel(yp, tau, 1.0, "symmetry", None, closure="principle", ladder=None)
    assert np.array_equal(a["U"], b["U"])
    c = SG.parallel(yp, tau, 1.0, "symmetry", None, closure="principle", ladder=dict(rule="textbook"))
    assert not np.array_equal(a["U"], c["U"])
    assert np.allclose(c["l"], BL.parallel_length("textbook", yp, yp, yp, "symmetry"))


def test_old_length_options_still_neutral():
    rng = np.random.default_rng(2)
    n = 50
    a = (rng.uniform(0, 100, n), rng.uniform(0, 1.5, n), rng.uniform(0, 1e4, n), rng.uniform(0, 50, n),
         rng.uniform(0, 50, n), 1.0, 1.0)
    base = SG.length(*a)
    assert np.array_equal(SG.length(*a, const=dict(damp=True)), base)
    assert np.array_equal(SG.length(*a, const=dict(outer_fac=None)), base)
