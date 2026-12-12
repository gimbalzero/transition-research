"""I22 (SCREEN-GRADE diagnostic, declared in ../../STATE.md "I22 declared", commit 28f960d): where the separated-layer
-u'v' excess sits. One run: python i22.py > i22.out. Paths file-relative."""
import sys, pathlib, csv
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; D = HERE.parents[5] / "data"
for d in ("hump_uzun2017_wrles", "curvedstep_bentaleb2012_les", "periodic_hill_krank2018",
          "periodic_hills_parameterized_xiao2020", "backstep_le_moin_kim1997", "separation_bubble_coleman2018"):
    sys.path.insert(0, str(D / d))
import read_uzun, read_cbfs, read_krank, read_phx, read_lmk, read_crs  # noqa: E402
WS = (0.05, 0.1, 0.2)

def peak(y, U, uu, vv, ww, uv, Vx=None):
    """Declared peak quantities on one column (y increasing). Returns dict or None."""
    o = np.argsort(y); y, U, uu, vv, ww, uv = (a[o] for a in (y, U, uu, vv, ww, uv))
    if Vx is not None: Vx = Vx[o]
    jm = int(np.argmin(U)); sel = np.arange(len(y)) >= jm
    DU = U.max() - U.min(); Uy = np.gradient(U, y)
    dw = DU / np.max(np.abs(Uy[sel]))
    jp = int(np.argmax(np.where(sel, -uv, -np.inf))); yp = y[jp]
    jv = int(np.argmax(np.where(sel, vv, -np.inf)))
    res = {}
    for w in WS:
        yy = np.linspace(yp - w * dw, yp + w * dw, 41); yy = yy[(yy >= y[0]) & (yy <= y[-1])]
        m = lambda a: float(np.mean(np.interp(yy, y, a)))
        s_uv, s_uu, s_vv, s_ww = -m(uv), m(uu), m(vv), m(ww)
        res[w] = dict(A=s_uv / s_vv, R=s_uv / np.sqrt(s_uu * s_vv), B=s_uv / (0.5 * (s_uu + s_vv + s_ww)),
                      V=s_vv / DU**2, S=s_uv / DU**2)
    ok = all(max(res[w][q] for w in WS) / min(res[w][q] for w in WS) <= 1.3 for q in "ARBVS"
             if min(res[w][q] for w in WS) > 0)
    ok = ok and all(res[w][q] > 0 for w in WS for q in "ARBVS")
    r = dict(res[0.1]); r["ok"] = ok; r["dw"] = dw; r["Yv"] = (y[jv] - yp) / dw
    r["F"] = float(uu[jp] * Vx[jp] / (vv[jp] * Uy[jp])) if Vx is not None and np.isfinite(Vx[jp]) else np.nan
    return r

def vx_from(cols_x, cols, i, yname, dw_guess=None):
    """dV/dx at column i by central differences of neighbours interpolated at the same y; nan at ends."""
    if i == 0 or i == len(cols) - 1: return None, np.inf
    a, b, c = cols[i - 1], cols[i], cols[i + 1]
    y = b[yname]
    Va = np.interp(y, *zip(*sorted(zip(a[yname], a["V"])))); Vc = np.interp(y, *zip(*sorted(zip(c[yname], c["V"]))))
    dx = cols_x[i + 1] - cols_x[i - 1]
    return (Vc - Va) / dx, dx / 2

def with_F(y, U, uu, vv, ww, uv, Vx, h):
    r0 = peak(y, U, uu, vv, ww, uv)
    if Vx is None or h > 0.5 * r0["dw"]: return r0
    return peak(y, U, uu, vv, ww, uv, Vx)

out = {"crest": [], "xiao": [], "step": [], "bubble": []}

# hump WRLES: x/c 0.70-1.05 every 0.05
hc = read_uzun.columns(); hk = sorted(hc); hx = np.array(hk)
for xt in np.arange(0.70, 1.0501, 0.05):
    i = int(np.argmin(np.abs(hx - xt))); c = hc[hk[i]]
    Vx, h = vx_from(hx, [hc[k] for k in hk], i, "y_c")
    r = with_F(c["y_c"], c["U"], c["uu"], c["vv"], c["ww"], c["uv"], Vx, h); r["case"] = "hump x/c %.2f" % xt
    out["crest"].append(r)
