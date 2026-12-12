"""Diagnostic d3 (frozen at f1c1b1e): is -uv = C k^2/eps dU/dy one C across classes? Tests a ledger assumption; not evidence
for a law. Attached: Kitsios beta 1 and 39 (pseudo-dissipation .eps); Sillero and Bobke carry no eps (excluded)."""
import glob
import numpy as np
import scipy, sys
print(f"python {sys.version.split()[0]}, numpy {np.__version__}, scipy {scipy.__version__}")
import a24_common as C
print("labels: the attached class is APG-only (Kitsios beta 1 and 39; Sillero and Bobke carry no eps). Regions differ: attached uses the a17 wall_set region (y+ >= 30, 0.1 <= y/delta99 <= 0.9); Coleman, step and Xiao use raw points within +-delta_omega of the stress peak.")
def pts(y, U, uv, k, eps, mask):
    dU = np.gradient(U, y); t = -uv * np.sign(dU); a = np.abs(dU)
    m = mask & (t > 0) & (k > 0) & (eps > 0) & (a > 0)
    ce = t[m] * eps[m] / (k[m] ** 2 * a[m]); pe = t[m] * a[m] / eps[m]; lm = (np.sqrt(t[m]) / a[m]) / (k[m] ** 1.5 / eps[m])
    if m.sum() < 3: return None
    return dict(C=np.median(ce), P=np.median(pe), CP=np.median(ce * pe), lmL=np.median(lm), n=int(m.sum()))
def sep(y, U, uv, k, eps):
    o = np.argsort(y); y, U, uv, k, eps = y[o], U[o], uv[o], k[o], eps[o]
    km = int(np.argmax(U)); n, dw, ypk = C.raw_points_in_window(y[: km + 1], U[: km + 1], uv[: km + 1])
    return pts(y, U, uv, k, eps, np.abs(y - ypk) <= dw)
cls = {"attached (Kitsios)": [], "Coleman": [], "step": [], "Xiao": []}
for f in sorted(glob.glob(C.R + "apg_kitsios2017/kitsios2017_beta*_x*.dat")):
    hd = open(f).readline(); nu = float(hd.split("nu=")[1].split()[0]); ut = float(hd.split("u_tau=")[1].split()[0]); d99 = float(hd.split("delta99=")[1].split()[0])
    a = np.loadtxt(f, comments="#"); e = np.loadtxt(f[:-4] + ".eps", comments="#")
    y = a[:, 0]; eps = np.interp(y, e[:, 0], -e[:, 1]); k = (a[:, 2] + a[:, 3] + a[:, 4]) / 2
    m = (y * ut / nu >= 30) & (y / d99 >= 0.1) & (y / d99 <= 0.9)
    r = pts(y, a[:, 1], a[:, 5], k, eps, m)
    if r: cls["attached (Kitsios)"].append(r)
P = C._imp("periodic_hills_parameterized_xiao2020", "read_phx")
for nm in P.cases():
    rr = P.case(nm)
    if "columns" not in rr: continue
    for c in rr["columns"][1:20]:
        r = sep(c["y"], c["U"], c["uv"], (c["uu"] + c["vv"] + c["ww"]) / 2, np.abs(c["diss"]))
        if r: cls["Xiao"].append(r)
L_ = C._imp("backstep_le_moin_kim1997", "read_lmk")
for nnn in (360, 411):
    p = L_.profile(nnn); b = np.array([[float(v) for v in l.split()] for l in open(C.R + f"backstep_le_moin_kim1997/rskk-{nnn}.dat") if l.strip() and not l.startswith("#")])
    b = b[np.argsort(b[:, 0])]
    r = sep(p["y_h"], p["U"], p["uv"], (p["urms"] ** 2 + p["vrms"] ** 2 + p["wrms"] ** 2) / 2, np.interp(p["y_h"], b[:, 0], -b[:, 5]))
    if r: cls["step"].append(r)
S = C._imp("separation_bubble_coleman2018", "read_crs")
for case, xs, lb in (("C", -1.439, 1.838), ("A", -0.849, 1.272), ("B", -1.198, 1.415)):
    Cc = S.columns(case); keys = np.array(sorted(Cc)); nu = S.nu(case)
    for x in [float(keys[np.argmin(abs(keys - (xs + k * lb / 20)))]) for k in range(1, 20)]:
        c = Cc[x]; r = sep(c["y"], c["U"], c["uv"], (c["uu"] + c["vv"] + c["ww"]) / 2, nu * c["omega2"])
        if r: cls["Coleman"].append(r)
med = {}; ok_iqr = True
for name, v in cls.items():
    Cv = np.array([r["C"] for r in v]); CPv = np.array([r["CP"] for r in v])
    iq = (Cv.max() / Cv.min()) if len(Cv) <= 2 else np.percentile(Cv, 75) / np.percentile(Cv, 25)
    ok_iqr &= iq <= 2
    med[name] = (np.median(Cv), np.median([r["P"] for r in v]), np.median(CPv), np.median([r["lmL"] for r in v]))
    print(f"{name:20} stations {len(v):4d}  C_eff median {med[name][0]:.4f} (spread {iq:.2f})  P/eps {med[name][1]:.2f}  C*P/eps {med[name][2]:.4f}  l_m/L {med[name][3]:.3f}")
cm = [m[0] for m in med.values()]; cpm = [m[2] for m in med.values()]
fC = max(cm) / min(cm); fCP = max(cpm) / min(cpm)
print(f"C_eff class medians max/min {fC:.2f} (<= 1.3 required); within-class spreads all <= 2: {ok_iqr}")
print(f"reported: C_eff*(P/eps) class medians max/min {fCP:.2f} -> more constant group: {'C_eff*(P/eps)' if fCP < fC else 'C_eff'}")
print("VERDICT (frozen): assumption " + ("HOLDS" if (fC <= 1.3 and ok_iqr) else "FAILS"))
