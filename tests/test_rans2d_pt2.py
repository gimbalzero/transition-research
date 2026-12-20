"""rans2d.PT2 (principle-pt2 through the field operator): a periodic channel reproduces the 1-D PT2 answer
(sigma.parallel, closure 'principle', which D87 R1 shows bit-identical to PT2 on parallel rows), and the solver's other
closures are untouched (this class is new; the existing rans2d tests cover the defaults)."""
import numpy as np

from turbmom import rans1d, sigma as SG
from turbmom import rans2d as R
from turbmom.scorecard import bulk_velocity


def test_channel_matches_1d_pt2():
    re = 180.0
    yp = rans1d.grid(re, n=400)
    s1 = SG.parallel(yp, 1 - yp / re, 1.0, "symmetry", None, closure="principle")
    cf1 = 2 / bulk_velocity("channel", yp, s1["U"], re) ** 2
    ny = 64
    yf = R.two_sided(-1, 1, ny, 0.5 / re)
    s = R.Solver(np.linspace(0, 0.4, 5), yf, nu=1 / re, S=R.Side.uniform(4, R.WALL), N=R.Side.uniform(4, R.WALL),
                 periodic_x=True, fx=1.0, closure=R.PT2(update_every=10))
    it = s.solve(iters=2500, tol=1e-9, anderson=0)
    assert it < 2500
    cf2 = 2 / (np.sum(s.cell_u()[1] * s.dy) / 2) ** 2
    assert abs(cf2 / cf1 - 1) < 0.015
    l = s.st["l"]
    assert np.all(np.isfinite(l)) and np.all(l >= 0) and np.allclose(l[0], l[1], rtol=0, atol=1e-3 * l.max())   # x-uniform


def test_pt2_state_is_the_length_and_nut_is_l2_S():
    cl = R.PT2()
    assert cl.names == ("l",)
    g = dict(S2=np.full((2, 2), 4.0))
    st = dict(l=np.full((2, 2), 0.3))
    assert np.allclose(cl.nut(None, st, g), 0.09 * 2.0)
