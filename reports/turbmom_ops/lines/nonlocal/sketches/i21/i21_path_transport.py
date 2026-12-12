"""I21 (SCREEN-GRADE, sketch lane): homogeneous-shear transport of SA, k-eps (Launder-Sharma high-Re) and k-omega 2006
along the measured peak-stress path of the separated layer, hump and step, with the inherited time scale T0 swept.
Declared in ../../STATE.md (section "I21 declared") before this script was written. Paths are file-relative.
"""
import csv, sys, pathlib
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[5]
D = ROOT / "data"
sys.path.insert(0, str(D / "hump_greenblatt2006_2dpiv")); sys.path.insert(0, str(D / "hump_uzun2017_wrles"))
sys.path.insert(0, str(D / "backstep_le_moin_kim1997"))
import read_2dpiv, read_uzun, read_lmk  # noqa: E402

# ------------------------------------------------------------------ fixed points (sympy)
print("FIXED POINTS (constant S, sympy)")
x = sp.symbols("x", positive=True)
Cm, C1, C2 = sp.Rational(9, 100), sp.Rational(144, 100), sp.Rational(192, 100)
xs = sp.solve(sp.Eq((C1 - 1) * Cm / x, (C2 - 1) * x), x)[0]
print("  k-eps: eps/(kS)* = %.4f, k growth per St %.4f, P/eps %.3f, -uv/k %.4f" % (xs, Cm / xs - xs, Cm / xs**2, Cm / xs))
bs, b0, al, Cl = sp.Rational(9, 100), sp.Rational(708, 10000), sp.Rational(13, 25), sp.Rational(7, 8)
y = sp.symbols("y", positive=True); ylim = Cl / sp.sqrt(bs)
yfree = sp.sqrt(al / b0)
ylimd = sp.solve(sp.Eq(al / ylim, b0 * y), y)[0]
print("  k-omega 2006: omega/S of the unlimited omega eq %.4f < limiter %.4f -> limited fixed point omega/S %.4f;"
      " k growth per St %.4f, P/eps %.3f, -uv/k %.4f" % (yfree, ylim, ylimd, 1 / ylim - bs * ylimd, (1 / ylim) / (bs * ylimd), 1 / ylim))
print("  SA: nu~ growth per St (no destruction) = c_b1 = 0.1355")

# ------------------------------------------------------------------ closures (state as logs where positive)
CMU, CE1, CE2 = 0.09, 1.44, 1.92
BS, B0, AL, CLIM = 0.09, 0.0708, 13 / 25, 7 / 8
CB1, CB2, SIG, KAP = 0.1355, 0.622, 2 / 3, 0.41
CW1 = CB1 / KAP**2 + (1 + CB2) / SIG; CW2, CW3 = 0.3, 2.0

def rhs(model, Sx, dx, Uc):
    """d(state)/dx along the path; state = (ln k, ln eps) / (ln k, ln omega) / (ln nu~)."""
    def f(xx, z):
        S = Sx(xx); u = Uc(xx)
        if model == "keps":
            k, e = np.exp(z); nut = CMU * k * k / e; P = nut * S * S
            return [(P - e) / k / u, (CE1 * P - CE2 * e) / k / u]
        if model == "komega":
            k, w = np.exp(z); wt = max(w, CLIM * S / np.sqrt(BS)); nut = k / wt; P = nut * S * S
            return [(P - BS * k * w) / k / u, (AL * w / k * P - B0 * w * w) / w / u]
        nu = np.exp(z[0]); d = dx(xx)
        St = S + nu / (KAP**2 * d * d) * 0.0                      # f_v2 -> 0 at nu~/nu >> 1 (declared)
        r = min(nu / max(St * KAP**2 * d * d, 1e-30), 10.0); g = r + CW2 * (r**6 - r)
        fw = g * ((1 + CW3**6) / (g**6 + CW3**6)) ** (1 / 6)
        return [(CB1 * St * nu - CW1 * fw * (nu / d) ** 2) / nu / u]
    return f

