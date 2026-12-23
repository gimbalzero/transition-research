"""The law of this card and one example call.  Wall units.  geometry is "channel", "pipe" or "plate".

shear = law(geometry); S = shear(y, tau, h): y distance to the wall, tau total stress at y, h friction Reynolds number.
On a plate, pass y and tau over the whole profile given, beyond h too; the stress counts as zero past its end.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from starter import solve  # noqa: E402

A = 27.82
T = 100.0
KAPPA = 0.40


def busy(y, tau, h, A):
    length = np.minimum(KAPPA * y, 0.14 * h) * -np.expm1(-y / A)
    return 2 * tau / (1 + np.sqrt(1 + 4 * length**2 * tau))


def law(geometry, A=A, T=T):
    def shear(y, tau, h):
        slope = 0.0 if geometry == "plate" else 1.0 / h
        S_busy = busy(y, tau, h, A)
        x = np.maximum(slope * T * np.exp(-y / np.sqrt(T)), 0)
        share = -np.expm1(-x)
        return np.maximum(S_busy + share * (tau - S_busy), 0)
    return shear


if __name__ == "__main__":
    y, S, U, Ub = solve("channel", 750, law("channel"))
    print("channel, Re_tau 750: U_b+ = %.4f" % Ub)
