"""Element layer of ideas/rough_element_layer.md: does the freedom left by the two ends matter?  The line was pushed first.
A generic uniform layer, no real surface, no data, no benchmark row.

Wall units, constant total stress: (1 + l^2 U') U' = T, T' = C(U k) U^2 lam/(2k), U(0) = 0, T(k) = 1 (T(0) is found)."""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_rough as R  # noqa: E402

Y, U0, B0 = R.canonical()
KAP, A, LAM, STOKES = R.V.KAPPA, R.V.A, 0.1, 24.0


def crest(k, Cinf, n, damped, rtol=1e-7):
    """U+ at the crests of a layer of height k+."""
    def rhs(x, v):
        y = math.expm1(x)
        T, U = max(v[0], 0.0), max(v[1], 0.0)
        l = KAP * y * (-math.expm1(-y / A) if damped else 1.0)
        low = STOKES / k * U                                    # (24/Re_e) U^2
        high = Cinf * U * U
        drag = high if n is None else (high**n + low**n) ** (1.0 / n)
        return [(1 + y) * drag * LAM / (2 * k), (1 + y) * 2 * T / (1 + math.sqrt(1 + 4 * l * l * T))]

    def over(x, v):
        return v[0] - 3.0
    over.terminal = True

    def end(lt):
        s = solve_ivp(rhs, (0.0, math.log1p(k)), [math.exp(lt), 0.0], rtol=rtol, atol=1e-13, events=over)
        return s.y[:, -1]
    lt = brentq(lambda q: end(q)[0] - 1.0, -60.0, 0.0, xtol=1e-9)
    return float(end(lt)[1])


def high_end(ks_k, damped, rtol=1e-7):
    """C_inf that gives the fully rough law at k+ = 1e4 (drag at its high-Re value)."""
    k = 1e4
    want = float(np.interp(k, Y, U0)) - R.fully_rough(ks_k * k, B0)
    return math.exp(brentq(lambda c: crest(k, math.exp(c), None, damped, rtol) - want, math.log(1e-3), math.log(1e3), xtol=1e-7))


KS = (5.0, 10.0, 20.0, 40.0, 90.0)
stop = False
for ks_k in (1.0, 3.0):
    print(f"k_s/k {ks_k:.0f}   Delta U+ at k_s+ " + "".join(f"{x:8.0f}" for x in KS))
    out = {}
    for name, n, damped in (("smooth length, n = 1", 1, True), ("smooth length, n = 4", 4, True), ("undamped length, n = 1", 1, False)):
        c, c2 = high_end(ks_k, damped), high_end(ks_k, damped, 1e-6)
        row = [float(np.interp(x / ks_k, Y, U0)) - crest(x / ks_k, c, n, damped) for x in KS]
        loose = [float(np.interp(x / ks_k, Y, U0)) - crest(x / ks_k, c2, n, damped, 1e-6) for x in KS]
        out[name] = np.array(row)
        print(f"  {name:24s}      " + "".join(f"{v:8.2f}" for v in row)
              + f"   C_inf {c:.3f}  tolerance {np.max(np.abs(np.array(row) - loose)):.0e}")
    base, drag, length = out.values()
    for name, other in (("drag laws", drag), ("lengths", length)):
        d = float(np.max(np.abs(other - base)))
        stop |= d > 0.3
        print(f"  largest difference between {name}: {d:.2f}")
print("line:", "STOP" if stop else "go on")
