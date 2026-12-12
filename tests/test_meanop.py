"""Smoke tests for src/turbmom/meanop.py (linear-operator diagnostics shared from the stability line, D49)."""
import numpy as np

from turbmom import meanop


def test_cheb_differentiates_polynomials_exactly():
    D, x = meanop.cheb(16)
    assert np.allclose(D @ x**3, 3 * x**2, atol=1e-10)


def test_clenshaw_curtis_integrates_on_minus_one_one():
    w = meanop.clenshaw_curtis(16)
    w = w[0] if isinstance(w, tuple) else w
    _, x = meanop.cheb(16)
    assert np.isclose(w.sum(), 2.0)
    assert np.isclose(w @ x**2, 2.0 / 3.0)
