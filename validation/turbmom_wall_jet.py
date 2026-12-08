"""Plane wall jet in still air, principle unchanged (constants frozen). Measured:
dy_1/2/dx = 0.073 +- 0.002 (Launder & Rodi 1983 review), 0.078 (Eriksson et al. 1998),
0.081 (Abrahamsson et al.); y_m/y_1/2 = 0.13-0.17 (Launder & Rodi; Eriksson 0.17).
    python validation/turbmom_wall_jet.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import walljet

y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
yh0, ym0 = 5e3, 0.16 * 5e3
# start: 1/7 law below y_m, Gaussian above (U_m = 1, nu = 1 -> Re_m = 5000)
u0 = np.where(y < ym0, (y / ym0) ** (1 / 7), np.exp(-np.log(2) * ((y - ym0) / (yh0 - ym0)) ** 2))
x_end = float(sys.argv[1]) if len(sys.argv) > 1 else 1.5e6
hist, fin = walljet.march(y, u0, x_end)
x = np.array([h["x"] for h in hist]); yh = np.array([h["yh"] for h in hist])
lines = ["x        y_1/2     y_m/y_1/2  U_m      Re_m     Cf        momentum/M0   local dy1/2/dx"]
M0 = hist[0]["M"]
for i, h in enumerate(hist):
    g = np.gradient(yh, x)[i]
    lines.append(f"{h['x']:.3e} {h['yh']:.3e} {h['ym']/h['yh']:.3f}     {h['um']:.4f}  {h['Rem']:.3e} {h['cf']:.3e} {h['M']/M0:.3f}         {g:.4f}")
k = x > x[-1] / 4
fit = np.polyfit(x[k], yh[k], 1)[0]
lines.append(f"\nspreading rate over the last 3/4 of x (y_1/2 grew {yh[-1]/yh[k][0]:.1f}x): dy_1/2/dx = {fit:.4f}   "
             f"(measured 0.073 +- 0.002; 0.078; 0.081)")
lines.append(f"final y_m/y_1/2 = {hist[-1]['ym']/hist[-1]['yh']:.3f}  (measured 0.13-0.17)")
print("\n".join(lines[-25:]))
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
