"""I23 (SCREEN-GRADE diagnostic; declared 0e7a87c, amendment 1 ba051bc in ../../STATE.md): within-data-set v'2 budgets,
crest (curved-step LES, periodic-hill LES) against step (LMK DNS) at s = 0.64 and 0.96. One run: python i23.py > i23.out"""
import sys, pathlib, csv
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; D = HERE.parents[5] / "data"
for d in ("backstep_le_moin_kim1997", "curvedstep_bentaleb2012_les"): sys.path.insert(0, str(D / d))
import read_lmk, read_cbfs  # noqa: E402
WS = (0.05, 0.1, 0.2); TERMS = ("C", "P", "phi", "Dp", "Pi", "T", "Dnu", "eps", "sgs")
XR_LMK = 6.28   # Le, Moin & Kim 1997 reattachment length (paper); separation at the step edge x = 0

def frame(y, U, uv, vv, bud):
    """Peak height (shear-layer part), dU, delta_omega; window averages of each budget term x delta_omega/dU^3."""
    o = np.argsort(y); y, U, uv, vv = y[o], U[o], uv[o], vv[o]; bud = {k: v[o] for k, v in bud.items()}
    jm = int(np.argmin(U)); sel = np.arange(len(y)) >= jm
    DU = U.max() - U.min(); Uy = np.gradient(U, y); dw = DU / np.max(np.abs(Uy[sel]))
    yp = y[int(np.argmax(np.where(sel, -uv, -np.inf)))]
    win = {}
    for w in WS:
        yy = np.linspace(yp - w * dw, yp + w * dw, 41); yy = yy[(yy >= y[0]) & (yy <= y[-1])]
        win[w] = {k: float(np.mean(np.interp(yy, y, v))) * dw / DU**3 for k, v in bud.items()}
    vv_pk = float(np.interp(yp, y, vv)) / DU**2
    res = {k: win[0.1][k] for k in bud}; spread = {k: max(win[w][k] for w in WS) - min(win[w][k] for w in WS) for k in bud}
    return dict(t=res, sp=spread, DU=DU, dw=dw, yp=yp, vv=vv_pk)

def lmk(nnn):
    p = read_lmk.profile(nnn)
    a = np.array([[float(v) for v in l.split()] for l in open(D / "backstep_le_moin_kim1997" / f"rs22-{nnn}.dat") if l.strip() and not l.lstrip().startswith("#")])
    a = a[np.argsort(a[:, 0])]
    cols = dict(P=a[:, 1], T=a[:, 2], Dnu=a[:, 3], Pi=a[:, 4], eps_raw=a[:, 5], C_raw=a[:, 6])
    # sign convention check: which reading makes the balance close? (a) all columns gain-signed; (b) eps, C loss-signed
    ra = cols["P"] + cols["T"] + cols["Dnu"] + cols["Pi"] + cols["eps_raw"] + cols["C_raw"]
    rb = cols["P"] + cols["T"] + cols["Dnu"] + cols["Pi"] - cols["eps_raw"] - cols["C_raw"]
    conv = "a" if np.sum(np.abs(ra)) <= np.sum(np.abs(rb)) else "b"
    sgn = 1.0 if conv == "a" else -1.0
    C = sgn * cols["C_raw"]; eps = -sgn * cols["eps_raw"]                    # C as gain, eps as positive loss
    R = cols["P"] + cols["T"] + cols["Dnu"] + cols["Pi"] + C - eps
    yb = a[:, 0]; f = lambda q: np.interp(yb, p["y_h"], q)
    bud = dict(C=C, P=cols["P"], Pi=cols["Pi"], T=cols["T"], Dnu=cols["Dnu"], eps=eps, R=R)
    fr = frame(yb, f(p["U"]), f(p["uv"]), f(p["vrms"] ** 2), bud)
    fr["conv"] = conv; fr["x"] = p["x_h"]; fr["s"] = p["x_h"] / XR_LMK
    return fr

def curved(s):
    rows = list(csv.DictReader(l for l in open(D / "curvedstep_budgets_lardeau_les" / "columns_budgets.csv") if not l.startswith("#")))
    tg = sorted({float(r["x_target"]) for r in rows}); w = read_cbfs.wall(); neg = w["x"][w["tau_w"] < 0]
    xs, xr = float(neg.min()), float(neg.max()); xt = min(tg, key=lambda t: abs(t - (xs + s * (xr - xs))))
    sa = (xt - xs) / (xr - xs)
    if abs(sa - s) > 0.05: return None
    rr = [r for r in rows if float(r["x_target"]) == xt]; g = lambda q: np.array([float(r[q]) for r in rr])
    x = float(rr[0]["x/H"]); y = g("y/H")
    cols = read_cbfs.columns(); ck = min(cols, key=lambda k: abs(float(np.median(cols[k]["x"])) - x)); c = cols[ck]
    m = lambda q: np.interp(y, c["y"], c[q])
    bud = dict(C=-g("convection_vv"), P=g("production_vv"), phi=g("pres_strain_vv"), Dp=g("pres_diffusion_vv"),
               T=g("turb_transport_vv"), Dnu=g("visc_diffusion_vv"), eps=g("dissipation_vv"))
    bud["Pi"] = bud["phi"] + bud["Dp"]; bud["R"] = bud["C"] + bud["P"] + bud["Pi"] + bud["T"] + bud["Dnu"] - bud["eps"]
    fr = frame(y, m("U"), m("uv"), m("vv"), bud); fr["x"] = x; fr["s"] = sa; fr["xmean"] = float(np.median(c["x"]))
    return fr

