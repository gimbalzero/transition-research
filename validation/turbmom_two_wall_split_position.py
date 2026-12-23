"""Split by position for equal signs, zero of stress for opposite signs (rule C), on the cases that broke form B, and the profile on which no split at a zero can be continuous.
Version 1's length and constants; made-up stress profiles; H = 1; no data.  Page: reports/turbmom_ops/b1d/two_wall_split_position.md"""
import contextlib
import io
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parent))
with contextlib.redirect_stdout(io.StringIO()):
    import turbmom_v1_two_wall_split as T  # noqa: E402


def dU(split, tau, a, b, Re, ratio=False):
    """velocity difference for a split given as a coordinate"""
    t1, t2, total = float(tau(a)), float(tau(b)), 0.0
    for lo, hi, wall, tw in ((a, split, a, abs(t1)), (split, b, b, abs(t2))):
        x, w = T.nodes(lo, hi)
        if len(x):
            d, t = np.abs(x - wall), tau(x)
            l_ = T.length(d, d * np.sqrt(tw) * Re, np.abs(t) / tw, x / wall if ratio else 1.0)
            total += float(T.shear(t, 1 / Re, l_**2) @ w)
    return total


def C(tau, a, b):
    t1, t2 = float(tau(a)), float(tau(b))
    return a + (b - a) * t1 / (t1 + t2) if t1 * t2 > 0 else brentq(tau, a, b, xtol=1e-15)


RE = 2000.0
print("1. Heated-slot kind: stress 1 - 0.6 * 4y(1 - y) plus a tilt e, wall stresses 1 + e and 1 - e.  Velocity difference under C")
for e in (-1e-2, -1e-6, -1e-9, 0.0, 1e-9, 1e-6, 1e-2):
    tau = lambda y: 1 - 2.4 * y * (1 - y) + e * (1 - 2 * y)
    print(f"   e {e:+.0e}: split {C(tau, 0.0, 1.0):.6f}, dU {dU(C(tau, 0.0, 1.0), tau, 0.0, 1.0, RE):.6f}")

print("2. Moving-wall annulus, radius ratio 0.5, pressure gradient against the motion, stress ratio through 1")
for to in (0.99, 0.999999, 1.0, 1.000001, 1.01):
    a, b = 1.0, 2.0
    c0, c1 = np.linalg.solve([[-a / 2, 1 / a], [-b / 2, 1 / b]], [1.0, to])
    tau = lambda x: -c0 * x / 2 + c1 / x
    print(f"   tau_o/tau_i {to:<9g}: split {C(tau, a, b) - a:.6f}, dU {dU(C(tau, a, b), tau, a, b, RE, True):.6f}")

print("3. Constant stress with round-off: 2000 random stresses, one end off by one last digit: largest |split - 1/2|", end=" ")
rng = np.random.default_rng(0)
print(f"{max(abs(t / (t + np.nextafter(t, 9)) - 0.5) for t in rng.uniform(0.1, 5, 2000)):.0e}")

print("4. Opposite signs, stress with three zeros: tau = -(z^3 - 0.12 z) + m with z = y - 1/2.  A split that must sit on a zero")
f = lambda y, m: -((y - 0.5) ** 3 - 0.12 * (y - 0.5)) * 8 + m
fold = 8 * (2 * 0.12 * np.sqrt(0.12 / 3) / 3)
print(f"   walls {f(0.0, 0):+.3f}, {f(1.0, 0):+.3f}; for |m| < {fold:.4f} three zeros, outside one")
gap = []
for m in np.round(np.linspace(-0.98, 0.98, 15), 12) * fold + 0.0:
    y = np.linspace(1e-6, 1 - 1e-6, 200000)
    v = f(y, m)
    zeros = y[:-1][v[:-1] * v[1:] <= 0]
    left, right = (dU(float(z), lambda q: f(q, m), 0.0, 1.0, RE) for z in (zeros[0], zeros[-1]))
    gap.append(right - left)
    if abs(m) < 1e-9 or abs(abs(m) - 0.98 * fold) < 1e-9:
        print(f"   m {m:+.4f}: outer zeros at {zeros[0]:.3f} and {zeros[-1]:.3f}; dU with the split on the left one {left:+.3f}, on the right one {right:+.3f}")
print(f"   the split has to cross from the left branch to the right one somewhere in this range.  dU changes there by {min(gap):.3f} to {max(gap):.3f}, never zero")
