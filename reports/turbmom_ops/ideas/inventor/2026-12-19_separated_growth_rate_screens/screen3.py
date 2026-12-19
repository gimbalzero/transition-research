"""Blind screen of candidate F (wall descent) vs G (thin-bubble regime). Frozen in PREDICTIONS.txt addendum 1.
Usage: python -I screen3.py <repo>. Screen-grade."""
import sys, io, contextlib, runpy
from pathlib import Path
import numpy as np
here = Path(__file__).resolve().parent; D = Path(sys.argv[1]) / "data"
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(here / "screens.py"), run_name="s")
station, G_own = g["station"], g["G_own"]
k_w = (2.29 - 1) / 0.362
def run(name, X, Y, U, uv, uu, vv, ww, xs, xr, step, ytop=None):
    xi_all, st, yw = [], [], []
    for i in range(0, X.shape[0], step):
        x = float(X[i, 0])
        if not (xs < x < xr): continue
        y, u = Y[i], U[i]
        m = y <= y[int(np.argmax(u))] if ytop is None else (y - y[0]) <= ytop
        if m.sum() < 10: continue
        try:
            s = station(y[m], u[m], uv[i][m], None if uu is None else uu[i][m], None if vv is None else vv[i][m], None if ww is None else ww[i][m])
        except Exception: continue
        xi_all.append(x - xs); st.append(s); yw.append(float(y[0]))
    xi = np.array(xi_all); Lb = xr - xs; yw = np.array(yw)
    gk = lambda k: np.array([s[k] for s in st])
    lpk, dom, dU, Uc, Ulo = gk("lpk"), gk("dom"), gk("dU"), gk("Uc"), gk("Ulo")
    w = (xi / Lb >= 0.1) & (xi / Lb <= 0.75); r = dU / Uc
    bl = np.polyfit(xi[w], lpk[w], 1)[0]; bo = np.polyfit(xi[w], dom[w], 1)[0]
    ratio_l = bl / r[w].mean() / G_own; ratio_om = bo / r[w].mean() / 0.059284
    wd = float(np.mean(-np.gradient(yw, xi)[w]))
    pred = 1 + k_w * wd
    print(f"{name:22s} Lb {Lb:.3f} n {w.sum()} w {wd:+.3f} ratio_l {ratio_l:.2f} ratio_om {ratio_om:.2f} | F pred {pred:.2f} pred/meas {pred/ratio_l:.2f} "
          f"| U_lo/dU {np.mean(Ulo[w]/dU[w]):+.3f} dU/Uc {r[w].mean():.2f} | delta_om/Lb {np.mean(dom[w])/Lb:.3f}")
    return ratio_l, pred
# Gaussian bump
B = np.load(D / "gaussian_bump_uzun_malik_dns" / "bump2M_subset.npz")
run("Gaussian bump DNS", B["x"], B["y"], B["U"], B["uv"], B["uu"], B["vv"], B["ww"], 0.102, 0.423, 4)
# convdiv
C = np.load(D / "convdiv_channel_laval_dns" / "convdiv_lower.npz")
run("conv-div channel", C["x"], C["y"], C["U"], C["uv"], C["uu"], C["vv"], C["ww"], 5.763, 6.600, 2)
# Balakumar hill (no uu, vv)
H = np.load(D / "periodic_hill_balakumar2015_dns" / "hill_field.npz")
run("Balakumar hill 2800", H["x"], H["y"], H["U"], -H["minus_uv"], None, None, None, 0.233, 5.50, 10, ytop=None)
