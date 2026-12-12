"""Audition 10 = I20 (screen-grade; rule declared in STATE.md before this script was run).
Is the separated-layer stress a function of the local layer state? Hump (Greenblatt 2006 2-D PIV) against the
backward-facing step (Driver & Seegmiller 1985, alpha 0 and 6), at matched local groups; and by age x_s/theta0."""
import csv, sys
import numpy as np
R = "../../../../../data/"
sys.path.insert(0, R + "hump_greenblatt2006_2dpiv")
import read_2dpiv as RP

def cp_hump():
    a = np.array([[float(v) for v in l.split()] for l in open(R + "hump_greenblatt2006/noflow_cp.exp.dat")
                  if l.strip() and l.split()[0][0] in "-0123456789"])
    a = a[np.argsort(a[:, 0])]; return a[:, 0], a[:, 1]
def cp_step(ang):
    r = [x for x in csv.DictReader(l for l in open(R + "backstep_driver1985_profiles/cp_table2.csv") if not l.startswith("#"))
         if x["wall"] == "step_side" and int(float(x["roof_angle_deg"])) == ang]
    a = np.array(sorted((float(x["x_H"]), float(x["Cp"])) for x in r)); return a[:, 0], a[:, 1]

def column(y, U, V, uv, d):
    """y ascending; d = wall distance of each point. Returns the layer quantities or None."""
    dU = np.convolve(np.gradient(U, y), [.25, .5, .25], "same"); dU[0] = dU[1]; dU[-1] = dU[-2]
    kmin = int(np.argmin(U)); kmax = int(np.argmax(U))
    if kmax <= kmin + 3: return None
    Umax, Umin = U[kmax], U[kmin]; DU = Umax - Umin
    sel = np.arange(kmin, kmax + 1); ks = sel[np.argmax(dU[sel])]
    dw = DU / dU[ks]
    kp = int(np.argmax(-uv)); upk = -uv[kp]
    half = np.where(-uv > 0.5 * upk)[0]; buv = y[half.max()] - y[half.min()] if len(half) > 1 else np.nan
    seg = slice(kmin, kmax + 1); f = (U[seg] - Umin) * (Umax - U[seg]) / DU ** 2; th = np.trapezoid(f, y[seg])
    nut = upk / dU[kp]
    return dict(DU=DU, lam=DU / (Umax + Umin), dw=dw, buv=buv, th=th, s1=upk / DU ** 2, nut=nut, dpk=d[kp],
                phi=np.arctan2(V[kp], U[kp]), ypk=y[kp])

pts = []
# ---- hump ----
xs_c, cps = cp_hump()
for st in np.arange(0.70, 1.101, 0.025):
    n = 1 if st < 0.73 else (2 if st < 0.95 else 3)
    D = RP.load_region(n); I = np.argmin(abs(np.nanmean(np.where(D["mask"], D["x"], np.nan), 0) - st)); m = D["mask"][:, I]
    x, y, U, V, uv = (D[q][:, I][m] for q in ("x", "y", "U", "V", "uv")); o = np.argsort(y); x, y, U, V, uv = x[o], y[o], U[o], V[o], uv[o]
    yw = RP.wall_y(x); d = y - np.nan_to_num(yw)
    c = column(y, U, V, uv, d)
    if c is None: continue
    xm = float(np.mean(x)); c.update(flow="hump", x=xm, age=(xm - 0.665) / 0.003, dpdx=0.5 * np.interp(xm, xs_c, np.gradient(cps, xs_c)))
    pts.append(c)
# ---- step ----
th0 = {0: 1.9 / 12.7, 6: 1.93 / 12.7}   # theta at x/H = -4 (pitot_theta_ue.csv, step_z0), over H = 12.7 mm
for ang in (0, 6):
    rows = [r for r in csv.DictReader(l for l in open(R + f"backstep_driver1985_profiles/profiles_alpha{ang}.csv") if not l.startswith("#"))]
    xc, cc = cp_step(ang)
    for s in sorted(set(float(r["x_H"]) for r in rows)):
        if not (1.0 <= s <= 6.0): continue
        a = np.array([[float(r[q]) for q in ("y_H", "U", "V", "uv")] for r in rows if float(r["x_H"]) == s])
        a = a[np.argsort(a[:, 0])]; a = a[a[:, 0] < 3.0]
        c = column(a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 0])
        if c is None: continue
        c.update(flow=f"step{ang}", x=s, age=s / th0[ang], dpdx=0.5 * np.interp(s, xc, np.gradient(cc, xc)))
        pts.append(c)
