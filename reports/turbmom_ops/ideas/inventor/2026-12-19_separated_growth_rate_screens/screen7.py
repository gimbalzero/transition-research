"""Candidate J screen: pressure-supported stress. Usage: python -I screen7.py <repo>. Screen-grade."""
import sys, io, contextlib, runpy, csv
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
here = Path(__file__).resolve().parent; R = Path(sys.argv[1]); D = R / "data"
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(here / "screens.py"), run_name="s")
def peak(y, U, uv):
    o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]; i = int(np.argmax(-uv))
    jlo = int(np.argmin(U[:i + 1])); jhi = i + int(np.argmax(U[i:])); return y[i] - y[0], -uv[i], U[jhi] - U[jlo]
out = {}
def flow(name, ratio, profs, xs, xr, xcp, dPdx_of):
    """profs: (x, y, U, uv), y measured so that y[0] is the wall."""
    sig, Pi = [], []
    gx = np.gradient(dPdx_of, xcp)
    for x, y, U, uv in profs:
        if not (0.1 <= (x - xs) / (xr - xs) <= 0.75): continue
        h, tau, dU = peak(y, U, uv); dp = float(np.interp(x, xcp, gx))
        sig.append(h * dp / dU ** 2); Pi.append(h * dp / tau)
    out[name] = (ratio, float(np.median(sig)), float(np.median(Pi)))
# D&S
cp = [r for r in csv.DictReader(l for l in open(D / "backstep_driver1985_profiles" / "cp_table2.csv") if not l.startswith("#"))]
for a, Lb, rt in ((0, 6.26, 1.02), (6, 8.30, 1.06)):
    c = sorted((float(r["x_H"]), float(r["Cp"])) for r in cp if r["wall"] == "step_side" and float(r["roof_angle_deg"]) == a)
    xc, P = np.array([q[0] for q in c]), 0.5 * np.array([q[1] for q in c])
    rows = [r for r in csv.DictReader(l for l in open(D / "backstep_driver1985_profiles" / f"profiles_alpha{a}.csv") if not l.startswith("#"))]
    pr = []
    for x in sorted(set(float(r["x_H"]) for r in rows)):
        rr = [r for r in rows if float(r["x_H"]) == x]; f = lambda k: np.array([float(r[k]) for r in rr]); pr.append((x, f("y_H"), f("U"), f("uv")))
    m = xc > 0; flow(f"D&S a{a}", rt, pr, 0, Lb, xc[m], P[m])
# curved step: p in the columns (wall value); check scale against the wall-quantities C_p
A = np.loadtxt(D / "curvedstep_bentaleb2012_les" / "columns.csv", delimiter=",", skiprows=1)
W = np.array([[float(v) for v in l.split()] for l in open(D / "curvedstep_bentaleb2012_les" / "curvedbackstep_wallquantities.dat") if l.strip() and l.strip()[0] in "-0123456789"])
xt = np.unique(A[:, 0]); xw = np.array([A[A[:, 0] == t, 1].mean() for t in xt]); pw = np.array([A[A[:, 0] == t, 3][np.argmin(A[A[:, 0] == t, 2])] for t in xt])
cpw = np.interp(xw, W[:, 0], W[:, 2]); k = np.polyfit(cpw - cpw.mean(), pw - pw.mean(), 1)[0]
print(f"curved step: column p vs wall C_p slope {k:.3f} (0.5 means p = C_p/2)")
pr = [(xw[i], A[A[:, 0] == t, 2], A[A[:, 0] == t, 4], A[A[:, 0] == t, 10]) for i, t in enumerate(xt)]
flow("curved step", 2.29, pr, 0.812, 4.348, xw, pw)
# Krank
for re, xs, xr, rt in ((10595, 0.195, 4.508, 2.21), (5600, 0.156, 5.031, 2.07)):
    C = np.array([[float(v) for v in l.replace(",", " ").split()] for l in open(D / "periodic_hill_krank2018" / f"KKW_DNS_Periodic_Hill_Re{re}_cf_cp_bottom.dat") if l.strip() and not l.startswith("%")])
    pr = []
    for n, x in zip(range(1, 11), (0.05, 0.5, 1, 2, 3, 4, 5, 6, 7, 8)):
        K = np.array([[float(v) for v in l.replace(",", " ").split()] for l in open(D / "periodic_hill_krank2018" / f"KKW_DNS_Periodic_Hill_Re{re}_Station{n:02d}.dat") if l.strip() and not l.startswith("%")]); m = K[:, 0] < 2
        pr.append((x, K[m, 0], K[m, 1], K[m, 7]))
    flow(f"Krank hill {re}", rt, pr, xs, xr, C[:, 0], 0.5 * C[:, 2])