def hill(s):
    rows = list(csv.DictReader(l for l in open(D / "periodic_hill_les_temmerman_budgets" / "columns.csv") if not l.startswith("#")))
    log = open(D / "periodic_hill_les_temmerman_budgets" / "make_columns.log").read()
    xs = float(log.split("x_sep ")[1].split()[0]); xr = float(log.split("x_reat ")[1].split()[0])
    tg = sorted({float(r["x_target"]) for r in rows}); xt = min(tg, key=lambda t: abs(t - (xs + s * (xr - xs))))
    sa = (xt - xs) / (xr - xs)
    if abs(sa - s) > 0.05: return None
    rr = [r for r in rows if float(r["x_target"]) == xt]; g = lambda q: np.array([float(r[q]) for r in rr])
    bud = dict(C=g("convection_vv"), P=g("production_vv"), phi=g("pres_strain_vv"), Dp=g("pres_diffusion_vv"),
               T=g("turb_transport_vv"), Dnu=g("visc_diffusion_vv"), eps=-g("dissipation_vv"), sgs=g("sgsterm_vv"))
    bud["Pi"] = bud["phi"] + bud["Dp"]
    bud["R"] = bud["C"] + bud["P"] + bud["Pi"] + bud["T"] + bud["Dnu"] + bud["sgs"] - bud["eps"]
    fr = frame(g("y"), g("u/Ub"), g("uv/Ub^2"), g("vv/Ub^2"), bud); fr["x"] = xt; fr["s"] = sa
    return fr

def show(name, fr):
    t, sp = fr["t"], fr["sp"]
    print("  %-34s x %.2f s %.3f  dU %.3f d_w %.4f  v'2/dU^2 %.4f" % (name, fr["x"], fr["s"], fr["DU"], fr["dw"], fr["vv"]))
    print("     " + "  ".join("%s %+.4f(+-%.4f)" % (k, t[k], sp[k]) for k in TERMS + ("R",) if k in t))

GAIN = ("C", "P", "Pi", "T", "Dnu")
def compare(cn, c, st):
    t, u = c["t"], st["t"]
    floor = lambda k: 2 * np.sqrt(c["sp"].get(k, 0) ** 2 + st["sp"].get(k, 0) ** 2 + st["t"]["R"] ** 2)
    Gc = sum(max(t[k], 0) for k in GAIN); Gs = sum(max(u[k], 0) for k in GAIN); dG = Gc - Gs
    largest_c = max(GAIN, key=lambda k: t[k]); largest_s = max(GAIN, key=lambda k: u[k])
    ratio = t["Pi"] / u["Pi"] if u["Pi"] > 0 else np.nan
    share = {k: (max(t[k], 0) - max(u[k], 0)) / dG if dG != 0 else np.nan for k in GAIN}
    void = abs(u["R"]) > 0.3 * max(u[k] for k in GAIN)
    c1 = largest_c == "Pi" and largest_s == "Pi"; c2 = ratio >= 1.2; c3 = share["Pi"] >= 0.5
    k1 = ratio <= 1.0; k2 = abs(t["Pi"] - u["Pi"]) < floor("Pi"); k3 = any(share[k] > 0.5 for k in GAIN if k != "Pi")
    verdict = "VOID (step residual > 30%)" if void else ("H-Pi" if (c1 and c2 and c3) else ("KILL H-Pi" if (k1 or k2 or k3) else "neither"))
    print("   %s vs step: G_c %.4f G_s %.4f (dG %+.4f); Pi ratio %.2f; Pi share of dG %.2f; floor(Pi) %.4f; largest gain c/s %s/%s" % (cn, Gc, Gs, dG, ratio, share["Pi"], floor("Pi"), largest_c, largest_s))
    print("     shares of dG: " + "  ".join("%s %+.2f" % (k, share[k]) for k in GAIN) + "  | phi_c %.4f Dp_c %.4f | v'2/dU^2 c/s %.2f" % (t["phi"], t["Dp"], c["vv"] / st["vv"]))
    carrier = max(GAIN, key=lambda k: share[k]) if dG > 0 else "n/a"
    print("     -> %s   (conditions: Pi largest both %s, ratio>=1.2 %s, share>=0.5 %s; kills: ratio<=1 %s, below floor %s, other term >0.5 %s; largest carrier %s)" % (verdict, c1, c2, c3, k1, k2, k3, carrier))
    return verdict

print("I23: v'2 budgets at the -u'v' peak, terms x delta_omega/dU^3 (window 0.1; +- = three-window spread). C gain-signed, eps positive loss.")
print("Pi = phi + Dp in the crest sets (split); LMK gives only the velocity-pressure-gradient term (not split).")
verdicts = {}
for s, nnn in ((0.64, 360), (0.96, 411)):
    print("\n==== s = %.2f" % s)
    st = lmk(nnn); show("LMK step (DNS) [sign conv %s]" % st["conv"], st)
    for cn, fn in (("curved step LES", curved), ("periodic hill LES", hill)):
        c = fn(s)
        if c is None: print("  %s: no column within +-0.05 of s" % cn); verdicts[(cn, s)] = "missing"; continue
        show(cn, c); verdicts[(cn, s)] = compare(cn, c, st)
print("\nINFO stations (no step counterpart): s = 0.25, 0.5")
for s in (0.25, 0.5):
    for cn, fn in (("curved step LES", curved), ("periodic hill LES", hill)):
        c = fn(s)
        if c is not None: show("%s s=%.2f" % (cn, s), c)
print("\nVERDICT per crest flow (both s must agree, else mixed):")
for cn in ("curved step LES", "periodic hill LES"):
    v = {verdicts[(cn, s)] for s in (0.64, 0.96)}
    print("  %-18s %s" % (cn, v.pop() if len(v) == 1 else "mixed " + str(sorted(v))))
print("Caveats: eps is a remainder in both crest sets (residual 0 by construction); LMK Pi not split, so the pressure-strain claim is for Pi = phi + Dp.")