def uv_of(model, z, S):
    if model == "keps":
        k, e = np.exp(z); return CMU * k * k / e * S
    if model == "komega":
        k, w = np.exp(z); return k / max(w, CLIM * S / np.sqrt(BS)) * S
    return np.exp(z[0]) * S

# ------------------------------------------------------------------ path extraction
def quad_slope(yv, Uv, j):
    a, b = max(0, j - 2), min(len(yv), j + 3)
    return abs(np.polyfit(yv[a:b] - yv[j], Uv[a:b], 2)[1])

def path_from_columns(cols):
    """cols: list of (x, y, U, uv, k_or_None, ywall). Returns arrays along x of the peak path."""
    out = []
    for xx, yv, Uv, uvv, kv, yw in cols:
        o = np.argsort(yv); yv, Uv, uvv = yv[o], Uv[o], uvv[o]; kv = None if kv is None else kv[o]
        j = int(np.argmax(-uvv))
        if j < 2 or j > len(yv) - 3: continue
        out.append((xx, yv[j] - yw, Uv[j], 0.5 * (Uv.max() + Uv.min()), quad_slope(yv, Uv, j), -uvv[j],
                    np.nan if kv is None else kv[j]))
    a = np.array(sorted(out)); return dict(zip(("x", "d", "Up", "Um", "S", "uv", "k"), a.T))

def hump_piv():
    cols = []
    for n in (1, 2):
        r = read_2dpiv.load_region(n)
        for i in range(r["x"].shape[1]):
            m = r["mask"][:, i]
            if m.sum() < 10: continue
            xx = float(np.median(r["x"][m, i]))
            if not (0.66 <= xx <= 0.95): continue
            yv = r["y"][m, i]; yw = float(read_2dpiv.wall_y(np.array([xx]))[0])
            cols.append((xx, yv, r["U"][m, i], r["uv"][m, i], None, yw))
    return path_from_columns(cols)

def hump_les():
    cols = []
    for xt, c in read_uzun.columns().items():
        if 0.66 <= xt <= 1.00:
            k = 0.5 * (c["uu"] + c["vv"] + c["ww"])
            sel = c["d_c"] > 0.002                                  # above the thin reversed near-wall layer
            cols.append((float(np.median(c["x_c"])), c["d_c"][sel], c["U"][sel], c["uv"][sel], k[sel], 0.0))
    return path_from_columns(cols)

def step_ds(alpha):
    rows = [r for r in csv.DictReader(l for l in open(D / "backstep_driver1985_profiles" / f"profiles_alpha{alpha}.csv") if not l.startswith("#"))]
    cols = []
    for xh in sorted({float(r["x_H"]) for r in rows}):
        if not (1.0 <= xh <= 6.0): continue
        st = [r for r in rows if float(r["x_H"]) == xh and float(r["y_H"]) < 3.0]
        g = lambda q: np.array([float(r[q]) for r in st])
        cols.append((xh, g("y_H"), g("U"), g("uv"), 0.75 * (g("uu") + g("vv")), 0.0))
    return path_from_columns(cols)

# ------------------------------------------------------------------ integrate
TS = np.geomspace(0.3, 100, 41)

def run(path, model, k0, uc="Up"):
    xs_ = path["x"]; Sx = lambda q: np.interp(q, xs_, path["S"]); dx = lambda q: np.interp(q, xs_, path["d"])
    Uc = lambda q: max(np.interp(q, xs_, path[uc]), 1e-3)
    S0 = path["S"][0]; res = []
    for g in TS:
        T0 = g / S0
        if model == "keps": z0 = [np.log(k0), np.log(k0 / T0)]
        elif model == "komega": z0 = [np.log(k0), np.log(1 / (BS * T0))]
        else: z0 = [np.log(CMU * k0 * T0)]
        sol = solve_ivp(rhs(model, Sx, dx, Uc), [xs_[0], xs_[-1]], z0, method="LSODA", rtol=1e-8, atol=1e-10, dense_output=True)
        res.append(lambda q, sol=sol: uv_of(model, sol.sol(q), Sx(q)) if sol.status == 0 else np.nan)
    return res

def meas(path, q):
    return float(np.interp(q, path["x"], path["uv"]))

