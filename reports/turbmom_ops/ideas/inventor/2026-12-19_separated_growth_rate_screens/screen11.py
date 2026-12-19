"""Near-detachment screen (addendum 11). Screen-grade. Usage: python -I screen11.py <repo>"""
import sys, io, contextlib, runpy, csv
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
here = Path(__file__).resolve().parent; D = Path(sys.argv[1]) / "data"
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(str(here / "screens.py"), run_name="s")
station, res = g["station"], g["res"]
F = {}   # name -> dict(ratio, xs, Lb, st=[(x, stationdict)], wall=(xw, yw) or 'sharp', cp=(xc, P))
num = lambda path: np.array([[float(v) for v in l.replace(",", " ").split()] for l in open(path) if l.strip() and l.strip()[0] in "-0123456789."])
# D&S
cpr = [r for r in csv.DictReader(l for l in open(D / "backstep_driver1985_profiles" / "cp_table2.csv") if not l.startswith("#"))]
for a, Lb in ((0, 6.26), (6, 8.30)):
    rr = [r for r in csv.DictReader(l for l in open(D / "backstep_driver1985_profiles" / f"profiles_alpha{a}.csv") if not l.startswith("#"))]
    st = []
    for x in sorted(set(float(r["x_H"]) for r in rr)):
        if 0 <= x / Lb <= 0.1:
            q = [r for r in rr if float(r["x_H"]) == x]; f = lambda k: np.array([float(r[k]) for r in q])
            st.append((x, station(f("y_H"), f("U"), f("uv"), f("uu"), f("vv"))))
    c = sorted((float(r["x_H"]), float(r["Cp"])) for r in cpr if r["wall"] == "step_side" and float(r["roof_angle_deg"]) == a)
    F[f"D&S a{a}"] = dict(ratio=res[f"D&S a{a}"]["ratio_l"], xs=0.0, Lb=Lb, st=st, wall="sharp",
                          cp=(np.array([q[0] for q in c if q[0] >= 0]), 0.5 * np.array([q[1] for q in c if q[0] >= 0])))
# curved step
A = np.loadtxt(D / "curvedstep_bentaleb2012_les" / "columns.csv", delimiter=",", skiprows=1); xs, Lb = 0.812, 4.348 - 0.812
st = []; xcol, pcol = [], []
for t in np.unique(A[:, 0]):
    a = A[A[:, 0] == t]; x = a[:, 1].mean(); xcol.append(x); pcol.append(a[np.argmin(a[:, 2]), 3])
    if 0 <= (x - xs) / Lb <= 0.1: st.append((x, station(a[:, 2], a[:, 4], a[:, 10], a[:, 7], a[:, 8], a[:, 9])))
W = num(D / "curvedstep_bentaleb2012_les" / "curvedbackstep_wallquantities.dat")
F["curved step"] = dict(ratio=res["curved step"]["ratio_l"], xs=xs, Lb=Lb, st=st, wall=(W[:, 0], W[:, 1]), cp=(np.array(xcol), np.array(pcol)))
# Krank (wall line from Balakumar's field of the same geometry)
H = np.load(D / "periodic_hill_balakumar2015_dns" / "hill_field.npz"); hw = (H["x"][:, 0].astype(float), H["y"][:, 0].astype(float))
for re, xs, xr in ((10595, 0.195, 4.508), (5600, 0.156, 5.031)):
    Lb = xr - xs; st = []
    for n, x in zip(range(1, 11), (0.05, 0.5, 1, 2, 3, 4, 5, 6, 7, 8)):
        if 0 <= (x - xs) / Lb <= 0.1:
            K = num(D / "periodic_hill_krank2018" / f"KKW_DNS_Periodic_Hill_Re{re}_Station{n:02d}.dat"); m = K[:, 0] < 2
            st.append((x, station(K[m, 0], K[m, 1], K[m, 7], K[m, 4], K[m, 5], K[m, 6])))
    C = num(D / "periodic_hill_krank2018" / f"KKW_DNS_Periodic_Hill_Re{re}_cf_cp_bottom.dat")
    F[f"Krank hill {re}"] = dict(ratio=res[f"Krank hill {re}"]["ratio_l"], xs=xs, Lb=Lb, st=st, wall=hw, cp=(C[:, 0], 0.5 * C[:, 2]))
# Uzun hump
U5 = np.loadtxt(D / "hump_uzun2017_wrles" / "columns_retheta5000.csv", delimiter=",", skiprows=1); xs, xr = g["xs_u"], g["xr_u"]; Lb = xr - xs
st = []; xw, yw = [], []
for t in np.unique(U5[:, 0]):
    a = U5[U5[:, 0] == t]; x = a[0, 1]; xw.append(x); yw.append(a[0, 2]); y = a[:, 3] - a[:, 2]; m = y <= y[int(np.argmax(a[:, 5]))]
    if 0 <= (x - xs) / Lb <= 0.1 and m.sum() > 10: st.append((x, station(y[m] + a[0, 2], a[m, 5], a[m, 11], a[m, 8], a[m, 9], a[m, 10])))
