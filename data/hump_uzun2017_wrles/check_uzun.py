"""Checks of the committed Uzun & Malik hump WRLES files (python -I data/hump_uzun2017_wrles/check_uzun.py).
1. extracted profiles: k = (uu+vv+ww)/2 on every row;
2. the columns extracted from the full field (make_columns.py) against the authors' extracted profiles at x/c 0.65, 0.8,
   0.9, 1.0, 1.1, 1.2, 1.3 (U and uv interpolated in y; max differences);
3. mass flow: integral of rho U dy over each column (the top wall is contoured, so the flow rate is the conserved quantity);
4. c_f zero crossings (separation, reattachment) against the values quoted in data/hump_greenblatt2006/README.md for this
   case (narrow span, Re_theta 5000: 0.659, 1.095);
5. peak -uv/U_inf^2 and its height above the wall at x/c 0.70, 0.80, 0.90, 1.00, 1.10 (for comparison with the PIV, which
   is not done here)."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import read_uzun as RU
E1 = RU.extracted(); C = RU.columns()
print("1. extracted profiles:", {k: len(v) for k, v in E1.items()})
print("   max |k - (uu+vv+ww)/2|:", f"{max(np.max(np.abs(v[:, 10] - 0.5 * (v[:, 6] + v[:, 7] + v[:, 8]))) for v in E1.values()):.1e}")
print("2. full-field columns against the extracted profiles (interpolated at the extracted y):")
for xe in (0.65, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3):
    e = E1[xe]; c = C[round(xe, 2)]
    m = (e[:, 1] >= c["y_c"].min()) & (e[:, 1] <= c["y_c"].max())
    dU = np.max(np.abs(np.interp(e[m, 1], c["y_c"], c["U"]) - e[m, 3])); duv = np.max(np.abs(np.interp(e[m, 1], c["y_c"], c["uv"]) - e[m, 9]))
    print(f"   x/c {xe}: grid x {c['x_c'][0]:.4f}, n {m.sum()}, max|dU| {dU:.4f}, max|duv| {duv:.2e} (peak |uv| {np.max(np.abs(e[:, 9])):.2e})")
Q = [np.trapezoid(c["rho"] * c["U"], c["y_c"]) for c in C.values()]
print(f"3. integral rho U dy over {len(Q)} columns x/c 0.60-1.40: min {min(Q):.5f} max {max(Q):.5f} (spread {100 * (max(Q) / min(Q) - 1):.2f}%)")
x, cf = RU.surface("Cf"); m = (x > 0.5) & (x < 1.5); s = np.sign(cf[m]); z = x[m][:-1][np.diff(s) != 0]
print(f"4. c_f sign changes for 0.5 < x/c < 1.5: {np.round(z, 4).tolist()} (quoted: 0.659, 1.095)")
print("5. peak -uv/U_inf^2 and its wall distance d/c:")
for xt in (0.70, 0.80, 0.90, 1.00, 1.10):
    c = C[xt]; k = int(np.argmax(-c["uv"])); print(f"   x/c {xt:.2f}: {-c['uv'][k]:.5f} at d/c {c['d_c'][k]:.4f}; U range {c['U'].min():+.3f} to {c['U'].max():.3f}")
