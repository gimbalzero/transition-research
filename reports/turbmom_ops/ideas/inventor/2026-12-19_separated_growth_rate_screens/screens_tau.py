"""Inventor screens A-E, separated-layer growth rate. Screen-grade. Usage: python -I screens.py <repo>"""
import csv, sys, importlib.util
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr

R = Path(sys.argv[1]); D = R / "data"
G_own, Gom_own = 0.007767, 0.059284

def mod(p):
    s = importlib.util.spec_from_file_location(p.stem + "_m", p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

def station(y, U, uv, uu=None, vv=None, ww=None, V=None):
    o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]
    uu = None if uu is None else uu[o]; vv = None if vv is None else vv[o]; ww = None if ww is None else ww[o]
    s = np.abs(np.gradient(U, y))
    i = int(np.argmax(-uv))
    lpk = np.sqrt(-uv[i]) / s[i]
    jlo = int(np.argmin(U[:i + 1])); jhi = i + int(np.argmax(U[i:]))
    dU = U[jhi] - U[jlo]; Uc = 0.5 * (U[jhi] + U[jlo])
    dom = dU / s[jlo:jhi + 1].max()
    seg = slice(jlo, jhi + 1)
    ym = float(np.interp(Uc, U[seg], y[seg])) if np.all(np.diff(U[seg]) > -1e-9) else float(y[jlo + int(np.argmin(np.abs(U[seg] - Uc)))])
    rho = -uv[i] / np.sqrt(uu[i] * vv[i]) if uu is not None else np.nan
    a = uu[i] / vv[i] if uu is not None else np.nan
    # external turbulence at the high-speed edge: first point above i with U >= 0.95 U_hi
    Te = np.nan
    if uu is not None:
        j = i + int(np.argmax(U[i:] >= U[jlo] + 0.95 * dU))
        k = 0.5 * (uu[j] + vv[j] + (ww[j] if ww is not None else 0.5 * (uu[j] + vv[j])))
        Te = np.sqrt(k) / dU
    return dict(tau=-uv[i] / dU ** 2, lpk=lpk, dom=dom, dU=dU, Uc=Uc, Uhi=U[jhi], Ulo=U[jlo], ym=ym, rho=rho, aniso=a, Te=Te)

flows = {}
def add(name, kind, xs, xr, recs):
    recs = sorted(recs, key=lambda r: r[0])
    flows[name] = dict(kind=kind, Lb=xr - xs, xi=np.array([x - xs for x, _ in recs]), st=[s for _, s in recs])

# --- core five
for a, Lb in ((0, 6.26), (6, 8.30)):
    rows = [r for r in csv.DictReader(l for l in open(D / "backstep_driver1985_profiles" / f"profiles_alpha{a}.csv") if not l.startswith("#"))]
    recs = []
    for x in sorted(set(float(r["x_H"]) for r in rows)):
        rr = [r for r in rows if float(r["x_H"]) == x]; g = lambda k: np.array([float(r[k]) for r in rr])
        if x <= 0: continue
        recs.append((x, station(g("y_H"), g("U"), g("uv"), g("uu"), g("vv"))))
    add(f"D&S a{a}", "sharp", 0.0, Lb, recs)
rows = [r for r in csv.DictReader(l for l in open(D / "hump_greenblatt2006" / "profiles_piv.csv") if not l.startswith("#"))]
recs = []
for st in sorted(set(r["station"] for r in rows), key=float):
    rr = [r for r in rows if r["station"] == st]; g = lambda k: np.array([float(r[k]) for r in rr])
    recs.append((float(np.mean(g("x_c"))), station(g("y_c"), g("U"), g("uv"), g("uu"), g("vv"))))
add("hump PIV", "smooth", 0.665, 1.11, recs)
rows = list(csv.DictReader(open(D / "curvedstep_bentaleb2012_les" / "columns.csv")))
recs = []
for xt in sorted(set(float(r["x_target"]) for r in rows)):
    rr = [r for r in rows if float(r["x_target"]) == xt]; g = lambda k: np.array([float(r[k]) for r in rr])
    if xt <= 0.812 or xt >= 4.348: continue
    recs.append((float(np.mean(g("x"))), station(g("y"), g("U"), g("uv"), g("uu"), g("vv"), g("ww"))))
add("curved step", "smooth", 0.812, 4.348, recs)
def krank(re, xs, xr, nm, kind):
    recs = []
    for n, x in zip(range(1, 11), (0.05, 0.5, 1, 2, 3, 4, 5, 6, 7, 8)):
        A = np.array([[float(v) for v in l.replace(",", " ").split()] for l in open(D / "periodic_hill_krank2018" / f"KKW_DNS_Periodic_Hill_Re{re}_Station{n:02d}.dat") if l.strip() and not l.startswith("%")])
        m = A[:, 0] < 2.0
        if xs < x < xr: recs.append((x, station(A[m, 0], A[m, 1], A[m, 7], A[m, 4], A[m, 5], A[m, 6])))
    add(nm, kind, xs, xr, recs)
