"""Candidate H screen: theta_s / L_b vs growth ratio. Usage: python -I screen4.py <repo>. Screen-grade."""
import sys, io, contextlib, runpy, csv
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
here = Path(__file__).resolve().parent; R = Path(sys.argv[1]); D = R / "data"
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(here / "screens.py"), run_name="s")
    g3 = runpy.run_path(str(here / "screen3.py"), run_name="s3")
res, flows, station = g["res"], g["flows"], g["station"]
def theta(y, U):
    o = np.argsort(y); y, U = y[o] - y[o][0], U[o]; im = int(np.argmax(U)); y, U = y[:im + 1], U[:im + 1]; ue = U[-1]
    return float(np.trapezoid(U / ue * (1 - U / ue), y))
T = {}
T["D&S a0"] = 1.90 / 12.7; T["D&S a6"] = 1.93 / 12.7
A = np.loadtxt(D / "curvedstep_bentaleb2012_les" / "columns.csv", delimiter=",", skiprows=1)
xt = max(t for t in np.unique(A[:, 0]) if t <= 0.812); m = A[:, 0] == xt; T["curved step"] = theta(A[m, 2], A[m, 4])
for re, nm in ((10595, "Krank hill 10595"), (5600, "Krank hill 5600")):
    K = np.array([[float(v) for v in l.replace(",", " ").split()] for l in open(D / "periodic_hill_krank2018" / f"KKW_DNS_Periodic_Hill_Re{re}_Station01.dat") if l.strip() and not l.startswith("%")])
    T[nm] = theta(K[:, 0], K[:, 1])
U5 = np.loadtxt(D / "hump_uzun2017_wrles" / "columns_retheta5000.csv", delimiter=",", skiprows=1)
xs_u = g["xs_u"]; xt = max(t for t in np.unique(U5[:, 0]) if t <= xs_u); m = U5[:, 0] == xt
T["hump Uzun"] = theta(U5[m, 3] - U5[m, 2], U5[m, 5]); T["hump PIV"] = T["hump Uzun"]
crs = g["crs"]
for c, xs in {"A": -0.849, "B": -1.198, "C": -1.439}.items():
    cols = crs.columns(c); xt = max(t for t in cols if t <= xs); T[f"Coleman {c}"] = theta(cols[xt]["y"], cols[xt]["U"])
rows = []
for nm, th in T.items():
    o = res[nm]; Lb = flows[nm]["Lb"]; rows.append((nm, o["ratio_l"], th / Lb, o["rho"]))
B = np.load(D / "gaussian_bump_uzun_malik_dns" / "bump2M_subset.npz"); i = int(np.argmin(np.abs(B["x"][:, 0] - 0.102)))
C = np.load(D / "convdiv_channel_laval_dns" / "convdiv_lower.npz"); j = int(np.argmin(np.abs(C["x"][:, 0] - 5.763)))
H = np.load(D / "periodic_hill_balakumar2015_dns" / "hill_field.npz"); k = int(np.argmin(np.abs(H["x"][:, 0] - 0.233)))
def rho_mid(X, Y, U, uv, uu, vv, xs, xr):
    out = []
    for ii in range(X.shape[0]):
        x = X[ii, 0]
        if not (xs + 0.1 * (xr - xs) <= x <= xs + 0.75 * (xr - xs)): continue
        yy = Y[ii]; mm = yy <= yy[int(np.argmax(U[ii]))]; q = int(np.argmax(-uv[ii][mm]))
        out.append(-uv[ii][mm][q] / np.sqrt(uu[ii][mm][q] * vv[ii][mm][q]))
    return float(np.median(out))
extra = [("Gaussian bump DNS", 0.79, theta(B["y"][i], B["U"][i]) / 0.321, rho_mid(B["x"], B["y"], B["U"], B["uv"], B["uu"], B["vv"], 0.102, 0.423)),
         ("conv-div channel", 0.95, theta(C["y"][j], C["U"][j]) / 0.837, rho_mid(C["x"], C["y"], C["U"], C["uv"], C["uu"], C["vv"], 5.763, 6.600)),
         ("Balakumar hill 2800", 1.78, theta(H["y"][k], H["U"][k]) / 5.267, np.nan)]
rows += extra
print("flow | ratio_l | Theta = theta_s/L_b | rho_uv")
for r in rows: print(f"  {r[0]:20s} {r[1]:.2f} {r[2]:.4f} {r[3]:.3f}")
a = np.array([[r[1], r[2]] for r in rows]); s = spearmanr(a[:, 0], a[:, 1]); print(f"Spearman non-Xiao (n {len(a)}): {s.statistic:+.2f} p {s.pvalue:.4f}")
rr = np.array([[r[1], r[3]] for r in rows if np.isfinite(r[3])]); s2 = spearmanr(rr[:, 0], rr[:, 1]); print(f"Spearman(ratio_l, rho_uv) non-Xiao (n {len(rr)}): {s2.statistic:+.2f} p {s2.pvalue:.4f}")
phx = g["phx"]; X = []
for nm in phx.cases():
    key = "X " + nm
    if key not in flows or flows[key]["Lb"] < 2 or res.get(key) is None:
        o = g["analyse"](key) if key in flows else None
    else: o = res[key]
    if key not in flows or flows[key]["Lb"] < 2 or o is None: continue
    c = phx.case(nm); col = c["columns"][0]; X.append((nm, o["ratio_l"], theta(col["y"], col["U"]) / flows[key]["Lb"], o["rho"]))
x = np.array([[q[1], q[2], q[3]] for q in X]); s = spearmanr(x[:, 0], x[:, 1]); print(f"Spearman Xiao main (n {len(x)}): {s.statistic:+.2f} p {s.pvalue:.4f}")
for q in X: print(f"  {q[0]:20s} {q[1]:.2f} {q[2]:.4f}")
allr = np.concatenate([rr, x[:, [0, 2]]]); s3 = spearmanr(allr[:, 0], allr[:, 1]); print(f"Spearman(ratio_l, rho_uv) all (n {len(allr)}): {s3.statistic:+.2f} p {s3.pvalue:.2e}")