# curved step LES: every 0.5H inside the bubble (tau_w < 0)
w = read_cbfs.wall(); neg = w["x"][w["tau_w"] < 0]; cc = read_cbfs.columns(); ck = sorted(cc); cx = np.array(ck)
for xt in np.arange(np.ceil(neg.min() * 2) / 2, neg.max(), 0.5):
    i = int(np.argmin(np.abs(cx - xt))); c = cc[ck[i]]
    Vx, h = vx_from(cx, [cc[k] for k in ck], i, "y")
    r = with_F(c["y"], c["U"], c["uu"], c["vv"], c["ww"], c["uv"], Vx, h); r["case"] = "curved step x/H %.1f" % ck[i]
    out["crest"].append(r)
# Krank hill DNS, both Re: stations inside the bubble (bottom cf < 0); dV/dx not available
for re in (5600, 10595):
    wb = read_krank.wall(re, "bottom"); neg = wb["x_H"][wb["cf"] < 0]
    for n in range(1, 11):
        s = read_krank.station(re, n)
        if not (neg.min() < s["x_H"] < neg.max()): continue
        r = peak(s["y_H"], s["U"], s["uu"], s["vv"], s["ww"], s["uv"]); r["case"] = "Krank Re%d x/H %.1f" % (re, s["x_H"])
        out["crest"].append(r)
# Xiao hills (kill-only): columns k = 5-15 of all cases
for name in read_phx.cases():
    cs = read_phx.case(name)
    if "columns" not in cs: continue
    cols = cs["columns"]; xs = np.array([float(np.median(c["x"])) for c in cols])
    for k in range(5, 16):
        c = cols[k]; Vx, h = vx_from(xs, cols, k, "y")
        r = with_F(c["y"], c["U"], c["uu"], c["vv"], c["ww"], c["uv"], Vx, h); r["case"] = "Xiao %s k%d" % (name, k)
        out["xiao"].append(r)
# LMK step DNS x/h 4, 6 (no dV/dx)
for n in (360, 411):
    p = read_lmk.profile(n)
    r = peak(p["y_h"], p["U"], p["urms"]**2, p["vrms"]**2, p["wrms"]**2, p["uv"]); r["case"] = "LMK x/h %d" % p["x_h"]
    out["step"].append(r)
# Coleman A-C: every 0.25 x/Y inside the bubble
for case in "ABC":
    s = read_crs.surface(case); neg = s["x"][s["Cf"] < 0]; cl = read_crs.columns(case); kk = sorted(cl); kx = np.array(kk)
    for xt in np.arange(np.ceil(neg.min() * 4) / 4, neg.max(), 0.25):
        i = int(np.argmin(np.abs(kx - xt))); c = cl[kk[i]]
        Vx, h = vx_from(kx, [cl[k] for k in kk], i, "y")
        r = with_F(c["y"], c["U"], c["uu"], c["vv"], c["ww"], c["uv"], Vx, h); r["case"] = "Coleman %s x/Y %.2f" % (case, kk[i])
        out["bubble"].append(r)

# plane-layer reference: Rogers & Moser TBL centreline (fig. 14) and -uv = r_omega/(2 pi)
rows = [r for r in csv.DictReader(l for l in open(D / "mixing_layer_rogers_moser1994" / "fig14_normal_stresses.csv") if not l.startswith("#"))]
def at0(comp):
    p = sorted((float(r["xi"]), float(r["value"])) for r in rows if r["component"] == comp and r["case"] == "TBL")
    return float(np.interp(0.0, *zip(*p))), float(max(v for _, v in p))
