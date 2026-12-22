"""What k-omega 2006 (Wilcox's rough-wall omega) and S-A (Boeing form) give at the k_s+ of the blind rough-wall
prediction: Delta U+ in a channel with both walls rough, mean over y+ 50 to 0.3 Re_tau, by src/turbmom/b1d.py.

Reference models only, no flow data, no benchmark row.  Each value on 800 and 1600 intervals.  Screen-grade.
Usage: turbmom_rough_reference.py [sa|kw]  (default both; one model at a time keeps a run short)
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d  # noqa: E402

CASES = [(400.0, 6.4), (600.0, 9.6)]


def velocities(model, Re, k, n, last):
    """U+ at y+ 50 to 0.3 Re_tau; continued from the last converged state of the same wall type."""
    run = b1d.CaseRun(dict(flow="rough_channel", Re_tau=Re, ks_over_delta=k / Re, utau=1.0), model)
    sol = run._solve(n, last.get(k > 0), ks=k / Re)
    if not sol.converged or sol.nut_ratio < 1:
        raise RuntimeError(f"{model} Re_tau {Re} k_s+ {k} n {n}: not converged or laminar")
    last[k > 0] = sol
    return np.interp(np.linspace(50.0, 0.3 * Re, 400), sol.prob.x * Re, sol.F["u"])


for model in sys.argv[1:] or ("sa", "kw"):
    last = {}
    for Re, k in CASES:
        v = [float(np.mean(velocities(model, Re, 0.0, n, last) - velocities(model, Re, k, n, last))) for n in (800, 1600)]
        print(f"{model} Re_tau {Re:.0f} k_s+ {k}: Delta U+ {v[1]:.3f}  (from 800 intervals {v[0] - v[1]:+.4f})", flush=True)
