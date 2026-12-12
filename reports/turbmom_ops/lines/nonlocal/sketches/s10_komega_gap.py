"""Sketch S10 (SCREEN-GRADE): k-omega 2006 similarity plane jet vs plane wake (= its temporal jet, D46).
Units: f(0) = 1 (U_s), xi = y/y_1/2 as returned by sigma.similarity; stress = nu_t |f'|."""
import sys, pathlib, time
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.sigma import similarity
res = {}
for n in (1001, 2001):
    for kind in ("plane_jet", "plane_wake"):
        t0 = time.time()
        r = similarity(kind, closure="komega", n=n)
        xi, f, N, K = r["xi"], r["f"], r["N"], r["K"]
        fp = np.abs(np.gradient(f, xi)); tau = N * fp; j = int(np.argmax(tau))
        yh = np.interp(0.5, f[::-1], xi[::-1])
        res[(kind, n)] = (r["S"], K.max(), tau[j], tau[j] / K[j], yh)
        print("%-10s n %d: S %.4f  k_peak/Us^2 %.4f  |uv|_peak %.4f  a1 %.3f  (y_half in xi units %.3f, converged %s, %.0f s)"
              % (kind, n, r["S"], K.max(), tau[j], tau[j] / K[j], yh, r["converged"], time.time() - t0), flush=True)
for n in (1001, 2001):
    J, Wk = res[("plane_jet", n)], res[("plane_wake", n)]
    print("n %d  wake/jet: S %.3f  k_peak %.2f  a1 %.2f   (data temporal/spatial jet: S 0.65-0.71, k 1.50-1.52, a1 1.09-1.15)"
          % (n, Wk[0] / J[0], Wk[1] / J[1], Wk[3] / J[3]))
