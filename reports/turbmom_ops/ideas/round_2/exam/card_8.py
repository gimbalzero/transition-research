"""The law of this card and one example call.  Wall units.  geometry is "channel", "pipe" or "plate".

shear = law(geometry); S = shear(y, tau, h): y distance to the wall, tau total stress at y, h friction Reynolds number.
On a plate, pass y and tau over the whole profile given, beyond h too; the stress counts as zero past its end.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from starter import solve  # noqa: E402

R1 = 25.067


def holding_height(y, t, R1):
    q = y * np.sqrt(np.abs(t))
    k = int(np.argmax(q))
    if q[k] <= R1:
        return float(y[k])
    i = int(np.argmax(q > R1))
    return float(y[i - 1] + (R1 - q[i - 1]) / (q[i] - q[i - 1]) * (y[i] - y[i - 1]))


def law(geometry, R1=R1):
    def shear(y, t, h):
        b = np.maximum(y, holding_height(y, t, R1))
        tb = np.abs(np.interp(b, y, t))
        area = 1 - b / h if geometry == "pipe" else np.ones_like(b)
        length = 0.401 * y * -np.expm1(-y * np.sqrt(tb) / R1) * np.minimum(tb, 1.0) ** 0.639 * np.clip(area, 0, None) ** 0.352
        return 2 * t / (1 + np.sqrt(1 + 4 * length * length * np.abs(t)))
    return shear


if __name__ == "__main__":
    y, S, U, Ub = solve("channel", 750, law("channel"))
    print("channel, Re_tau 750: U_b+ = %.4f" % Ub)
