"""a35: active-part constants from homogeneous shear DNS (Rogers-Moin 1987, AGARD HOM23), fixed before any wall-flow
component is read. Rule: runs C128U, C128W, C128X; St in [8, 14] inclusive (developed, before the C128W extension);
value = median over the pooled 12 points; interval = [min, max]. r_a = -uv/k, n_a = (uu - vv)/(-uv),
q_a = vv/(-uv), w_a = ww/(-uv), P/eps = -uv S/eps."""
import os, sys
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../.."))
D = os.path.join(ROOT, "data/homogeneous_shear_rogers_moin1987")
print(f"python {sys.version.split()[0]}, numpy {np.__version__}")
pool = {k: [] for k in ("r_a", "n_a", "q_a", "w_a", "P/eps")}
for run in ("u", "w", "x"):
    L = open(os.path.join(D, f"hom23{run}U.dat")).read().splitlines()
    Sh = float(L[1].split()[2])
    a = np.array([[float(x) for x in l.split()] for l in L if l.strip() and l.split()[0][0].isdigit()])
    St, uu, vv, ww, uv, eps = a.T; k = (uu + vv + ww) / 2; m = (St >= 8) & (St <= 14)
    vals = {"r_a": -uv / k, "n_a": (uu - vv) / -uv, "q_a": vv / -uv, "w_a": ww / -uv, "P/eps": -uv * Sh / eps}
    print(f"C128{run.upper()} St {St[m].min():.0f}-{St[m].max():.0f}: " + "  ".join(f"{n} " + ",".join(f"{v:.3f}" for v in x[m]) for n, x in vals.items()))
    for n, x in vals.items():
        pool[n] += list(x[m])
print("\nFIXED CONSTANTS (median [min, max], n = %d):" % len(pool["r_a"]))
for n, x in pool.items():
    print(f"  {n:6} {np.median(x):.3f} [{min(x):.3f}, {max(x):.3f}]")
