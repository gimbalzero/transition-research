"""D68 follow-up (minute-scale checks, scorer untouched): (1) the LES U(y) above delta99 against Bobke's U_e at
x 347 / 1500 / 2300; (2) the step rules of the two marchers on the scored and the clipped inflow (bl.march:
dx = dx_frac max(theta, 50) 10; sigma.march: dx = dx_frac W, W = 10 int|u - U_e| / max|u - U_e|); (3) S-A on the clipped
b1n inflow at four dx_frac to x 1500."""
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import scorecard as SC, bl  # noqa: E402

for case in ("b1n", "m18n"):
    d = np.load(ROOT / f"data/apg_bl_dns/bobke2017_{case}.npz"); x = d["x"]
    for xs in (347, 1500, 2300):
        j = int(np.argmin(np.abs(x[d["idx"]] - xs))); i = int(d["idx"][j])
        y = d["y"][j]; U = d["U"][j]; ue = float(d["Ue"][i]); d99 = float(d["delta99"][i])
        vals = [float(np.interp(k * d99, y, U)) / ue for k in (1, 1.5, 2, 3, 5, 8) if k * d99 <= y[-1]]
        print(f"{case} x {x[i]:.0f}: U/Ue at y/d99 1,1.5,2,3,5,8 (within the LES domain): " + " ".join(f"{v:.3f}" for v in vals) +
              f"; LES top U/Ue {U[-1] / ue:.3f} at y/d99 {y[-1] / d99:.1f}")
    dd, nu, xx, x0, uef, ya, ua, sa, la, nut0 = SC._apg_inflow(case)
    u0 = uef(0.0)
    for lab, u in (("scored", ua), ("clipped", np.minimum(ua, u0))):
        th = np.trapezoid(u / u0 * (1 - u / u0), ya)
        dv = np.abs(u - u0); W = 10 * np.trapezoid(dv, ya) / dv.max()
        print(f"  {case} {lab}: inflow max u/Ue {u.max() / u0:.3f} up to y {ya[-1]:.0f} (LES delta99 {float(dd['delta99'][np.argmin(np.abs(xx - x0))]) / nu:.0f}); "
              f"bl.march theta {th:.0f} -> dx(0.02) {0.02 * max(th, 50) * 10:.0f}; sigma.march W {W:.0f} -> dx(0.02) {0.02 * W:.0f}")
d, nu, x, x0, ue, ya, ua, sa, la, nut0 = SC._apg_inflow("b1n")
uc = np.minimum(ua, ue(0.0))
for dxf in (0.02, 0.01, 0.0025, 0.00125):
    r = bl.march(uc, nut0, ya, None, closure="sa", ue=ue, x_end=(1500 - x0) / nu, dx_frac=dxf, nu_inf=3.0)
    xs = x0 + np.array(r["x"]) * nu
    print(f"S-A b1n clipped dx_frac {dxf}: Cf err at x 1500 {100 * (np.interp(1500, xs, r['cf']) / np.interp(1500, x, d['Cf']) - 1):+.2f}%  steps {len(xs)}")
