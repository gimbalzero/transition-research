"""The law of this card and one example call.  Wall units.  geometry is "channel", "pipe" or "plate".

shear = law(geometry); S = shear(y, tau, h): y distance to the wall, tau total stress at y, h friction Reynolds number.
On a plate, pass y and tau over the whole profile given, beyond h too; the stress counts as zero past its end.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from starter import solve  # noqa: E402

KAPPA = 0.4185
HOLD = 40.0


def law(geometry, KAPPA=KAPPA):
    def shear(y, tau, h):
        damp = -np.expm1(-y / 26.0)
        area = 1 - y / h if geometry == "pipe" else np.ones_like(y)
        yo = min(HOLD, h)
        area_min = np.where(y <= yo, area, np.interp(yo, y, area))
        f = max(np.interp(yo, y, tau), 0)
        g = f * np.interp(yo, y, area) / np.maximum(area_min, 1e-3)
        e = np.minimum(np.maximum(y - yo, 0) / h, 1)
        core = (2 - e) * (3 - 4 * e + 2 * e * e) / 6
        return tau / (1 + g * (np.sqrt(1 + 4 * (KAPPA * y * core * damp) ** 2) - 1) / 2)
    return shear


if __name__ == "__main__":
    y, S, U, Ub = solve("channel", 750, law("channel"))
    print("channel, Re_tau 750: U_b+ = %.4f" % Ub)
