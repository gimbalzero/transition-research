"""The law of this card and one example call.  Wall units.  geometry is "channel", "pipe" or "plate".

shear = law(geometry); S = shear(y, tau, h): y distance to the wall, tau total stress at y, h friction Reynolds number.
On a plate, pass y and tau over the whole profile given, beyond h too; the stress counts as zero past its end.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from starter import solve  # noqa: E402

A = 26.09
KAPPA = 0.40


def load_of(geometry, h):
    return {"channel": 1.0 / h, "pipe": 4.0 / (3.0 * h), "plate": 0.0}[geometry]


def law(geometry, A=A):
    def shear(y, tau, h):
        p = load_of(geometry, h)
        factor = np.exp(-(11.25 * p + 2756 * max(p, 0.0) ** 2))
        w = KAPPA * y * -np.expm1(-y / A)
        length = factor * w / (1 + (w / (0.12 * h)) ** 4) ** 0.25
        t = np.maximum(tau, 0)
        return 2 * t / (1 + np.sqrt(1 + 4 * length**2 * t))
    return shear


if __name__ == "__main__":
    y, S, U, Ub = solve("channel", 750, law("channel"))
    print("channel, Re_tau 750: U_b+ = %.4f" % Ub)
