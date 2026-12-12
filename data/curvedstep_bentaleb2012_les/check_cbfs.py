"""Checks of the committed curved-step LES files (python -I data/curvedstep_bentaleb2012_les/check_cbfs.py).
1. k = (uu+vv+ww)/2 in the columns; 2. flow rate int U dy per column (constant, closed duct);
3. separation and reattachment from the sign changes of tau_w (Bentaleb et al. 2012 report about 0.83 H and 4.36 H);
4. inflow acceleration K = (nu/U_e^2) dU_e/dx upstream of separation, U_e = sqrt(1 - C_p) (Bernoulli from the inlet,
   reference at the inlet), over the last 5 H before separation; 5. points across +-delta_omega at the stress peak."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import read_cbfs as RC
C = RC.columns(); w = RC.wall()
print("1. max |k - (uu+vv+ww)/2| over columns:", f"{max(np.max(np.abs(c['k'] - 0.5 * (c['uu'] + c['vv'] + c['ww']))) for c in C.values()):.1e}")
Q = np.array([np.trapezoid(c["U"], c["y"]) for c in C.values()])
print(f"2. int U dy over {len(Q)} columns x/H -3..8: min {Q.min():.4f} max {Q.max():.4f} (spread {100 * (Q.max() / Q.min() - 1):.2f}%; cell-centre columns miss the half cells at the walls)")
s = np.sign(w["tau_w"]); z = w["x"][:-1][np.diff(s) != 0]
print(f"3. tau_w sign changes at x/H: {np.round(z, 3).tolist()}")
xs = z[0]; m = (w["x"] > xs - 5) & (w["x"] < xs)
Ue = np.sqrt(np.maximum(1 - w["Cp"], 1e-9)); K = (1 / RC.RE) / Ue ** 2 * np.gradient(Ue, w["x"])
print(f"4. K over x/H {xs - 5:.2f}..{xs:.2f} (last 5 H before separation): max {K[m].max():.2e} at x/H {w['x'][m][np.argmax(K[m])]:.2f}, "
      f"min {K[m].min():.2e}; over x/H -5..-1 (upstream flat plate): max {K[(w['x'] > -5) & (w['x'] < -1)].max():.2e}")
for xt in (1.0, 2.0, 3.0):
    c = C[xt]; kp = int(np.argmax(-c["uv"])); dU = np.gradient(c["U"], c["y"]); kmin, kmax = int(np.argmin(c["U"])), int(np.argmax(c["U"]))
    dw = (c["U"][kmax] - c["U"][kmin]) / np.max(dU[kmin:kmax + 1])
    print(f"5. x/H {xt}: peak -uv {-c['uv'][kp]:.4f} at d {c['d'][kp]:.3f}, delta_omega {dw:.3f}, points within +-delta_omega {int(np.sum(np.abs(c['y'] - c['y'][kp]) <= dw))}")
