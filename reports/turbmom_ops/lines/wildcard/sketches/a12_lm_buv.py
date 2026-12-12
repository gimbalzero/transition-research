"""Audition 12 (screen-grade; declared in STATE.md at 80a2e42 before this script was run): is l_m = b_uv F(d_pk/b_uv, lambda)
one local rule across the step (D&S), the hump (PIV reading A; Uzun & Malik WRLES reading B) and the periodic hill
(Krank et al. DNS, Re_H 10595)? b_uv from interpolated half-level crossings, the same code for every flow."""
import csv, sys
import numpy as np
from scipy.interpolate import LinearNDInterpolator
R = "../../../../../data/"
for sub in ("hump_greenblatt2006_2dpiv", "hump_uzun2017_wrles", "periodic_hill_krank2018"):
    sys.path.insert(0, R + sub)
import read_2dpiv as RP, read_uzun as RU, read_krank as RK

def half_width(y, a, k):
    """distance between the interpolated crossings of a = a[k]/2 on either side of k (a = -uv)."""
    h = 0.5 * a[k]; i = k
    while i > 0 and a[i - 1] > h: i -= 1
    if i == 0: return np.nan
    ylo = y[i - 1] + (h - a[i - 1]) * (y[i] - y[i - 1]) / (a[i] - a[i - 1])
    j = k
    while j < len(a) - 1 and a[j + 1] > h: j += 1
    if j == len(a) - 1: return np.nan
    yhi = y[j] + (h - a[j]) * (y[j + 1] - y[j]) / (a[j + 1] - a[j])
    return yhi - ylo

def column(y, U, uv, d):
    dU = np.convolve(np.gradient(U, y), [.25, .5, .25], "same"); dU[0] = dU[1]; dU[-1] = dU[-2]
    kmin, kmax = int(np.argmin(U)), int(np.argmax(U))
    if kmax <= kmin + 3: return None
    DU = U[kmax] - U[kmin]; ks = kmin + int(np.argmax(dU[kmin:kmax + 1])); dw = DU / dU[ks]
    a = -uv; kp = int(np.argmax(a)); b = half_width(y, a, kp)
    lm = np.sqrt(a[kp]) / dU[kp]
    return dict(DU=DU, lam=DU / (U[kmax] + U[kmin]), b=b, dw=dw, lm=lm, d=d[kp])

pts = {"step": [], "humpA": [], "humpB": [], "hill": []}
for ang in (0, 6):
    rows = [r for r in csv.DictReader(l for l in open(R + f"backstep_driver1985_profiles/profiles_alpha{ang}.csv") if not l.startswith("#"))]
    for s in sorted(set(float(r["x_H"]) for r in rows)):
        if not (1.0 <= s <= 6.0): continue
        a = np.array([[float(r[q]) for q in ("y_H", "U", "uv")] for r in rows if float(r["x_H"]) == s]); a = a[np.argsort(a[:, 0])]; a = a[a[:, 0] < 3.0]
        c = column(a[:, 0], a[:, 1], a[:, 2], a[:, 0])
        if c: c.update(x=s, lab=f"a{ang}"); pts["step"].append(c)
for st in np.arange(0.70, 1.101, 0.025):
    n = 1 if st < 0.73 else (2 if st < 0.95 else 3)
    D = RP.load_region(n); I = np.argmin(abs(np.nanmean(np.where(D["mask"], D["x"], np.nan), 0) - st)); m = D["mask"][:, I]
    x, y, U, uv = (D[q][:, I][m] for q in ("x", "y", "U", "uv")); o = np.argsort(y); x, y, U, uv = x[o], y[o], U[o], uv[o]
    c = column(y, U, uv, y - np.nan_to_num(RP.wall_y(x)))
    if c: c.update(x=float(x.mean())); pts["humpA"].append(c)
C = RU.columns()
for xt in np.round(np.arange(0.70, 1.101, 0.02), 2):
    cc = C[xt]; c = column(cc["y_c"], cc["U"], cc["uv"], cc["d_c"])
    if c: c.update(x=float(xt)); pts["humpB"].append(c)
for n in (2, 3, 4, 5, 6):          # x/H 0.5, 1, 2, 3, 4 (inside the bubble 0.20-4.51)
    d = RK.station(10595, n); km = int(np.argmax(d["U"])); y = d["y_H"][: km + 1]
    c = column(y, d["U"][: km + 1], d["uv"][: km + 1], y - y[0])
    if c: c.update(x=d["x_H"]); pts["hill"].append(c)
print("columns (flow, x, DU, lambda, b_uv, delta_w, b_uv/delta_w, l_m/b_uv, d_pk/b_uv):")
for f, P in pts.items():
    for p in P:
        print(f"  {f:5} {p['x']:6.3f} {p['DU']:.3f} {p['lam']:.2f} {p['b']:.4f} {p['dw']:.4f} {p['b'] / p['dw']:.2f} {p['lm'] / p['b']:.3f} {p['d'] / p['b']:.2f}")

def pair(ref, oth, width):
    Rf = [p for p in pts[ref] if np.isfinite(p[width])]; Ot = [p for p in pts[oth] if np.isfinite(p[width])]
    G = np.array([[p["d"] / p[width], p["lam"]] for p in Rf]); sc = G.std(0)
    f = LinearNDInterpolator(G / sc, np.array([p["lm"] / p[width] for p in Rf]))
    r = [(p["x"], (p["lm"] / p[width]) / float(f(*(np.array([p["d"] / p[width], p["lam"]]) / sc)))) for p in Ot]
    return [t for t in r if np.isfinite(t[1])]
LO, HI = 1 / 1.66, 1.66
for width, lab in (("b", "b_uv (the rule)"), ("dw", "delta_omega (control)")):
    print(f"\nwidth {lab}: matched ratio m(other)/m(reference) in (d_pk/delta, lambda)")
    dies = False; hill_scored = False
    for oth, ref in (("hill", "step"), ("hill", "humpA"), ("hill", "humpB"), ("humpA", "step"), ("humpB", "step")):
        if len(pts[oth]) > len(pts[ref]): ref, oth = oth, ref
        r = pair(ref, oth, width)
        if len(r) < 3:
            print(f"  {oth:5} vs {ref:5}: {len(r)} matched (< 3): not scored  " + " ".join(f"{x:.2f}:{q:.2f}" for x, q in r)); continue
        med = float(np.median([q for _, q in r])); out = not (LO <= med <= HI)
        dies |= out; hill_scored |= "hill" in (oth, ref)
        print(f"  {oth:5} vs {ref:5}: n {len(r)}  median {med:.2f}  {'OUTSIDE' if out else 'inside'} [{LO:.2f}, {HI:.2f}]   points " + " ".join(f"{x:.2f}:{q:.2f}" for x, q in r))
    v = "DIES" if dies else ("SURVIVES" if hill_scored else "INCONCLUSIVE")
    print(f"  -> {'VERDICT (declared rule)' if width == 'b' else 'control'}: {v} (screen-grade)")
