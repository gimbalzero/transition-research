"""Audition 13 (screen-grade; declared in STATE.md at fe92911 before this script was run): the log-curvature length
L_lc = (-d2 ln|tau|/dy2)^(-1/2) at the stress peak (quadratic fit of ln(-uv) over the core where -uv > peak/2);
is l_m = L_lc F(d_pk/L_lc, lambda) one rule across step, hump (PIV, WRLES) and hill? L_lc/b_uv per flow."""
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
    i = kp
    while i > 0 and a[i - 1] > 0.5 * a[kp]: i -= 1
    j = kp
    while j < len(a) - 1 and a[j + 1] > 0.5 * a[kp]: j += 1
    L = np.nan
    if j - i + 1 >= 4:
        c2 = np.polyfit(y[i:j + 1] - y[kp], np.log(a[i:j + 1]), 2)[0]
        if c2 < 0: L = (-2 * c2) ** -0.5
    return dict(DU=DU, lam=DU / (U[kmax] + U[kmin]), b=b, dw=dw, lm=lm, d=d[kp], L=L, ncore=j - i + 1)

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
print("L_lc / b_uv per flow (and columns skipped: core < 4 points or c2 >= 0):")
for f, P in pts.items():
    r = np.array([p["L"] / p["b"] for p in P if np.isfinite(p["L"]) and np.isfinite(p["b"])])
    sk = [round(p["x"], 3) for p in P if not np.isfinite(p["L"])]
    print(f"  {f:5}: n {len(r)}  median {np.median(r):.3f}  range {r.min():.3f}-{r.max():.3f}   skipped {sk}")
print("columns (flow, x, ncore, L_lc, b_uv, L/b, l_m/L, d_pk/L, lambda):")
for f, P in pts.items():
    for p in P:
        print(f"  {f:5} {p['x']:6.3f} {p['ncore']:3d} {p['L']:.4f} {p['b']:.4f} {p['L'] / p['b']:.3f} {p['lm'] / p['L']:.3f} {p['d'] / p['L']:.2f} {p['lam']:.2f}")

ref = [p for p in pts["step"] + pts["humpA"] if np.isfinite(p["L"])]
G = np.array([[p["d"] / p["L"], p["lam"]] for p in ref]); v = np.array([p["lm"] / p["L"] for p in ref]); sc = G.std(0); e = []
for j in range(len(ref)):
    m = np.arange(len(ref)) != j; q = float(LinearNDInterpolator(G[m] / sc, v[m])(*(G[j] / sc)))
    if np.isfinite(q): e.append(abs(q / v[j] - 1))
print(f"\nleave-one-out error of the step + hump-PIV surface in (d_pk/L_lc, lambda): n {len(e)} median {np.median(e):.2f} max {np.max(e):.2f}")

def pair(ref, oth, width):
    Rf = [p for p in pts[ref] if np.isfinite(p[width])]; Ot = [p for p in pts[oth] if np.isfinite(p[width])]
    G = np.array([[p["d"] / p[width], p["lam"]] for p in Rf]); sc = G.std(0)
    f = LinearNDInterpolator(G / sc, np.array([p["lm"] / p[width] for p in Rf]))
    r = [(p["x"], (p["lm"] / p[width]) / float(f(*(np.array([p["d"] / p[width], p["lam"]]) / sc)))) for p in Ot]
    return [t for t in r if np.isfinite(t[1])]
LO, HI = 1 / 1.66, 1.66
for width, lab in (("L", "L_lc (the rule)"), ("b", "b_uv (a12, for reference)")):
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
    print(f"  -> {'VERDICT (declared rule)' if width == 'L' else 'reference (a12 rule)'}: {v} (screen-grade)")
