"""Checks of the committed Le, Moin & Kim step DNS files (python -I data/backstep_le_moin_kim1997/check_lmk.py).
1. flow rate int U dy at each station (domain heights 5h before and 6h after the step: the rate must be the same);
2. momentum thickness theta and displacement thickness delta* of each profile, recomputed from U up to the U_e point
   (the profile maximum), against stat-inf.dat (Theta, Delta_*);
3. the sign of c_f in stat-inf.dat (negative inside the bubble, x_R = 6.28 h in Le et al. 1997);
4. the peak -u'v'/U0^2 and its height at x/h 4 and 6 (separated layer), and the number of points inside its half level."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import read_lmk as L
bl, ue, rn = L.stat_info()
for i, nnn in enumerate(L.STATIONS):
    d = L.profile(nnn); y, U = d["y_h"], d["U"]
    Q = np.trapezoid(U, y); k = int(np.argmax(U)); u = U[: k + 1] / U[k]
    th = np.trapezoid(u * (1 - u), y[: k + 1]); ds = np.trapezoid(1 - u, y[: k + 1])
    a = -d["uv"]; kp = int(np.argmax(a)); nh = int(np.sum(a > 0.5 * a[kp]))
    print(f"x/h {d['x_h']:5.1f}: n {len(y)}, y_top {y.max():.3f}, int U dy {Q:.4f}; theta {th:.4f} (file {bl[i, 3]:.4f}), "
          f"delta* {ds:.4f} (file {bl[i, 2]:.4f}); c_f {ue[i, 3]:+.2e}; peak -uv {a[kp]:.4f} at y/h {y[kp]:.3f}, {nh} points above half level")
