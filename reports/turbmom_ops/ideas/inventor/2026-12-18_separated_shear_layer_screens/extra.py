import sys, csv, numpy as np
from pathlib import Path
R = Path(sys.argv[1]); D = R / "data"
def crest_w(y, s, j):
    h = 0.5 * s[j]; k = j
    while k > 0 and s[k] >= h: k -= 1
    lo = np.interp(h, [s[k], s[k+1]], [y[k], y[k+1]]) if s[k] < h else np.nan
    k = j
    while k < len(s) - 1 and s[k] >= h: k += 1
    hi = np.interp(h, [s[k], s[k-1]], [y[k], y[k-1]]) if s[k] < h else np.nan
    return hi - lo
print("E1 APG stations with an outer strain crest (eta<=1.118): measured l at the crest = sqrt(-uv)/|dU/dy| over strain half-width")
for case in ("b2n", "m16n", "m18n"):
    z = np.load(D / "apg_bl_dns" / f"bobke2017_{case}.npz"); xs = z["x"]; v = []
    for k, ii in enumerate(z["idx"]):
        if xs[ii] < 500 or xs[ii] > 2400: continue
        y, U, uv = z["y"][k].astype(float), z["U"][k].astype(float), z["uv"][k].astype(float); d99 = z["delta99"][ii]
        m = (y > 0) & (y <= 1.118 * d99); yy, s, uu = y[m], np.abs(np.gradient(U, y))[m], uv[m]
        js = [j for j in range(1, len(s)-1) if s[j] >= s[j-1] and s[j] >= s[j+1] and s[j] >= 1.1 * s[:j].min()]
        if not js: continue
        j = js[0]; w = crest_w(yy, s, j)
        if np.isfinite(w): v.append(np.sqrt(-uu[j]) / s[j] / w)
    print(f"E1 {case}: crests with a finite two-sided half-width: {len(v)}" + (f"; l/delta_h median {np.median(v):.3f}" if v else ""))
print("E2 C2 clipping of the carried-over upstream-layer turbulence above the new layer (D&S): measured l vs bound G*(dU/Uc)*x")
rows = [r for r in csv.DictReader(ln for ln in open(D / "backstep_driver1985_profiles" / "profiles_alpha0.csv") if not ln.startswith("#"))]
for xH in (1.0, 1.5, 2.0, 3.0):
    rr = [r for r in rows if float(r["x_H"]) == xH]
    y = np.array([float(r["y_H"]) for r in rr]); U = np.array([float(r["U"]) for r in rr]); uv = np.array([float(r["uv"]) for r in rr])
    o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]; s = np.abs(np.gradient(U, y)); i = int(np.argmax(-uv))
    Umin = U[:i+1].min(); Umax = U[i:].max(); dU = Umax - Umin; Uc = .5 * (Umax + Umin); b = 0.00777 * dU / Uc * xH
    pts = [(y[j], -uv[j] / -uv[i], np.sqrt(max(-uv[j], 0)) / s[j]) for j in range(i+1, len(y)) if -uv[j] > 0.1 * -uv[i]]
    print(f"E2 x/H {xH}: bound {b:.3f}; above peak (y, tau/tau_pk, l_meas): " + "; ".join(f"{a:.2f},{t:.2f},{l:.3f}" for a, t, l in pts[:8]))
