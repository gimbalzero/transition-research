"""Plane wall jet in still air, principle unchanged (constants frozen), stress from the
momentum balance (src/turbmom/walljet.py). Step-size study, since the march is first order
in dx (v lagged one station). Start: Re_m = U_m y_1/2 / nu = 5000; march to x = 6e5 nu/U_m0
(y_1/2 grows about 6x); spreading rate fitted over the last half.

Measured: dy_1/2/dx = 0.073 +- 0.002 (Launder & Rodi 1983 review), 0.078 (Eriksson et al.
1998), 0.081 (Abrahamsson et al. 1994); y_m/y_1/2 = 0.13-0.17 (as quoted by Ahlman,
Brethouwer & Johansson 2007, Phys. Fluids 19, 065102).
    python validation/turbmom_wall_jet.py [dx_frac ...] -> .log  (each dx_frac takes minutes to an hour)
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import walljet

y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
yh0, ym0 = 5e3, 800.0
u0 = np.where(y < ym0, (y / ym0) ** (1 / 7), np.exp(-np.log(2) * ((y - ym0) / (yh0 - ym0)) ** 2))
lines = ["dx/y_1/2   dy_1/2/dx (x > x_end/2)   y_m/y_1/2   Cf        Re_m (end)"]
for dxf in [float(a) for a in sys.argv[1:]] or [0.04, 0.02, 0.01, 0.005]:
    h, _ = walljet.march(y, u0, 6e5, dx_frac=dxf, nrec=80)
    x = np.array([a["x"] for a in h]); yh = np.array([a["yh"] for a in h]); k = x > x[-1] / 2
    lines.append(f"{dxf:.3f}      {np.polyfit(x[k], yh[k], 1)[0]:.4f}                  {h[-1]['ym']/h[-1]['yh']:.3f}       "
                 f"{h[-1]['cf']:.3e} {h[-1]['Rem']:.3e}")
    print(lines[-1], flush=True)
# Note moved here from the log on 2026-12-21: the script never printed it, so the log could not replay:
#   (the self-referential stress, (1 + nu_t) du/dy, gave non-convergent results with dx:
#   0.093 / 0.105 / 0.070 at dx/y_1/2 = 0.04 / 0.02 / 0.01, the instability of Result 14)
lines.append("measured: dy_1/2/dx 0.073 +- 0.002 / 0.078 / 0.081;  y_m/y_1/2 0.13-0.17")
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
