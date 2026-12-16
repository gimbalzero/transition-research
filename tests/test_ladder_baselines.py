"""The test-ladder baselines (sigma.length const options 'damp' and 'outer_fac'; validation/turbmom_ladder.py)."""
import numpy as np

from turbmom import sigma as SG


def _args(seed=0, n=300):
    rng = np.random.default_rng(seed)
    dw = rng.uniform(0, 100, n); dw[rng.random(n) < 0.3] = np.inf
    bp = np.where(rng.random(n) < 0.3, np.inf, rng.uniform(0, 50, n))
    return dw, rng.uniform(0.0, 1.5, n), rng.uniform(0, 1e4, n), rng.uniform(0, 50, n), bp, rng.uniform(0.1, 2, n), rng.uniform(0, 1, n)


def test_bare_is_kappa_min_of_wall_and_edge_distance():
    dw, th, dwp, bm, bp, rw, rb = _args()
    l = SG.length(dw, th, dwp, bm, bp, rw, rb, const=dict(p=0.0, q=0.0, damp=False))
    ref = SG.CONST["kappa"] * np.minimum(dw, SG.H(bm, bp))
    assert np.allclose(l, ref, rtol=1e-14, atol=0)


def test_fixed_factor_scales_only_the_edge_argument():
    dw, th, dwp, bm, bp, rw, rb = _args(1)
    l = SG.length(dw, th, dwp, bm, bp, rw, rb, const=dict(p=0.0, q=0.0, damp=False, outer_fac=0.8))
    ref = SG.CONST["kappa"] * np.minimum(dw, 0.8 * SG.H(bm, bp))
    assert np.allclose(l, ref, rtol=1e-14, atol=0)


def test_options_absent_or_neutral_leave_the_length_unchanged():
    a = _args(2)
    base = SG.length(*a)
    assert np.array_equal(SG.length(*a, const=dict(damp=True)), base)
    assert np.array_equal(SG.length(*a, const=dict(outer_fac=None)), base)
