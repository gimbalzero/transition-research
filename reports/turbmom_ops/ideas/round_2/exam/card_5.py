"""The law of this card and one example call.  Wall units.  geometry is "channel", "pipe" or "plate".

shear = law(geometry); S = shear(y, tau, h): y distance to the wall, tau total stress at y, h friction Reynolds number.
On a plate, pass y and tau over the whole profile given, beyond h too; the stress counts as zero past its end.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from starter import solve  # noqa: E402

A = 29.106
KAPPA = 0.40
BAND = (10.0, 40.0)


def base_length(y, A):
    return KAPPA * y * -np.expm1(-y / A)


def root(tau, length):
    return 2 * tau / (1 + np.sqrt(1 + 4 * length * length * tau))


def factor_of(y, tau, A):
    """larger root of the income condition over the band; nan if there is none"""
    z = np.linspace(*BAND, 801)
    t = np.interp(z, y, tau)
    length = base_length(z, A)
    x = root(1.0, length)
    g = x * (1 - x)

    def excess(q):
        S = root(t, q * length)
        return np.trapezoid(S * (t - S) - t * g, z)

    q = np.linspace(0.05, 2.5, 99)
    v = [excess(a) for a in q]
    roots = [brentq(excess, q[i], q[i + 1], xtol=1e-10) for i in range(98) if v[i] * v[i + 1] <= 0]
    return roots[-1] if roots else np.nan


def law(geometry, A=A):
    def shear(y, tau, h):
        return root(tau, factor_of(y, tau, A) * base_length(y, A))
    return shear


if __name__ == "__main__":
    y, S, U, Ub = solve("channel", 750, law("channel"))
    print("channel, Re_tau 750: U_b+ = %.4f" % Ub)
