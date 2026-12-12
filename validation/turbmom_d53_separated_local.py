"""D53 check script: the separated-layer stress is not a function of the local layer state (class statement).
Exact part (sympy): every group and measure is invariant under each experiment's own rescaling, so hump and step can
be compared without shared reference scales. Data part (screen data, committed files only): per-column layer
quantities; joint exact matching by Delaunay interpolation in (d_pk/delta, lambda) and in (d_pk/delta, lambda,
(delta/DU^2) dp/ds); single-group matching; age x_s/theta0; the claim threshold at the error edge (raw ratio > 1.44).
Paths are relative to this file; run from anywhere."""
import csv, sys
from pathlib import Path
import numpy as np
import sympy as sp
from scipy.interpolate import LinearNDInterpolator
R = str(Path(__file__).resolve().parents[1] / "data") + "/"
sys.path.insert(0, R + "hump_greenblatt2006_2dpiv")
import read_2dpiv as RP

# ---------- 0. exact part ----------
a_, b_ = sp.symbols("a b", positive=True)
DU, d, dl, uv, dUdy, dpdx, curv, xs, th0 = sp.symbols("DU d delta uv dUdy dpdx curv x_s theta0")
groups = {"s1 = -uv/DU^2": -uv / DU**2, "s2 = nu_t/(DU delta)": (-uv / dUdy) / (DU * dl), "g1 = d_pk/delta": d / dl,
          "g3 = (delta/DU^2) dp/ds": dl / DU**2 * dpdx, "g4 = delta/R": dl * curv, "age = x_s/theta0": xs / th0}
scale = {DU: a_ * DU, d: b_ * d, dl: b_ * dl, uv: a_**2 * uv, dUdy: a_ / b_ * dUdy, dpdx: a_**2 / b_ * dpdx,
         curv: curv / b_, xs: b_ * xs, th0: b_ * th0}
print("0. invariance under U -> aU, lengths -> bL, p -> a^2 p, uv -> a^2 uv (sympy; 0 = invariant):")
for k, g in groups.items():
    print(f"   {k}: {sp.simplify(g.subs(scale, simultaneous=True) - g)}")
print("   g2 = lambda = DU/(Umax+Umin): ratio of velocities, invariant under U -> aU (0 =",
      sp.simplify((a_ * DU) / (a_ * sp.Symbol('Us')) - DU / sp.Symbol('Us')), ")")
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
print("1. per-column layer quantities (data step)")
print(f"   theta0 used: hump 0.003 c; step alpha0 {th0[0]:.3f} H, alpha6 {th0[6]:.3f} H (x/H = -4 Pitot)")
print("   flow   x      DU     lam   d_w     b_uv    th_ml   -uv/DU2  nut/(DU dw)  dpk/dw  age   dp/dx    curv")
for p in pts:
    print(f"   {p['flow']:6} {p['x']:6.3f} {p['DU']:.3f} {p['lam']:.2f} {p['dw']:.4f} {p['buv']:.4f} {p['th']:.4f} {p['s1']:.4f}  "
          f"{p['nut'] / (p['DU'] * p['dw']):.4f}      {p['dpk'] / p['dw']:.2f}  {p['age']:5.1f} {p['dpdx']:+.3f} {p['curv']:+.2f}")

H = [p for p in pts if p["flow"] == "hump"]; Sx = [p for p in pts if p["flow"] != "hump"]
W = {"dw": "delta_omega", "buv": "b_uv", "th": "theta_ml"}
def meas(p, w, which):
    return p["s1"] if which == "s1" else p["nut"] / (p["DU"] * p[w])
def grp(p, w, g):
    return {"g1": p["dpk"] / p[w], "g2": p["lam"], "g3": p[w] / p["DU"] ** 2 * p["dpdx"], "g4": p[w] * p["curv"], "age": p["age"]}[g]
EDGE = 1.2 * 1.2
claim = []
for gs_, lab in ((("g1", "g2"), "2. joint exact match in (d_pk/delta, lambda)"), (("g1", "g2", "g3"), "3. joint exact match in (d_pk/delta, lambda, dp/ds group)")):
    print(f"\n{lab}: hump/step ratio at hump points inside the step hull (Delaunay linear interpolation)")
    for w in W:
        G = np.array([[grp(p, w, g) for g in gs_] for p in Sx])
        try:
            sc = G.std(0); sc[sc == 0] = 1
            for which in ("s1", "s2"):
                f = LinearNDInterpolator(G / sc, np.array([meas(p, w, which) for p in Sx]))
                r = np.array([meas(h, w, which) / f(*(np.array([grp(h, w, g) for g in gs_]) / sc)) for h in H])
                r = r[np.isfinite(r)]
                if len(r) < 3:
                    print(f"   {W[w]:11} {which}: {len(r)} matched points (< 3): not scored"); continue
                med = float(np.median(r)); ok = med > EDGE
                print(f"   {W[w]:11} {which}: n {len(r):2d}  median {med:.2f}  range {r.min():.2f}-{r.max():.2f}  at the uv error edge {med / 1.2:.2f}  "
                      f"{'counts (> 1.44)' if ok else 'EXCLUDED from the claim (<= 1.44)'}")
                claim.append((lab[:2], w, which, ok))
        except Exception as e:
            print(f"   {W[w]:11}: triangulation failed ({type(e).__name__}): not scored")
print("\n4. single-group matching, s1 (interpolation in the group; collapse = all ratios in [0.8, 1.2])")
for w in W:
    for g in ("g1", "g2", "g3", "g4", "age"):
        gs = np.array([grp(p, w, g) for p in Sx]); ms = np.array([meas(p, w, "s1") for p in Sx]); o = np.argsort(gs); gs, ms = gs[o], ms[o]
        r = np.array([meas(p, w, "s1") / np.interp(grp(p, w, g), gs, ms) for p in H if gs[0] <= grp(p, w, g) <= gs[-1]])
        if len(r) < 3:
            print(f"   {W[w]:11} {g:4}: {len(r)} matched (< 3)"); continue
        col = bool(np.all((r >= 0.8) & (r <= 1.2)))
        print(f"   {W[w]:11} {g:4}: n {len(r):2d}  median {np.median(r):.2f}  range {r.min():.2f}-{r.max():.2f}{'  COLLAPSE' if col else ''}")
print("\n5. age sensitivity to the hump theta0 (0.002-0.004 c), s1, delta_omega:")
for t in (0.002, 0.003, 0.004):
    for p in H: p["age"] = (p["x"] - 0.665) / t
    gs = np.array([p["age"] for p in Sx]); ms = np.array([p["s1"] for p in Sx]); o = np.argsort(gs); gs, ms = gs[o], ms[o]
    r = np.array([p["s1"] / np.interp(p["age"], gs, ms) for p in H if gs[0] <= p["age"] <= gs[-1]])
    print(f"   theta0 {t}: n {len(r)}  median {np.median(r) if len(r) else np.nan:.2f}")
print("\nsummary: readings that count against the class (raw median > 1.44):", [f"{c[0]}{W[c[1]]}/{c[2]}" for c in claim if c[3]])
print("         readings excluded:", [f"{c[0]}{W[c[1]]}/{c[2]}" for c in claim if not c[3]])