krank(10595, 0.195, 4.508, "Krank hill 10595", "smooth")
CORE = list(flows)
# --- fresh
krank(5600, 0.156, 5.031, "Krank hill 5600", "smooth*")
cf = np.array([[float(v) for v in l.split()] for l in open(D / "hump_uzun2017_wrles" / "WallHump-Cf-Retheta5000.dat") if l.strip() and l.strip()[0] in "-0123456789"])
z = [cf[i, 0] for i in np.where(np.diff(np.sign(cf[:, 1])) != 0)[0] if 0.5 < cf[i, 0] < 1.4]
xs_u, xr_u = z[0], z[-1]
rows = np.loadtxt(D / "hump_uzun2017_wrles" / "columns_retheta5000.csv", delimiter=",", skiprows=1)
recs = []
for xt in np.unique(rows[:, 0]):
    A = rows[rows[:, 0] == xt]
    if not (xs_u < xt < xr_u): continue
    y = A[:, 3] - A[:, 2]; U = A[:, 5]; im = int(np.argmax(U)); m = y <= y[im]
    if m.sum() < 10: continue
    recs.append((float(A[0, 1]), station(y[m], U[m], A[m, 11], A[m, 8], A[m, 9], A[m, 10])))
add("hump Uzun", "smooth*", xs_u, xr_u, recs)
crs = mod(D / "separation_bubble_coleman2018" / "read_crs.py")
for c, (xs, xr) in {"A": (-0.849, 0.423), "B": (-1.198, 0.217), "C": (-1.439, 0.399)}.items():
    cols = crs.columns(c); recs = []
    for xt, d in cols.items():
        if not (xs < xt < xr): continue
        y, U = d["y"], d["U"]; im = int(np.argmax(U)); m = y <= y[im]
        recs.append((float(np.mean(d["x"])), station(y[m], U[m], d["uv"][m], d["uu"][m], d["vv"][m], d["ww"][m])))
    add(f"Coleman {c}", "smooth*", xs, xr, recs)
FRESH = [f for f in flows if f not in CORE]

def analyse(f):
    F = flows[f]; xi, Lb = F["xi"], F["Lb"]; S = F["st"]
    g = lambda k: np.array([s[k] for s in S])
    lpk, dom, dU, Uc, ym = g("lpk"), g("dom"), g("dU"), g("Uc"), g("ym")
    e = -np.gradient(Uc, xi) if len(xi) > 1 else np.zeros_like(xi)
    w = (xi / Lb >= 0.1) & (xi / Lb <= 0.75)
    if w.sum() < 2: return None
    r = dU / Uc
    out = dict(n=int(w.sum()))
    for q, v in (("l", lpk), ("om", dom)):
        b = np.polyfit(xi[w], v[w], 1)[0]
        kin = np.mean(v[w] * e[w] / Uc[w])
        out["b_" + q] = b; out["beta_" + q] = b / r[w].mean(); out["betaA_" + q] = (b - kin) / r[w].mean(); out["kin_" + q] = kin
    out["ratio_l"] = out["beta_l"] / G_own; out["ratio_om"] = out["beta_om"] / Gom_own
    out["ratioA_l"] = out["betaA_l"] / G_own; out["ratioA_om"] = out["betaA_om"] / Gom_own
    out["eps"] = float(np.mean(e[w] / (dU[w] / dom[w])))
    out["e_rel"] = float(np.mean(e[w] * Lb / Uc[w]))
    if w.sum() >= 3:
        c2 = np.polyfit(xi[w], ym[w], 2); xm = xi[w].mean(); slope = 2 * c2[0] * xm + c2[1]
        kap = 2 * c2[0] / (1 + slope ** 2) ** 1.5
        out["K"] = float(np.mean(Uc[w] * kap / (dU[w] / dom[w])))
    else: out["K"] = np.nan
    out["rho"] = float(np.nanmedian(g("rho")[w])); out["aniso"] = float(np.nanmedian(g("aniso")[w])); out["Te"] = float(np.nanmedian(g("Te")[w]))
    out["dUUc"] = float(r[w].mean())
    return out

