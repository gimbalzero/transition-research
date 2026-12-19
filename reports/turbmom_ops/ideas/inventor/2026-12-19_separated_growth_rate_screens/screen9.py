"""Follow-up (2): state at the first window station vs growth. Usage: python -I screen9.py <repo>. Screen-grade."""
import sys, io, contextlib, runpy
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
here = Path(__file__).resolve().parent; D = Path(sys.argv[1]) / "data"
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(here / "screens_tau.py"), run_name="s")
flows, res, station = g["flows"], g["res"], g["station"]
rows = []
def first(name, xi, Lb, st, ratio):
    o = np.argsort(xi); xi = np.asarray(xi)[o]; st = [st[i] for i in o]
    j = int(np.argmax(xi / Lb >= 0.1)); s = st[j]
    rows.append((name, ratio, s["rho"], s["tau"], xi[j] / Lb))
for nm, F in flows.items():
    if nm.startswith("X ") and F["Lb"] < 2: continue
    o = res.get(nm) or g["analyse"](nm)
    if o is None: continue
    first(nm, F["xi"], F["Lb"], F["st"], o["ratio_l"])
def field(name, ratio, X, Y, U, uv, uu, vv, ww, xs, xr, step):
    xi, st = [], []
    for i in range(0, X.shape[0], step):
        x = float(X[i, 0])
        if not (xs < x < xr): continue
        y = Y[i]; m = y <= y[int(np.argmax(U[i]))]
        if m.sum() < 10: continue
        xi.append(x - xs); st.append(station(y[m], U[i][m], uv[i][m], uu[i][m], vv[i][m], ww[i][m]))
    first(name, np.array(xi), xr - xs, st, ratio)
B = np.load(D / "gaussian_bump_uzun_malik_dns" / "bump2M_subset.npz")
field("Gaussian bump", 0.79, B["x"], B["y"], B["U"], B["uv"], B["uu"], B["vv"], B["ww"], 0.102, 0.423, 4)
C = np.load(D / "convdiv_channel_laval_dns" / "convdiv_lower.npz")
field("conv-div", 0.95, C["x"], C["y"], C["U"], C["uv"], C["uu"], C["vv"], C["ww"], 5.763, 6.600, 2)
print("flow | ratio_l | rho_uv first | tau* = -uv_pk/dU^2 first | xi/Lb of first station")
for r in rows: print(f"  {r[0]:24s} {r[1]:.2f} {r[2]:.3f} {r[3]:.4f} {r[4]:.2f}")
A = np.array([r[1:4] for r in rows]); isx = np.array([r[0].startswith("X ") for r in rows])
for lab, m in (("all", np.ones(len(rows), bool)), ("non-Xiao", ~isx), ("Xiao", isx)):
    s1 = spearmanr(A[m, 0], A[m, 1]); s2 = spearmanr(A[m, 0], A[m, 2])
    print(f"{lab:8s} n {m.sum()}: Spearman(ratio_l, rho_first) {s1.statistic:+.2f} (p {s1.pvalue:.3g}); Spearman(ratio_l, tau*_first) {s2.statistic:+.2f} (p {s2.pvalue:.3g})")
s1 = spearmanr(A[:, 0], A[:, 1]).statistic; s2 = spearmanr(A[:, 0], A[:, 2]).statistic
print("Frozen verdict (YES if either >= +0.5, n all):", "YES (inherited upstream state)" if max(s1, s2) >= 0.5 else "NO")
