"""The law of this card and one example call.  Wall units.  geometry is "channel", "pipe" or "plate".

shear = law(geometry); S = shear(y, tau, h): y distance to the wall, tau total stress at y, h friction Reynolds number.
On a plate, pass y and tau over the whole profile given, beyond h too; the stress counts as zero past its end.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from starter import solve  # noqa: E402

def law(geometry):
    def shear(y, t, h):
        area = 1 - y / h if geometry == "pipe" else 1.0
        q = y**2 * np.abs(t)
        tension = np.minimum(np.abs(t), 1.0) ** 1.278
        M = 0.160801 * y**2 * np.expm1(-np.sqrt(q / 635.04)) ** 2 * tension * np.clip(area, 0, None) ** 0.704
        return 2 * t / (1 + np.sqrt(1 + 4 * M * np.abs(t)))
    return shear


if __name__ == "__main__":
    y, S, U, Ub = solve("channel", 750, law("channel"))
    print("channel, Re_tau 750: U_b+ = %.4f" % Ub)
