import sys, csv, numpy as np
from pathlib import Path
R = Path(sys.argv[1]); D = R / "data"; Cown = 0.1101; Gt, Gl = 0.00777, 0.01473
def crest(y, s, i0, contrast=0.10):
    n = len(s); best = None
    for j in range(1, n - 1):
        if s[j] >= s[j-1] and s[j] >= s[j+1] and s[j] >= (1 + contrast) * s[:j].min():
            if best is None or abs(j - i0) < abs(best - i0): best = j
    if best is None: return None
    j = best; h = 0.5 * s[j]; k = j
    while k > 0 and s[k] >= h: k -= 1
    lo = np.interp(h, [s[k], s[k+1]], [y[k], y[k+1]]) if s[k] < h else np.nan
    k = j
    while k < n - 1 and s[k] >= h: k += 1
    hi = np.interp(h, [s[k], s[k-1]], [y[k], y[k-1]]) if s[k] < h else np.nan
    return j, hi - lo
def one(tag, x, xi, y, U, uv):
    s = np.abs(np.gradient(U, y)); i = int(np.argmax(-uv)); lpk = np.sqrt(-uv[i]) / s[i]
    cr = crest(y, s, i); dh = cr[1] if cr else np.nan
    Umin = U[:i+1].min(); Umax = U[i:].max(); dU = Umax - Umin; Uc = .5 * (Umax + Umin)
    r5 = Cown * dh / lpk
    print(f"S5 {tag} x {x}: peak y {y[i]:.3f} crest y {y[cr[0]] if cr else np.nan:.3f}; l_pk {lpk:.4f}; delta_h {dh:.4f}; C5 cap/meas {r5:.2f};"
          f" C2 meas/bound today {lpk/(Gt*dU/Uc*xi):.2f} LEA {lpk/(Gl*dU/Uc*xi):.2f}; dU {dU:.3f} Uc {Uc:.3f}")
    return r5
rs = []
rows = [r for r in csv.DictReader(ln for ln in open(D / "backstep_driver1985_profiles" / "profiles_alpha6.csv") if not ln.startswith("#"))]
for xH in (1.0, 1.5, 2.0, 3.0, 4.0, 5.0):
    rr = [r for r in rows if float(r["x_H"]) == xH]
    y = np.array([float(r["y_H"]) for r in rr]); U = np.array([float(r["U"]) for r in rr]); uv = np.array([float(r["uv"]) for r in rr])
    o = np.argsort(y); rs.append(one("D&S a6", xH, xH, y[o], U[o], uv[o]))
for n, xH in ((2, 0.5), (3, 1.0), (4, 2.0), (5, 3.0)):
    a = np.array([[float(v) for v in l.replace(",", " ").split()] for l in open(D / "periodic_hill_krank2018" / f"KKW_DNS_Periodic_Hill_Re10595_Station{n:02d}.dat") if l.strip() and not l.startswith("%")])
    y, U, uv = a[:, 0], a[:, 1], a[:, 7]
    m = y < 2.0   # exclude the top-wall layer
    rs.append(one("Krank", xH, xH - 0.20, y[m], U[m], uv[m]))
rs = np.array(rs); print(f"S5 in [0.7,1.4]: {int(((rs>=0.7)&(rs<=1.4)).sum())}/10; values {np.round(rs,2).tolist()}")
