"""Checks of the committed Coleman-Rumsey-Spalart bubble data (python -I data/separation_bubble_coleman2018/check_crs.py).
1. nu from theta/Rtheta is one constant along x (per case); 2. C_f sign changes (bubble) per case;
3. inflow acceleration K = (nu/Ue^2) dUe/dx over the last 5 inflow delta_995 before separation (Case C; Ue = vorticity-
   based edge velocity of the file); 4. points within +-delta_omega of the stress peak in Case C columns inside the bubble."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import read_crs as RC
for c in "ABC":
    s = RC.surface(c); r = s["theta"] / s["Rtheta"]; sg = np.sign(s["Cf"]); z = s["x"][:-1][np.diff(sg) != 0]
    print(f"case {c}: nu = theta/Rtheta {np.median(r):.4e} (spread {100 * (r.max() / r.min() - 1):.2f}%); Re = 1/nu {1 / np.median(r):.0f}; "
          f"C_f sign changes at x {np.round(z, 3).tolist()}; inflow d995 {s['d995'][0]:.4f}, Rtheta {s['Rtheta'][0]:.0f}")
for case in "CAB":
    s = RC.surface(case); nu = RC.nu(case); sg = np.sign(s["Cf"]); xs = s["x"][:-1][np.diff(sg) != 0][0]; d0 = s["d995"][0]
    K = nu / s["Ue"] ** 2 * np.gradient(s["Ue"], s["x"]); m = (s["x"] > xs - 5 * d0) & (s["x"] < xs)
    print(f"Case {case}: separation x {xs:.3f}; inflow delta_995 {d0:.4f}; K over x {xs - 5 * d0:.3f}..{xs:.3f}: max {K[m].max():.2e} at x {s['x'][m][np.argmax(K[m])]:.3f}, "
          f"min {K[m].min():.2e};  max K anywhere upstream of separation {K[s['x'] < xs].max():.2e} at x {s['x'][s['x'] < xs][np.argmax(K[s['x'] < xs])]:.3f}")
for case, xts in (("C", (-1.2, -0.5, 0.2)), ("A", (-0.6, 0.0, 0.3)), ("B", (-1.0, -0.5, 0.1))):
  C = RC.columns(case)
  for xt in xts:
    c = C[xt]; kp = int(np.argmax(-c["uv"])); dU = np.gradient(c["U"], c["y"]); kmin, kmax = int(np.argmin(c["U"])), int(np.argmax(c["U"]))
    dw = (c["U"][kmax] - c["U"][kmin]) / np.max(dU[kmin:kmax + 1])
    print(f"Case {case} x {xt}: peak -uv {-c['uv'][kp]:.4f} at y {c['y'][kp]:.3f}, delta_omega {dw:.3f}, points within +-delta_omega {int(np.sum(np.abs(c['y'] - c['y'][kp]) <= dw))}")
