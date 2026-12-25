"""Exploration, screen-grade, averages only: form 1b in the alive test (uniform shear, moving wave vectors, viscosity).  Marks K1 to K4, pushed first:
reports/turbmom_ops/pieces/exact_motion/page.md (test 3).  Usage: [both cases]; progress is saved by default and taken up again."""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.v2_alive import Off  # noqa: E402
from turbmom.v2_capped import run  # noqa: E402

CASES = [dict(nu=0.01, E0=0.1), dict(nu=0.05, E0=1.0)]


def mean(o, a, z, f):
    return f(o[(o[:, 0] >= a - 1e-9) & (o[:, 0] < z - 1e-9)]).mean()


def cross(o):
    return o[:, 2] + o[:, 3]


def show(case):
    o, low, share, size, note = run(**case)
    base = run(None, form=Off(), **case)[0]
    print("viscosity 1/%.0f, start energy %g" % (1 / case["nu"], case["E0"]))
    print("  lowest eigenvalue over the mean energy per wave %.1e   %s" % (low, note))
    if note:
        return
    a, z, b = mean(o, 20, 30, cross), mean(o, 30, 40, cross), mean(base, 30, 40, cross)
    w = "alive" if z >= .9 * a and z >= 10 * b else "dead" if z < .5 * a or z < 3 * b else "undecided"
    q = [mean(o, 30, 40, lambda s, i=i: s[:, i]) for i in (1, 2, 3, 4)]
    k = sum(q[:3])
    visc, put = np.trapezoid(o[:, 5], o[:, 0]), o[-1, 6]
    late = o[:, 0] >= 20
    vl, pl = np.trapezoid(o[late, 5], o[late, 0]), o[-1, 6] - o[late, 6][0]
    E = o[:, 1:4].sum(1) / 2
    print("  word %s: cross-flow energy S t 20-30 %.3e, 30-40 %.3e, without exchange %.1e" % (w, a, z, b))
    print("  k %.3f, -uv/k %.3f, shares %.2f %.2f %.2f; put-back takes %.0f%% of the loss after S t = 20" % (k / 2, -2 * q[3] / k, *(x / k for x in q[:3]), 100 * pl / (pl + vl)))
    print("  budget miss over the production %.1e" % ((E[-1] - E[0] - np.trapezoid(-o[:, 4], o[:, 0]) + visc + put) / np.trapezoid(-o[:, 4], o[:, 0])))
    n = len(o) // 8
    print("  share of the cap in windows of 5: " + " ".join("%.0f%%" % (100 * x.mean()) for x in np.split(share[:8 * n] if len(share) >= 8 * n else np.r_[share[0], share], range(n, 8 * n, n))))
    print("  k at S t = 0, 4, ...: " + " ".join("%.2f" % x for x in E[::80]))
    print("  largest map before it is held at one, less one: %.0e; largest energy error of the exchange %.0e" % (size[0] - 1, size[1]))


if __name__ == "__main__":
    for c in CASES:
        show(c)