# curvature: dphi/dx between neighbouring columns of the same flow
for fl in ("hump", "step0", "step6"):
    P = [p for p in pts if p["flow"] == fl]
    xx = np.array([p["x"] for p in P]); ph = np.array([p["phi"] for p in P]); k = np.gradient(ph, xx)
    for p, kk in zip(P, k): p["curv"] = kk
print(f"theta0 used: hump 0.003 c; step alpha0 {th0[0]:.3f} H, alpha6 {th0[6]:.3f} H (x/H = -4 Pitot)")
print("flow   x      DU     lam   d_w     b_uv    th_ml   -uv/DU2  nut/(DU dw)  dpk/dw  age   dp/dx    curv")
for p in pts:
    print(f"{p['flow']:6} {p['x']:6.3f} {p['DU']:.3f} {p['lam']:.2f} {p['dw']:.4f} {p['buv']:.4f} {p['th']:.4f} {p['s1']:.4f}  "
          f"{p['nut'] / (p['DU'] * p['dw']):.4f}      {p['dpk'] / p['dw']:.2f}  {p['age']:5.1f} {p['dpdx']:+.3f} {p['curv']:+.2f}")
H = [p for p in pts if p["flow"] == "hump"]; Sx = [p for p in pts if p["flow"] != "hump"]
W = {"dw": "delta_omega", "buv": "b_uv", "th": "theta_ml"}
def meas(p, w, which):
    return p["s1"] if which == "s1" else p["nut"] / (p["DU"] * p[w])
def grp(p, w, g):
    return {"g1": p["dpk"] / p[w], "g2": p["lam"], "g3": p[w] / p["DU"] ** 2 * p["dpdx"], "g4": p[w] * p["curv"], "age": p["age"]}[g]
def matched(w, g, which):
    gs = np.array([grp(p, w, g) for p in Sx]); ms = np.array([meas(p, w, which) for p in Sx]); o = np.argsort(gs); gs, ms = gs[o], ms[o]
    r = []
    for p in H:
        gh = grp(p, w, g)
        if gs[0] <= gh <= gs[-1] and np.isfinite(gh): r.append(meas(p, w, which) / np.interp(gh, gs, ms))
    return np.array(r)
dies = False; surv = True; out = []
print("\nPrimary joint match (|ln ratio of d_pk/delta| <= 0.25, |dlam| <= 0.2): median hump/step ratio")
for w in W:
    for which in ("s1", "s2"):
        r = [meas(h, w, which) / meas(s, w, which) for h in H for s in Sx
             if abs(np.log((h["dpk"] / h[w]) / (s["dpk"] / s[w]))) <= 0.25 and abs(h["lam"] - s["lam"]) <= 0.2]
        med = np.median(r) if r else np.nan
        print(f"  width {W[w]:11} {which}: pairs {len(r):3d}  median ratio {med:.2f}  range {min(r) if r else np.nan:.2f}-{max(r) if r else np.nan:.2f}")
        if not np.isfinite(med) or med < 1.4: surv = False
        if np.isfinite(med) and med < 1.4: dies = True; out.append(f"joint ratio {med:.2f} < 1.4 ({W[w]}, {which})")
print("\nSingle-group matching, s1 (hump/step ratio at matched group value; collapse = all in [0.8, 1.2])")
stat = {}
for w in W:
    for g in ("g1", "g2", "g3", "g4", "age"):
        r = matched(w, g, "s1")
        if len(r) < 3:
            print(f"  {W[w]:11} {g:4}: no overlap ({len(r)} matched)"); stat[(w, g)] = np.nan; continue
        col = bool(np.all((r >= 0.8) & (r <= 1.2))); stat[(w, g)] = abs(np.median(np.log(r)))
        print(f"  {W[w]:11} {g:4}: n {len(r):2d}  median {np.median(r):.2f}  range {r.min():.2f}-{r.max():.2f}  |median ln| {stat[(w, g)]:.2f}{'  COLLAPSE (seed)' if col else ''}")
        if col and g != "age": dies = True; out.append(f"group {g} collapses ({W[w]})")
for w in W:
    a = stat[(w, "age")]
    for g in ("g1", "g2", "g3", "g4"):
        if not (np.isfinite(a) and (np.isnan(stat[(w, g)]) or a < stat[(w, g)])): surv = False
print(f"\nVERDICT (declared rule): {'DIES: ' + '; '.join(out) if dies else ('SURVIVES' if surv else 'INCONCLUSIVE')} (screen-grade)")