cpu = num(D / "hump_uzun2017_wrles" / "WallHump-Cp-Retheta5000.dat")
F["hump Uzun"] = dict(ratio=res["hump Uzun"]["ratio_l"], xs=xs, Lb=Lb, st=st, wall=(np.array(xw), np.array(yw)), cp=(cpu[:, 0], 0.5 * cpu[:, 1]))
# bump, conv-div
def fld(name, ratio, Z, xs, xr, cp):
    Lb = xr - xs; st = []; xc = Z["x"][:, 0].astype(float)
    for i in range(len(xc)):
        if 0 <= (xc[i] - xs) / Lb <= 0.1:
            y = Z["y"][i]; m = y <= y[int(np.argmax(Z["U"][i]))]
            if m.sum() > 10: st.append((xc[i], station(y[m], Z["U"][i][m], Z["uv"][i][m], Z["uu"][i][m], Z["vv"][i][m], Z["ww"][i][m])))
    F[name] = dict(ratio=ratio, xs=xs, Lb=Lb, st=st, wall=(xc, Z["y"][:, 0].astype(float)), cp=cp)
B = np.load(D / "gaussian_bump_uzun_malik_dns" / "bump2M_subset.npz"); cb = num(D / "gaussian_bump_uzun_malik_dns" / "SpeedBump-ReL-2M-Cp.dat")
fld("Gaussian bump", 0.79, B, 0.102, 0.423, (cb[:, 0], 0.5 * cb[:, 1]))
Cv = np.load(D / "convdiv_channel_laval_dns" / "convdiv_lower.npz"); S = num(D / "convdiv_channel_laval_dns" / "statistics_streamwise.dat")
fld("conv-div", 0.95, Cv, 5.763, 6.600, (S[:, 0], 0.5 * S[:, 4]))
# supplementary Coleman
crs = g["crs"]
for c, (xs, xr) in (("A", (-0.849, 0.423)), ("B", (-1.198, 0.217)), ("C", (-1.439, 0.399))):
    Lb = xr - xs; st = []
    for t, d in crs.columns(c).items():
        x = d["x"].mean()
        if 0 <= (x - xs) / Lb <= 0.1:
            m = d["y"] <= d["y"][int(np.argmax(d["U"]))]; st.append((x, station(d["y"][m], d["U"][m], d["uv"][m], d["uu"][m], d["vv"][m], d["ww"][m])))
    s = crs.surface(c)
    F[f"Coleman {c}"] = dict(ratio=res[f"Coleman {c}"]["ratio_l"], xs=xs, Lb=Lb, st=st, wall=(np.array([-10.0, 10.0]), np.zeros(2)), cp=(s["x"], 0.5 * s["Cp"]), supp=True)
def quantities(f):
    st = sorted(f["st"], key=lambda q: q[0]); xs, Lb = f["xs"], f["Lb"]; out = dict(n_st=len(st))
    x = np.array([q[0] for q in st]); sd = [q[1] for q in st]
    if f["wall"] == "sharp": ywf = lambda z: np.zeros_like(np.asarray(z, float))
    else: ywf = lambda z, w=f["wall"]: np.interp(z, w[0], w[1])
    dUs = np.array([s["dU"] for s in sd]); r = np.array([s["dU"] / s["Uc"] for s in sd])
    if len(st) >= 2:
        h = np.array([s["ym"] for s in sd]) - ywf(x)
        out["Q1"] = float(np.polyfit(x - xs, h, 1)[0])
        out["Q2"] = float(np.polyfit(x - xs, [s["dom"] for s in sd], 1)[0] / r.mean() / 0.059284)
    else: out["Q1"] = out["Q2"] = np.nan
    if len(st) >= 1:
        xc, P = f["cp"]; o = np.argsort(xc); xc, P = np.asarray(xc)[o], np.asarray(P)[o]
        dP = (np.interp(xs + 0.1 * Lb, xc, P) - np.interp(xs, xc, P)) / (0.1 * Lb)
        out["Q4"] = float(Lb * dP / dUs.mean() ** 2)
    else: out["Q4"] = np.nan
    if f["wall"] == "sharp": out["Q5"] = np.inf
    else:
        xw, yw = f["wall"]; m = np.abs(xw - xs) <= 0.05 * Lb
        if m.sum() >= 4:
            c2, c1, _ = np.polyfit(xw[m] - xs, yw[m], 2); out["Q5"] = float(-2 * c2 / (1 + c1 ** 2) ** 1.5 * Lb)
        else: out["Q5"] = np.nan
    return out
print("flow | ratio_l | stations in [0,0.1] | Q1 opening | Q2 early dom growth/own | Q4 L_b dP/dx/dU^2 | Q5 kappa_w L_b")
Q = {}
for nm, f in F.items():
    q = quantities(f); Q[nm] = q
    print(f"  {nm:18s}{' (supp)' if f.get('supp') else '       '} {f['ratio']:.2f} | {q['n_st']:2d} | {q['Q1']:+.3f} | {q['Q2']:+.2f} | {q['Q4']:+.3f} | {q['Q5']:+.2f}")
sign = {"Q1": +1, "Q2": +1, "Q4": -1, "Q5": -1}
print()
for k in ("Q1", "Q2", "Q4", "Q5"):
    for lab, names in (("primary", [n for n in F if not F[n].get("supp")]), ("primary+Coleman (reported only)", list(F))):
        v = [(F[n]["ratio"], Q[n][k]) for n in names if not np.isnan(Q[n][k])]
        n = len(v)
        if n < 3: print(f"{k} {lab}: n {n} -> too few"); continue
        s = spearmanr([a for a, _ in v], [b for _, b in v]).statistic
        if lab == "primary":
            verdict = "UNDECIDABLE (n<5)" if n < 5 else ("SURVIVES" if (np.sign(s) == sign[k] and abs(s) >= 0.7) else "KILLED")
        else: verdict = ""
        print(f"{k} {lab}: n {n} Spearman {s:+.2f} {verdict}")