def fmt(v):
    return "  -  " if not np.isfinite(v) else "%5.2f" % v

flows = {"hump PIV": hump_piv(), "hump WRLES": hump_les(), "step a0": step_ds(0), "step a6": step_ds(6)}
for n, p in flows.items():
    print("\nPATH %-10s x %.3f-%.3f (%d st.) | start: S %.3f, -uv %.5f, k %s, d %.4f, U_c %.3f / %.3f | int S dt (U_c peak) %.1f, (U_c mean) %.1f"
          % (n, p["x"][0], p["x"][-1], len(p["x"]), p["S"][0], p["uv"][0], fmt(p["k"][0]) if np.isfinite(p["k"][0]) else "uv/0.3",
             p["d"][0], p["Up"][0], p["Um"][0], np.trapezoid(p["S"] / np.maximum(p["Up"], 1e-3), p["x"]),
             np.trapezoid(p["S"] / np.maximum(p["Um"], 1e-3), p["x"])))
k0s = {"hump PIV": flows["hump PIV"]["uv"][0] / 0.30, "hump WRLES": flows["hump WRLES"]["k"][0],
       "step a0": flows["step a0"]["k"][0], "step a6": flows["step a6"]["k"][0]}
targets = {"hump PIV": (0.80, 0.85), "hump WRLES": (0.80, 0.85), "step a0": (3.0, 4.0), "step a6": (3.0, 4.0)}

# upstream factor f
cU = read_uzun.columns()[0.65]; jU = int(np.argmax(-cU["uv"])); TSh = 0.5 * (cU["uu"][jU] + cU["vv"][jU] + cU["ww"][jU]) / -cU["uv"][jU]
rows = [r for r in csv.DictReader(l for l in open(D / "backstep_driver1985_profiles" / "profiles_alpha0.csv") if not l.startswith("#")) if float(r["x_H"]) == -1 and float(r["y_H"]) < 4]
jS = int(np.argmax([-float(r["uv"]) for r in rows])); TSs = 0.75 * (float(rows[jS]["uu"]) + float(rows[jS]["vv"])) / -float(rows[jS]["uv"])
fup = max(TSh / TSs, TSs / TSh, 1.5)
print("\nUPSTREAM equilibrium T S = k/|uv| at the separating BL stress peak: hump (WRLES x/c 0.65) %.2f, step (D&S x/H -1, k = 0.75(uu+vv)) %.2f -> f = %.2f"
      % (TSh, TSs, fup))

verdict = {}; NEED = {}
for model in ("SA", "keps", "komega"):
    print("\n==== %s: predicted/measured -uv at the targets, by T0*S0 (U_c = U at the peak)" % model)
    R = {}
    for n, p in flows.items():
        fs = run(p, model, k0s[n])
        R[n] = np.array([[f(q) / meas(p, q) for q in targets[n]] for f in fs])
    print("  T0S0  " + "  ".join("%-17s" % ("%s %g/%g" % (n, *targets[n])) for n in flows))
    for i, g in enumerate(TS):
        if i % 4 == 0 or i == len(TS) - 1:
            print("  %6.2f " % g + "  ".join("%5s %5s        " % (fmt(R[n][i, 0]), fmt(R[n][i, 1])) for n in flows))
    ok = lambda n, i: np.all(np.abs(R[n][i] - 1) <= 0.2)
    step_ok = [i for i in range(len(TS)) if ok("step a0", i)]
    hump_ok = [i for i in range(len(TS)) if ok("hump PIV", i)]
    k1 = bool(step_ok) and all(R["hump PIV"][i, 0] < 0.8 for i in step_ok)
    if step_ok and hump_ok:
        gap = 1.0 if set(step_ok) & set(hump_ok) else min(max(TS[a], TS[b]) / min(TS[a], TS[b]) for a in step_ok for b in hump_ok)
    else:
        gap = np.inf
    k2 = gap > fup
    best_h = np.nanmax(R["hump PIV"][:, 0])
    print("  step a0 within +-20%% at x/H 3 and 4 for T0S0 = %s" % ([round(TS[i], 2) for i in step_ok] or "none"))
    print("  hump PIV within +-20%% at x/c 0.80 and 0.85 for T0S0 = %s; best hump ratio at 0.80 over the grid %.2f" % ([round(TS[i], 2) for i in hump_ok] or "none", best_h))
    print("  hump PIV at 0.80 where the step works: %s" % ([fmt(R["hump PIV"][i, 0]) for i in step_ok] or "-"))
    print("  K1 (hump < 0.8 wherever the step works): %s | K2 (working T0S0 disjoint by more than f = %.2f; gap %s): %s"
          % (k1, fup, "inf" if not np.isfinite(gap) else "%.2f" % gap, k2))
    verdict[model] = "DEAD" if (k1 or k2) else "survives"
    print("  -> class 'inherited time scale within single-point transport' for %s: %s" % (model, verdict[model]))
    # second reading of U_c
    R2 = {n: np.array([[f(q) / meas(p, q) for q in targets[n]] for f in run(p, model, k0s[n], uc="Um")]) for n, p in flows.items()}
    s2 = [i for i in range(len(TS)) if np.all(np.abs(R2["step a0"][i] - 1) <= 0.2)]
    print("  second reading U_c = (Umax+Umin)/2: step a0 works at T0S0 %s; hump PIV best at 0.80 %.2f; hump at 0.80 where step works %s"
          % ([round(TS[i], 2) for i in s2] or "none", np.nanmax(R2["hump PIV"][:, 0]), [fmt(R2["hump PIV"][i, 0]) for i in s2] or "-"))

