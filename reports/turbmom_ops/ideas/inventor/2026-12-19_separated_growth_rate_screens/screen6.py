"""Candidate I screen: low-speed-side turbulence. Usage: python -I screen5.py <repo>. Screen-grade."""
import sys, io, contextlib, runpy, csv
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
here = Path(__file__).resolve().parent; R = Path(sys.argv[1]); D = R / "data"
def tlo(y, U, uv, uu, vv, ww=None):
    o = np.argsort(y); y, U, uv, uu, vv = y[o], U[o], uv[o], uu[o], vv[o]; ww = None if ww is None else ww[o]
    i = int(np.argmax(-uv)); jlo = int(np.argmin(U[:i + 1])); jhi = i + int(np.argmax(U[i:])); dU = U[jhi] - U[jlo]
    k = 0.5 * (uu[jlo] + vv[jlo] + (ww[jlo] if ww is not None else 0.5 * (uu[jlo] + vv[jlo])))
    return np.sqrt(k) / np.sqrt(-uv[i])
out = {}
def flow(name, ratio, profs, xs, xr):
    v = [tlo(*p[1:]) for p in profs if 0.1 <= (p[0] - xs) / (xr - xs) <= 0.75]
    out[name] = (ratio, float(np.median(v)))
for a, Lb, rt in ((0, 6.26, 1.02), (6, 8.30, 1.06)):
    rows = [r for r in csv.DictReader(l for l in open(D / "backstep_driver1985_profiles" / f"profiles_alpha{a}.csv") if not l.startswith("#"))]
    P = []
    for x in sorted(set(float(r["x_H"]) for r in rows)):
        rr = [r for r in rows if float(r["x_H"]) == x]; g = lambda k: np.array([float(r[k]) for r in rr]); P.append((x, g("y_H"), g("U"), g("uv"), g("uu"), g("vv")))
    flow(f"D&S a{a}", rt, P, 0, Lb)
A = np.loadtxt(D / "curvedstep_bentaleb2012_les" / "columns.csv", delimiter=",", skiprows=1)
flow("curved step", 2.29, [(A[A[:, 0] == t, 1].mean(), A[A[:, 0] == t, 2], A[A[:, 0] == t, 4], A[A[:, 0] == t, 10], A[A[:, 0] == t, 7], A[A[:, 0] == t, 8], A[A[:, 0] == t, 9]) for t in np.unique(A[:, 0])], 0.812, 4.348)
for re, xs, xr, rt in ((10595, 0.195, 4.508, 2.21), (5600, 0.156, 5.031, 2.07)):
    P = []
    for n, x in zip(range(1, 11), (0.05, 0.5, 1, 2, 3, 4, 5, 6, 7, 8)):
        K = np.array([[float(v) for v in l.replace(",", " ").split()] for l in open(D / "periodic_hill_krank2018" / f"KKW_DNS_Periodic_Hill_Re{re}_Station{n:02d}.dat") if l.strip() and not l.startswith("%")]); m = K[:, 0] < 2
        P.append((x, K[m, 0], K[m, 1], K[m, 7], K[m, 4], K[m, 5], K[m, 6]))
    flow(f"Krank hill {re}", rt, P, xs, xr)
rows = [r for r in csv.DictReader(l for l in open(D / "hump_greenblatt2006" / "profiles_piv.csv") if not l.startswith("#"))]
P = []
for st in sorted(set(r["station"] for r in rows), key=float):
    rr = [r for r in rows if r["station"] == st]; g = lambda k: np.array([float(r[k]) for r in rr]); P.append((g("x_c").mean(), g("y_c"), g("U"), g("uv"), g("uu"), g("vv")))
flow("hump PIV", 1.72, P, 0.665, 1.11)
def field(name, rt, X, Y, U, uv, uu, vv, ww, xs, xr, step=1):
    P = []
    for i in range(0, X.shape[0], step):
        y = Y[i]; m = y <= y[int(np.argmax(U[i]))]
        if m.sum() > 10: P.append((float(X[i, 0]), y[m], U[i][m], uv[i][m], uu[i][m], vv[i][m], ww[i][m]))
    flow(name, rt, P, xs, xr)
B = np.load(D / "gaussian_bump_uzun_malik_dns" / "bump2M_subset.npz"); field("Gaussian bump", 0.79, B["x"], B["y"], B["U"], B["uv"], B["uu"], B["vv"], B["ww"], 0.102, 0.423, 4)
C = np.load(D / "convdiv_channel_laval_dns" / "convdiv_lower.npz"); field("conv-div", 0.95, C["x"], C["y"], C["U"], C["uv"], C["uu"], C["vv"], C["ww"], 5.763, 6.600, 2)
U5 = np.loadtxt(D / "hump_uzun2017_wrles" / "columns_retheta5000.csv", delimiter=",", skiprows=1)
P = []
for t in np.unique(U5[:, 0]):
    a = U5[U5[:, 0] == t]; y = a[:, 3] - a[:, 2]; m = y <= y[int(np.argmax(a[:, 5]))]
    if m.sum() > 10: P.append((a[0, 1], y[m], a[m, 5], a[m, 11], a[m, 8], a[m, 9], a[m, 10]))
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(here / "screens.py"), run_name="s")
flow("hump Uzun", 1.51, P, g["xs_u"], g["xr_u"] if "xr_u" in g else 1.1)
crs = g["crs"]
for c, (xs, xr), rt in (("A", (-0.849, 0.423), 0.56), ("B", (-1.198, 0.217), 0.52), ("C", (-1.439, 0.399), 0.29)):
    cols = crs.columns(c); P = []
    for t, d in cols.items():
        y = d["y"]; m = y <= y[int(np.argmax(d["U"]))]; P.append((d["x"].mean(), y[m], d["U"][m], d["uv"][m], d["uu"][m], d["vv"][m], d["ww"][m]))
    flow(f"Coleman {c}", rt, P, xs, xr)
phx = g["phx"]
for nm in phx.cases():
    c = phx.case(nm); Lb = c["x_reat"] - c["x_sep"]
    if Lb < 2: continue
    o = g["res"].get("X " + nm) or g["analyse"]("X " + nm)
    P = []
    for col in c["columns"]:
        y = col["y"]
        if len(y) < 20: continue
        m = y <= y[int(np.argmax(col["U"]))]
        if m.sum() > 10: P.append((float(np.mean(col["x"])), y[m], col["U"][m], col["uv"][m], col["uu"][m], col["vv"][m], col["ww"][m]))
    flow("X " + nm, o["ratio_l"], P, c["x_sep"], c["x_reat"])
for k, (r, t) in out.items(): print(f"  {k:24s} ratio_l {r:.2f} T_lo {t:.3f}")
a = np.array(list(out.values())); s = spearmanr(a[:, 0], a[:, 1]); print(f"Spearman all (n {len(a)}): {s.statistic:+.2f} p {s.pvalue:.2e}")
nx = np.array([v for k, v in out.items() if not k.startswith("X ")]); s = spearmanr(nx[:, 0], nx[:, 1]); print(f"Spearman non-Xiao (n {len(nx)}): {s.statistic:+.2f} p {s.pvalue:.3f}")
xx = np.array([v for k, v in out.items() if k.startswith("X ")]); s = spearmanr(xx[:, 0], xx[:, 1]); print(f"Spearman Xiao (n {len(xx)}): {s.statistic:+.2f} p {s.pvalue:.3f}")
print("median T_lo smooth core", np.median([out['curved step'][1], out['Krank hill 10595'][1]]), "sharp", np.median([out['D&S a0'][1], out['D&S a6'][1]]))
