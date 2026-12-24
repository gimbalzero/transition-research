"""Numbers of ideas/rough_drag_balance.md: how far below the fully rough line an additive drag balance can lie, against the
printed fit to sand (Ligrani & Moffat through Durbin & Yin 2026, eq. 2).  Paper only: no data file, no benchmark row."""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_rough as R  # noqa: E402

Y, U, B0 = R.canonical()
K = R.V.KAPPA


def allowed(z):
    """ln(z+)/kappa + B0 - U0(z+): the most a balance with constant pressure drag can lie below the line."""
    return math.log(z) / K + B0 - float(np.interp(z, Y, U))


print("shortfall below the fully rough line: sand's fit, and the most the balance allows with the reference height z = c k_s")
print("k_s+    sand   c = 1   c = 0.7   c = 1.5   (balance with all viscous drag kept, c = 1: excess above the line)")
for k in (5, 10, 15, 20, 30, 40, 60, 90):
    line = math.log(k) / K + B0 - R.BS
    u0 = float(np.interp(k, Y, U))
    full = u0 - (1 / u0**2 + 1 / R.BS**2) ** -0.5
    print(f"{k:4d}  {line - R.sand(k, B0):6.2f}  {allowed(k):6.2f}  {allowed(0.7 * k):7.2f}  {allowed(1.5 * k):8.2f}  {full - line:+10.2f}")