# ------------------------------------------------------------------ neglected terms (Le, Moin & Kim budgets)
    # where each flow is served, and the hump/step ratio of the needed T0S0 against the upstream-tied ratio
    for lab, RR in (("U_c peak", R), ("U_c mean", R2)):
        line = []
        for n in flows:
            w = [TS[i] for i in range(len(TS)) if np.all(np.abs(RR[n][i] - 1) <= 0.2)]
            line.append("%s %s" % (n, "%.2f-%.2f" % (min(w), max(w)) if w else "none"))
            NEED[(model, lab, n)] = (min(w), max(w)) if w else None
        print("  [%s] T0S0 within +-20%% at both targets: %s" % (lab, "; ".join(line)))

print("\nNEEDED T0S0 RATIO hump/step (geometric mid of each working interval) against the upstream-tied ratio TS_hump/TS_step = %.2f" % (TSh / TSs))
for model in ("SA", "keps", "komega"):
    for lab in ("U_c peak", "U_c mean"):
        for hn in ("hump PIV", "hump WRLES"):
            for sn in ("step a0", "step a6"):
                h, st_ = NEED.get((model, lab, hn)), NEED.get((model, lab, sn))
                if h and st_:
                    r = np.sqrt(h[0] * h[1]) / np.sqrt(st_[0] * st_[1])
                    print("  %-6s %-8s %-10s / %-7s needed %.2f  vs upstream-tied %.2f  (miss x%.1f)" % (model, lab, hn, sn, r, TSh / TSs, r / (TSh / TSs)))
print("\nNEGLECTED TERMS (I21-A): LMK budgets at the -uv peak, ratios to production")
for nnn in (360, 411):
    pr = read_lmk.profile(nnn); j = int(np.argmax(-pr["uv"])); yp = pr["y_h"][j]
    for b in ("rs12", "rskk"):
        a = np.array([[float(v) for v in l.split()] for l in open(D / "backstep_le_moin_kim1997" / f"{b}-{nnn}.dat") if l.strip() and not l.startswith("#")])
        jj = int(np.argmin(np.abs(a[:, 0] - yp))); P, TT, VD, VP, DS, CV = a[jj, 1:7]
        print("  x/h %g, %s at y/h %.3f: turb transport/P %+.2f, viscous diffusion/P %+.2f, convection/P %+.2f, (TT+VD)/P %+.2f"
              % (read_lmk.STATIONS[nnn], b, a[jj, 0], TT / P, VD / P, CV / P, (TT + VD) / P))
print("\nVERDICT (declared rule, U_c primary):", verdict)
