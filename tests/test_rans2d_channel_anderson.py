"""The 2-D k-omega channel stall on some rounding paths (reports/turbmom_ops/infra_rans2d_channel_ci.md); about 10 s.

Mechanism: Anderson mixing of the full state started at outer iteration 0, far from the fixed point, proposes negative
k and omega, which Solver.set_state clips to their floors; the accelerated map is then not smooth and whether the
iteration converges depends on the rounding path. Started after the transient (anderson_start=400, the setting of
validation/turbmom_rans2d_channel.py) no proposal is clipped and every perturbed start converges to the same C_f.
The test checks the mechanism and the fix, not the stall itself (whether a given run stalls is rounding-path luck).
"""
import numpy as np

from turbmom import rans2d as R

RE = 550.0


def _channel(seed):
    """Periodic k-omega channel, 2 x 48 cells, y1+ 1, initial k and omega scaled by 1 + 1e-13 N(0,1) (seed > 0)."""
    yf = R.two_sided(-1, 1, 48, 1.0 / RE)
    s = R.Solver(np.linspace(0, 0.4, 3), yf, nu=1 / RE, S=R.Side.uniform(2, R.WALL), N=R.Side.uniform(2, R.WALL),
                 periodic_x=True, fx=1.0, closure=R.KOmega2006(cfl=1.0))
    if seed:
        rng = np.random.default_rng(seed)
        for k in s.closure.names:
            s.st[k] = s.st[k] * (1 + 1e-13 * rng.standard_normal(s.st[k].shape))
    clipped = []
    set_state = s.set_state

    def spy(X):                   # count the closure entries of each proposed state at or below zero
        n3 = s.mu.n + s.mv.n + s.mp.n
        clipped.append(int(np.sum(X[n3:] <= 0.0)))
        set_state(X)

    s.set_state = spy
    return s, clipped


def _cf(s):
    return 2 / (np.sum(s.cell_u()[1] * s.dy) / 2) ** 2


def test_anderson_from_start_proposes_negative_k_omega():
    s, clipped = _channel(0)
    s.solve(iters=30, tol=1e-9, anderson=8)
    assert sum(1 for n in clipped if n) >= 5        # here: from outer iteration 4, in most of the first 30


def test_delayed_anderson_never_clips_and_converges_on_every_path():
    cf = []
    for seed in range(4):
        s, clipped = _channel(seed)
        it = s.solve(iters=4000, tol=1e-9, anderson=8, anderson_start=400)
        assert it < 4000
        assert len(clipped) > 0 and max(clipped) == 0
        assert np.all(np.isfinite(s.u))
        cf.append(_cf(s))
    assert np.ptp(cf) / np.mean(cf) < 1e-6
