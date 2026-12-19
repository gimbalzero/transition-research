"""Deciding screen (addendum 9): rho_uv and tau* at the last station strictly upstream of x_s. Screen-grade.
Usage: python -I screen10.py <repo>"""
import sys, io, contextlib, runpy, csv
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
here = Path(__file__).resolve().parent; D = Path(sys.argv[1]) / "data"
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(here / "screens.py"), run_name="s")
res, flows, phx = g["res"], g["flows"], g["phx"]
def up(y, U, uv, uu, vv):
    o = np.argsort(y); y, U, uv, uu, vv = y[o], U[o], uv[o], uu[o], vv[o]
    m = y <= y[int(np.argmax(U))]; y, U, uv, uu, vv = y[m], U[m], uv[m], uu[m], vv[m]
    i = int(np.argmax(-uv)); Ue = U.max()
    return -uv[i] / np.sqrt(uu[i] * vv[i]), -uv[i] / Ue ** 2, y[i] - y[0]
rows, dropped = [], []
def add(name, ratio, x, prof):
    r, t, h = up(*prof); rows.append((name, ratio, r, t, x))
R = {k: (res[k]["ratio_l"] if res.get(k) else None) for k in flows}
# D&S: last x < 0
for a in (0, 6):
    rr = [r for r in csv.DictReader(l for l in open(D / "backstep_driver1985_profiles" / f"profiles_alpha{a}.csv") if not l.startswith("#"))]
    xu = max(float(r["x_H"]) for r in rr if float(r["x_H"]) < 0); q = [r for r in rr if float(r["x_H"]) == xu]
    f = lambda k: np.array([float(r[k]) for r in q]); add(f"D&S a{a}", R[f"D&S a{a}"], xu, (f("y_H"), f("U"), f("uv"), f("uu"), f("vv")))
# hump PIV
rr = [r for r in csv.DictReader(l for l in open(D / "hump_greenblatt2006" / "profiles_piv.csv") if not l.startswith("#"))]
cand = [(np.mean([float(r["x_c"]) for r in rr if r["station"] == s]), s) for s in set(r["station"] for r in rr)]
cand = [c for c in cand if c[0] < 0.665]
if cand:
    xu, s = max(cand); q = [r for r in rr if r["station"] == s]; f = lambda k: np.array([float(r[k]) for r in q])
    add("hump PIV", R["hump PIV"], xu, (f("y_c"), f("U"), f("uv"), f("uu"), f("vv")))
else: dropped.append("hump PIV")
# curved step
A = np.loadtxt(D / "curvedstep_bentaleb2012_les" / "columns.csv", delimiter=",", skiprows=1)
xs_ = [(A[A[:, 0] == t, 1].mean(), t) for t in np.unique(A[:, 0])]; xu, t = max(c for c in xs_ if c[0] < 0.812); m = A[:, 0] == t
add("curved step", R["curved step"], xu, (A[m, 2], A[m, 4], A[m, 10], A[m, 7], A[m, 8]))
# Krank
for re, xs in ((10595, 0.195), (5600, 0.156)):
    K = np.array([[float(v) for v in l.replace(",", " ").split()] for l in open(D / "periodic_hill_krank2018" / f"KKW_DNS_Periodic_Hill_Re{re}_Station01.dat") if l.strip() and not l.startswith("%")]); m = K[:, 0] < 2
    add(f"Krank hill {re}", R[f"Krank hill {re}"], 0.05, (K[m, 0], K[m, 1], K[m, 7], K[m, 4], K[m, 5]))
# Uzun hump
U5 = np.loadtxt(D / "hump_uzun2017_wrles" / "columns_retheta5000.csv", delimiter=",", skiprows=1)
cs = [(U5[U5[:, 0] == t][0, 1], t) for t in np.unique(U5[:, 0])]; cs = [c for c in cs if c[0] < g["xs_u"]]
xu, t = max(cs); a = U5[U5[:, 0] == t]; add("hump Uzun", R["hump Uzun"], xu, (a[:, 3] - a[:, 2], a[:, 5], a[:, 11], a[:, 8], a[:, 9]))
# Coleman
crs = g["crs"]
for c, xs in (("A", -0.849), ("B", -1.198), ("C", -1.439)):
    cols = crs.columns(c); cand = [(d["x"].mean(), k) for k, d in cols.items() if d["x"].mean() < xs]
    xu, k = max(cand); d = cols[k]; add(f"Coleman {c}", R[f"Coleman {c}"], xu, (d["y"], d["U"], d["uv"], d["uu"], d["vv"]))
# Gaussian bump, conv-div
for nm, f_, xs, rt in (("Gaussian bump", "gaussian_bump_uzun_malik_dns/bump2M_subset.npz", 0.102, 0.79), ("conv-div", "convdiv_channel_laval_dns/convdiv_lower.npz", 5.763, 0.95)):
    Z = np.load(D / f_); xc = Z["x"][:, 0]; i = int(np.where(xc < xs)[0].max())
    add(nm, rt, float(xc[i]), (Z["y"][i], Z["U"][i], Z["uv"][i], Z["uu"][i], Z["vv"][i]))
# Xiao: columns start at x_sep exactly -> check, drop if none strictly upstream
for nm in phx.cases():
    key = "X " + nm
    if flows[key]["Lb"] < 2: continue
    c = phx.case(nm); xcol = [float(np.mean(col["x"])) for col in c["columns"]]
    if min(xcol) < c["x_sep"] - 1e-9: print("UNEXPECTED upstream column in", nm)
    dropped.append(key)
print("flow | ratio_l | x of station | rho_uv up | tau* up")
for r in rows: print(f"  {r[0]:18s} {r[1]:.2f} {r[4]:+.4f} {r[2]:.3f} {r[3]:.5f}")
print(f"dropped (no station strictly upstream of x_s): {len(dropped)}: " + ", ".join(dropped))
A_ = np.array([r[1:4] for r in rows]); n = len(A_)
s1 = spearmanr(A_[:, 0], A_[:, 1]); s2 = spearmanr(A_[:, 0], A_[:, 2])
print(f"n used {n}: Spearman(ratio_l, rho_up) {s1.statistic:+.2f} (p {s1.pvalue:.3g}); Spearman(ratio_l, tau*_up) {s2.statistic:+.2f} (p {s2.pvalue:.3g})")
print("Frozen verdict:", "INHERITED" if max(s1.statistic, s2.statistic) >= 0.5 else "SET EARLY IN THE LAYER")