# hump Uzun and PIV (Uzun C_p for both; PIV y measured from the wall? use y - min)
cpu = np.array([[float(v) for v in l.split()] for l in open(D / "hump_uzun2017_wrles" / "WallHump-Cp-Retheta5000.dat") if l.strip() and l.strip()[0] in "-0123456789"])
U5 = np.loadtxt(D / "hump_uzun2017_wrles" / "columns_retheta5000.csv", delimiter=",", skiprows=1); pr = []
for t in np.unique(U5[:, 0]):
    a = U5[U5[:, 0] == t]; y = a[:, 3] - a[:, 2]; m = y <= y[int(np.argmax(a[:, 5]))]
    if m.sum() > 10: pr.append((a[0, 1], y[m], a[m, 5], a[m, 11]))
flow("hump Uzun", 1.51, pr, g["xs_u"], 1.1 if "xr_u" not in g else g["xr_u"], cpu[:, 0], 0.5 * cpu[:, 1])
yw_of = lambda x: np.interp(x, [U5[U5[:, 0] == t][0, 1] for t in np.unique(U5[:, 0])], [U5[U5[:, 0] == t][0, 2] for t in np.unique(U5[:, 0])])
rows = [r for r in csv.DictReader(l for l in open(D / "hump_greenblatt2006" / "profiles_piv.csv") if not l.startswith("#"))]; pr = []
for st in sorted(set(r["station"] for r in rows), key=float):
    rr = [r for r in rows if r["station"] == st]; f = lambda k: np.array([float(r[k]) for r in rr]); x = f("x_c").mean()
    pr.append((x, np.concatenate([[yw_of(x)], f("y_c")]), np.concatenate([[0], f("U")]), np.concatenate([[0], f("uv")])))
flow("hump PIV", 1.72, pr, 0.665, 1.11, cpu[:, 0], 0.5 * cpu[:, 1])
# Coleman
crs = g["crs"]
for c, (xs, xr), rt in (("A", (-0.849, 0.423), 0.56), ("B", (-1.198, 0.217), 0.52), ("C", (-1.439, 0.399), 0.29)):
    s = crs.surface(c); cols = crs.columns(c); pr = []
    for t, d in cols.items():
        m = d["y"] <= d["y"][int(np.argmax(d["U"]))]; pr.append((d["x"].mean(), d["y"][m], d["U"][m], d["uv"][m]))
    flow(f"Coleman {c}", rt, pr, xs, xr, s["x"], 0.5 * s["Cp"])
# Gaussian bump
B = np.load(D / "gaussian_bump_uzun_malik_dns" / "bump2M_subset.npz")
cb = np.array([[float(v) for v in l.split()] for l in open(D / "gaussian_bump_uzun_malik_dns" / "SpeedBump-ReL-2M-Cp.dat") if l.strip() and l.strip()[0] in "-0123456789"])
pr = []
for i in range(0, B["x"].shape[0], 4):
    y = B["y"][i]; m = y <= y[int(np.argmax(B["U"][i]))]; pr.append((float(B["x"][i, 0]), y[m], B["U"][i][m], B["uv"][i][m]))
flow("Gaussian bump", 0.79, pr, 0.102, 0.423, cb[:, 0], 0.5 * cb[:, 1])
# Balakumar
H = np.load(D / "periodic_hill_balakumar2015_dns" / "hill_field.npz"); lines = open(D / "periodic_hill_balakumar2015_dns" / "CP.dat").read().split("ZONE")
cl = np.array([[float(v) for v in l.split()] for l in lines[1].splitlines()[1:] if l.strip() and l.strip()[0] in "-0123456789"])
pr = []
for i in range(0, H["x"].shape[0], 10):
    y = H["y"][i]; m = y <= y[int(np.argmax(H["U"][i]))]; pr.append((float(H["x"][i, 0]), y[m], H["U"][i][m], -H["minus_uv"][i][m]))
flow("Balakumar hill 2800", 1.78, pr, 0.233, 5.50, cl[:, 0], 0.5 * cl[:, 1])
print("flow | ratio_l | sigma_p = h dP/dx / dU^2 | Pi = h dP/dx / (-uv_pk)")
for k_, (r, s_, p_) in out.items(): print(f"  {k_:22s} {r:.2f} {s_:+.4f} {p_:+.2f}")
a = np.array(list(out.values())); s = spearmanr(a[:, 0], a[:, 1]); print(f"Spearman(ratio_l, sigma_p) n {len(a)}: {s.statistic:+.2f} p {s.pvalue:.4f}")
s = spearmanr(a[:, 0], a[:, 2]); print(f"Spearman(ratio_l, Pi) n {len(a)}: {s.statistic:+.2f} p {s.pvalue:.4f}")
print("closure's own ML peak stress/dU^2 = 0.131^2 =", round(0.131 ** 2, 4))