res = {f: analyse(f) for f in flows}
print("flow | kind | n | ratio_l ratio_om | ratioA_l ratioA_om | kin_l/b_l | eps=e/S | e*Lb/Uc | K | rho_uv uu/vv | T_e | dU/Uc")
for f, o in res.items():
    if o is None: print(f, "too few stations"); continue
    print(f"{f:18s} {flows[f]['kind']:8s} {o['n']:3d} | {o['ratio_l']:.2f} {o['ratio_om']:.2f} | {o['ratioA_l']:.2f} {o['ratioA_om']:.2f} | "
          f"{o['kin_l']/o['b_l']:+.2f} | {o['eps']:+.4f} | {o['e_rel']:+.3f} | {o['K']:+.4f} | {o['rho']:.3f} {o['aniso']:.2f} | {o['Te']:.3f} | {o['dUUc']:.2f}")

med = lambda fl, k: float(np.median([res[f][k] for f in fl]))
SH = [f for f in CORE if flows[f]["kind"] == "sharp"]; SM = [f for f in CORE if flows[f]["kind"] == "smooth"]
print("\n== A kinematic stretching")
for q in ("l", "om"):
    print(f"  R_{q}: raw {med(SM,'beta_'+q)/med(SH,'beta_'+q):.2f}  corrected {med(SM,'betaA_'+q)/med(SH,'betaA_'+q):.2f}")
print("== B extra-strain, alpha from curved step")
eps_cs = res["curved step"]["eps"]; al = (res["curved step"]["ratio_l"] - 1) / eps_cs
print(f"  alpha = {al:.1f}")
for f in [x for x in flows if x != "curved step"]:
    o = res[f]
    if o is None: continue
    p = 1 + al * o["eps"]; print(f"  {f:18s} pred {p:.2f} meas {o['ratio_l']:.2f} pred/meas {p/o['ratio_l']:.2f}")
print("== C curvature K: sharp median %.4f smooth median %.4f" % (med(SH, "K"), med(SM, "K")))
print("== D rho_uv: sharp median %.3f smooth median %.3f" % (med(SH, "rho"), med(SM, "rho")))
print("== E T_e: sharp median %.3f smooth median %.3f" % (med(SH, "Te"), med(SM, "Te")))

# ---- Xiao dose-response
phx = mod(D / "periodic_hills_parameterized_xiao2020" / "read_phx.py")
print("\n== Xiao 29 hills (Re 5600)")
X = []
for nm in phx.cases():
    c = phx.case(nm); xs, xr = c["x_sep"], c["x_reat"]; Lb = xr - xs
    recs = []
    for col in c["columns"]:
        y, U = col["y"], col["U"]
        if len(y) < 20: continue
        im = int(np.argmax(U)); m = y <= y[im]
        if m.sum() < 10: continue
        try: recs.append((float(np.mean(col["x"])), station(y[m], U[m], col["uv"][m], col["uu"][m], col["vv"][m], col["ww"][m])))
        except Exception: pass
    add("X " + nm, "xiao", xs, xr, recs)
    o = analyse("X " + nm)
    if o is None: continue
    # detachment sharpness: L_b * |d u_near/dx| at x_sep / U_e-ish (u_near is at 0.02H)
    x, un = c["x"], c["u_near"]
    j = int(np.argmin(np.abs(x - xs))); sl = np.gradient(un, x)[max(j - 2, 0):j + 3].mean()
    o["sharp"] = float(abs(sl) * Lb); o["Lb"] = Lb; o["nm"] = nm
    X.append(o)
    print(f"  {nm} Lb {Lb:.2f} n {o['n']} ratio_l {o['ratio_l']:.2f} ratio_om {o['ratio_om']:.2f} A_l {o['ratioA_l']:.2f} eps {o['eps']:+.4f} "
          f"K {o['K']:+.4f} rho {o['rho']:.3f} Te {o['Te']:.3f} sharp {o['sharp']:.2f}")
rl = np.array([o["ratio_l"] for o in X])
for k in ("eps", "K", "rho", "Te", "sharp", "e_rel"):
    v = np.array([o[k] for o in X]); s = spearmanr(rl, v)
    print(f"  Spearman(ratio_l, {k}) = {s.statistic:+.2f} (p {s.pvalue:.3f})")
alpha_by = {}
for o in X:
    a = float(o["nm"][4:6]) if o["nm"][4:6].isdigit() else o["nm"]
    alpha_by.setdefault(o["nm"][:6], []).append(o["ratio_l"])
print("  ratio_l by alpha group:", {k: round(float(np.median(v)), 2) for k, v in sorted(alpha_by.items())})
print("  B (alpha from curved step) on Xiao: median pred/meas %.2f, IQR %s" % (
    np.median([(1 + al * o['eps']) / o['ratio_l'] for o in X]),
    np.round(np.percentile([(1 + al * o['eps']) / o['ratio_l'] for o in X], [25, 75]), 2)))
print("  A on Xiao: median ratioA_l %.2f (raw %.2f)" % (np.median([o['ratioA_l'] for o in X]), np.median(rl)))