(u2, u2m), (v2, v2m), (w2, w2m) = at0("u2"), at0("v2"), at0("w2")
r_om = 4.8 * 0.014; uv = r_om / (2 * np.pi)
ref = dict(A=uv / v2, R=uv / np.sqrt(u2 * v2), B=uv / (0.5 * (u2 + v2 + w2)), V=v2, S=uv)
e_dig, e_r = 0.0007, 0.0005 / 0.014                       # digitisation (absolute), r quoted to 2 digits
eref = dict(A=np.hypot(e_r, e_dig / v2), R=np.hypot(e_r, 0.5 * np.hypot(e_dig / u2, e_dig / v2)),
            B=np.hypot(e_r, np.sqrt(3) * e_dig / (u2 + v2 + w2)), V=e_dig / v2, S=e_r)
print("PLANE-LAYER REFERENCE (Rogers & Moser TBL, xi = 0): u2 %.4f v2 %.4f w2 %.4f (profile maxima %.4f %.4f %.4f), -uv %.4f" % (u2, v2, w2, u2m, v2m, w2m, uv))
for q in "ARBVS": print("  %s = %.4f +- %.0f%% (relative)" % (q, ref[q], 100 * eref[q]))
print("  Eisfeld 2021 (prior-art report): -uv/v2 0.66-0.69 plane layer, 0.68 boundary layer")

def table(g):
    print("\n==== %s" % g)
    print("  %-26s %6s %6s %6s %7s %7s %7s %6s %4s" % ("case", "A", "R", "B", "V", "S", "F", "Yv", "ok"))
    for r in out[g]:
        print("  %-26s %6.3f %6.3f %6.3f %7.4f %7.4f %7.3f %6.2f %4s" % (r["case"], r["A"], r["R"], r["B"], r["V"], r["S"], r["F"], r["Yv"], "y" if r["ok"] else "n"))
for g in out: table(g)

print("\nSUMMARY (stations passing the three-window rule only; medians [min-max]; ratio to plane-layer reference)")
med = {}
for g in out:
    ok = [r for r in out[g] if r["ok"]]
    print("  %-7s pass %d of %d" % (g, len(ok), len(out[g])))
    if not ok: continue
    med[g] = {}
    for q in "ARBVS":
        v = np.array([r[q] for r in ok]); med[g][q] = float(np.median(v))
        print("     %s median %.4f [%.4f-%.4f]  / ref %.2f" % (q, med[g][q], v.min(), v.max(), med[g][q] / ref[q]))
    F = np.array([r["F"] for r in ok]); F = F[np.isfinite(F)]
    print("     F median %s (n %d);  Yv median %.2f" % ("%.3f" % np.median(F) if len(F) else "n/a", len(F), np.median([r["Yv"] for r in ok])))

print("\nOUTCOME (crest group, declared rules)")
if "crest" in med:
    m = med["crest"]; a, rr, b, vr = (m[q] / ref[q] for q in "ARBV")
    within = lambda x, t: abs(x - 1) <= t
    if within(a, .15) and within(rr, .15) and vr >= 1.15: oc = "O1 (excess in v'2)"
    elif not within(a, .20) or not within(rr, .20): oc = "O2 (structure changes)"
    elif within(a, .15) and within(rr, .15) and within(b, .15) and vr < 1.15: oc = "O3 (null on these ratios)"
    else: oc = "mixed"
    print("  A/ref %.2f  R/ref %.2f  B/ref %.2f  V/ref %.2f  ->  %s" % (a, rr, b, vr, oc))
    ok = [r for r in out["crest"] if r["ok"] and np.isfinite(r["F"])]
    print("  first-term share |F| median %s (>= 0.2 means thin-layer production misses >= 20%%)" % ("%.3f" % np.median(np.abs([r["F"] for r in ok])) if ok else "n/a"))
    if len(ok) >= 4:
        from scipy.stats import spearmanr
        rho = spearmanr([abs(r["F"]) for r in ok], [r["V"] / ref["V"] for r in ok]).correlation
        print("  curvature rival: Spearman rho(|F|, V/V_ml) = %.2f over %d stations (>= 0.6 favours curvature)" % (rho, len(ok)))
    else:
        print("  curvature rival: fewer than 4 crest stations with F: not decidable")
    print("  re-entrainment rival: Yv median %.2f (<= -0.3 favours re-entrainment)" % np.median([r["Yv"] for r in out["crest"] if r["ok"]]))
print("  low-frequency motion and pressure-strain: not separable with these data (declared)")
