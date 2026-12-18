"""Inventor screens, separated shear layer (screen-grade). Committed non-held-out data only. Run with python -I <repo> <log>."""
import sys, csv, re
import numpy as np
from pathlib import Path
R = Path(sys.argv[1]); D = R / "data"
c = 1.118; kap = 0.401
G_today, G_lea = 0.00777, 0.01473        # closure's own temporal-ML centre-length growth per dU (tmlown.py)
C1_own = 0.1101                          # closure's own l_c/delta_h on its temporal ML (tmlown.py)
out = []
def emit(s=""):
    print(s); out.append(s)
Hh = lambda a, b: a * b / (a + b) if (a > 0 and b > 0) else 0.0

def crest(y, s, i0, contrast=0.10):
    """interior local max of s=|dU/dy| nearest index i0; returns (ic, y_lo_half, y_hi_half) or None"""
    n = len(s); best = None
    for j in range(1, n - 1):
        if s[j] >= s[j-1] and s[j] >= s[j+1]:
            lo = s[:j].min() if j > 0 else s[j]
            if s[j] >= (1 + contrast) * lo:
                if best is None or abs(j - i0) < abs(best - i0): best = j
    if best is None: return None
    j = best; h = 0.5 * s[j]
    k = j
    while k > 0 and s[k] >= h: k -= 1
    ylo = np.interp(h, [s[k], s[k+1]], [y[k], y[k+1]]) if s[k] < h else y[0]
    k = j
    while k < n - 1 and s[k] >= h: k += 1
    yhi = np.interp(h, [s[k], s[k-1]], [y[k], y[k-1]]) if s[k] < h else y[-1]
    return j, ylo, yhi

ref = {}
emit("=== K1a identity: interior crests of |dU/dy| below y_1% in attached boundary layers (contrast >= 10%)")
for pth in sorted((D / "bl_dns").glob("vel_*_dns.prof")):
    A = np.array([[float(v) for v in ln.split()] for ln in open(pth) if ln.strip() and not ln.startswith("%")])
    et, Up, dU = A[:, 0], A[:, 2], A[:, 12]
    m = (Up <= 0.99 * Up[-1]) & (et > 0)
    cr = crest(et[m], np.abs(dU[m]), 0)
    emit(f"K1a ZPG {pth.stem.split('_')[1]}: crest {'none' if cr is None else f'at eta {et[m][cr[0]]:.3f}'}")
ncr = 0; nst = 0
for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    z = np.load(D / "apg_bl_dns" / f"bobke2017_{case}.npz"); xs = z["x"]
    k1 = 0; k2 = 0
    for k, ii in enumerate(z["idx"]):
        if xs[ii] < 500 or xs[ii] > 2400: continue
        y, U = z["y"][k].astype(float), z["U"][k].astype(float)
        m = (U <= 0.99 * z["Ue"][ii]) & (y > 0)
        s = np.abs(np.gradient(U, y))[m]
        cr = crest(y[m], s, 0); k1 += 1; k2 += cr is not None
    emit(f"K1a APG {case}: stations {k1}, with a crest {k2}"); ncr += k2; nst += k1
emit(f"K1a APG total {ncr}/{nst}")

emit("\n=== Free-shear references (measured l_pk, delta_h, Principle-on-measured max l_P over lobe, sqrt(tau_max)/dU)")
# Mehta r 0.5, 0.6, stations x >= 73 cm, pooled
for kf, r in ((1, 0.5), (2, 0.6)):
    rows = []; xcm = None
    for ln in open(D / "mixing_layer_mehta1991" / f"SHL02_C0{kf}.dat"):
        mm = re.search(r"X = (\d+) cm", ln)
        if mm: xcm = int(mm.group(1)); continue
        t = ln.split()
        if len(t) == 9 and xcm and xcm >= 73:
            try: rows.append([float(v) for v in t])
            except ValueError: pass
    a = np.array(rows); a = a[np.argsort(a[:, 0])]
    zb = np.linspace(a[:, 0].min(), a[:, 0].max(), 45); idx = np.digitize(a[:, 0], zb)
    zz = np.array([a[idx == i, 0].mean() for i in range(1, len(zb)) if (idx == i).any()])
    uu = np.array([a[idx == i, 1].mean() for i in range(1, len(zb)) if (idx == i).any()])
    uv = -np.abs(np.array([a[idx == i, 5].mean() for i in range(1, len(zb)) if (idx == i).any()]))
    s = np.abs(np.gradient(uu, zz)); i = int(np.argmax(-uv)); lpk = np.sqrt(-uv[i]) / s[i]
    cr = crest(zz, s, i); dh = cr[2] - cr[1]
    y50 = float(np.interp(0.5, uu, zz)); y1hi = float(np.interp(0.99, uu, zz)); y1lo = float(np.interp(0.01, uu, zz))
    Yhi = y50 + c * (y1hi - y50); Ylo = y50 - c * (y50 - y1lo)
    lP = max(kap * Hh(q - Ylo, Yhi - q) for q in np.linspace(Ylo, Yhi, 2001))
    rt = np.sqrt(-uv.min()) / 1.0
    ref[f"ML{r}"] = (lpk / dh, lP / dh, rt)
    emit(f"ML r {r}: l_pk/delta_h {lpk/dh:.3f}; maxl_P/delta_h {lP/dh:.3f}; sqrt(tau)/dU {rt:.3f}")
# plane jet SHL31 (y in y_half, U/U_c, u'v'/U_c^2)
blk, cur = {}, None
for line in open(D / "free_shear_agard" / "SHL31_planejet.dat"):
    if line.startswith("# eta"): cur = line.split()[-1]; blk[cur] = []
    elif not line.startswith("#") and line.strip() and cur: blk[cur].append([float(v) for v in line.split()])
Uj = np.array(blk["U"]); UV = np.array(blk["u'v'"])
yj = Uj[:, 1]; fj = Uj[:, 2]; s = np.abs(np.gradient(fj, yj)); uvj = np.interp(yj, UV[:, 1], UV[:, 2])
i = int(np.argmax(uvj)); lpk = np.sqrt(uvj[i]) / s[i]; cr = crest(yj, s, i); dh = cr[2] - cr[1]
y1 = float(np.interp(0.01, fj[::-1], yj[::-1])) if fj.min() < 0.01 else float("nan")
emit(f"plane jet: table ends at y/y_half {yj.max():.2f}, U/U_c there {fj[-1]:.3f}; 1% point {'not reached' if np.isnan(y1) else y1}")
# extrapolate 1% point with a Gaussian tail fit on y>1.5
mt = yj > 1.5; p = np.polyfit(yj[mt]**2, np.log(fj[mt]), 1); y1 = np.sqrt((np.log(0.01) - p[1]) / p[0])
Y = c * y1; lP = max(kap * Hh(Y + q, Y - q) for q in np.linspace(0, Y, 2001)); rt = np.sqrt(uvj.max())
ref["jet"] = (lpk / dh, lP / dh, rt)
emit(f"plane jet: l_pk/delta_h {lpk/dh:.3f} (peak y {yj[i]:.2f}, crest y {yj[cr[0]]:.2f}, delta_h {dh:.3f}); 1% pt (Gauss tail) {y1:.2f};"
     f" maxl_P/delta_h {lP/dh:.3f}; sqrt(tau)/U_c {rt:.3f}")
# plane wake WCM86 eq. 4.1, S = 0.082 (cylinders)
S = 0.082; eta = np.linspace(0, 4, 40001); f = np.exp(-0.637 * eta**2 - 0.056 * eta**4); fp = np.gradient(f, eta)
tau = S * eta * f; s = np.abs(fp); i = int(np.argmax(tau)); lpk = np.sqrt(tau[i]) / s[i]; cr = crest(eta, s, i); dh = cr[2] - cr[1]
y1 = float(np.interp(0.01, f[::-1], eta[::-1])); Y = c * y1
lP = max(kap * Hh(Y + q, Y - q) for q in np.linspace(0, Y, 2001)); rt = np.sqrt(tau.max())
ref["wake"] = (lpk / dh, lP / dh, rt)
emit(f"plane wake (WCM86, S 0.082): l_pk/delta_h {lpk/dh:.3f}; maxl_P/delta_h {lP/dh:.3f}; sqrt(tau)/u0 {rt:.3f}")
# wall jet ERCOFTAC outer lobe
for k in (6, 7, 8, 9):
    a = np.array([[float(v) for v in ln.split()[:6]] for ln in open(D / "wall_jet_ercoftac" / f"table{k}.dat")
                  if ln.strip() and not ln.startswith("#") and len(ln.split()) == 6])
    y = a[:, 0]; U = a[:, 1]; uv = a[:, 5]; im = int(np.argmax(U)); Um = U[im]
    yo, Uo, uvo = y[im:], U[im:], -np.abs(uv[im:])
    s = np.abs(np.gradient(Uo, yo)); i = int(np.argmax(-uvo)); lpk = np.sqrt(-uvo[i]) / s[i]
    cr = crest(yo, s, i); dh = cr[2] - cr[1] if cr else float("nan")
    j = np.where(Uo < 0.01 * Um)[0]; y1 = yo[j[0]] if len(j) else float("nan"); Y = c * y1
    lP = max(kap * Hh(q, Y - q) for q in np.linspace(yo[0], Y, 2001)); rt = np.sqrt(-uvo.min()) / Um
    ref[f"wj{k}"] = (lpk / dh, lP / dh, rt)
    emit(f"wall jet table{k}: l_pk/delta_h {lpk/dh:.3f}; maxl_P/delta_h {lP/dh:.3f}; sqrt(tau)/U_m {rt:.3f}; y1% {'%.1f' % y1}")
# ZPG BL: sqrt(tau)/U_e = 1/U_e+ (outer)
ue = [np.array([[float(v) for v in ln.split()] for ln in open(p) if ln.strip() and not ln.startswith("%")])[-1, 2]
      for p in sorted((D / "bl_dns").glob("vel_*_dns.prof"))]
emit(f"ZPG BL: u_tau/U_e {1/max(ue):.4f}-{1/min(ue):.4f}")
emit(f"closure's own temporal ML: l_c/delta_h {C1_own:.4f}, sqrt(tau_max)/dU 0.1310")

keep = ["ML0.5", "ML0.6", "wake", "wj6", "wj7", "wj8", "wj9"]
C1 = max(ref[k][1] for k in keep)
C4 = max([ref[k][2] for k in keep] + [1 / min(ue)])
emit(f"\nC1 (max Principle-on-measured maxl_P/delta_h over ML, wake, wall jet) = {C1:.3f}; measured l_pk/delta_h on those: "
     f"{min(ref[k][0] for k in keep):.3f}-{max(ref[k][0] for k in keep):.3f}; plane jet measured {ref['jet'][0]:.3f}, Principle {ref['jet'][1]:.3f}")
emit(f"C4 (max sqrt(tau)/dU over ML, wake, wall jet, ZPG) = {C4:.3f}")

# T85.2 Principle readings from the committed log
TA, TB = {}, {}
for ln in open(R / "validation" / "turbmom_d85_tensor_form.log"):
    m = re.match(r"T85.2 x/H\s+([\d.]+): peak y/H ([\d.]+); l/H measured ([\d.]+); reading B kappa d ([\d.]+).*reading A kappa H ([\d.]+)", ln)
    if m: TB[float(m.group(1))] = float(m.group(4)); TA[float(m.group(1))] = float(m.group(5))

emit("\n=== Step (Driver & Seegmiller alpha 0): per station")
rowsb = [r for r in csv.DictReader(ln for ln in open(D / "backstep_driver1985_profiles" / "profiles_alpha0.csv") if not ln.startswith("#"))]
res = []
for stn in sorted(set(int(r["station"]) for r in rowsb)):
    rr = [r for r in rowsb if int(r["station"]) == stn]; xH = float(rr[0]["x_H"])
    if xH < 0.5 or xH > 8: continue
    y = np.array([float(r["y_H"]) for r in rr]); U = np.array([float(r["U"]) for r in rr]); uv = np.array([float(r["uv"]) for r in rr])
    o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]
    s = np.abs(np.gradient(U, y)); i = int(np.argmax(-uv)); lpk = np.sqrt(-uv[i]) / s[i]
    cr = crest(y, s, i); dh = cr[2] - cr[1]
    Umin = U[:i+1].min(); Umax = U[i:].max(); dU = Umax - Umin; Uc = 0.5 * (Umax + Umin)
    # C1
    capC1 = C1 * dh; capown = C1_own * dh
    # C2
    b2 = G_today * dU / Uc * xH; b2l = G_lea * dU / Uc * xH
    # C3 valley above crest up to the 1% point
    j1 = i + int(np.argmax(U[i:] >= Umax - 0.01 * dU)); seg = s[cr[0]:j1+1]
    val = None
    for q in range(1, len(seg) - 1):
        if seg[q] <= seg[q-1] and seg[q] <= seg[q+1] and seg[q] < 0.7 * s[cr[0]] and seg[q+1:].max() > 1.1 * seg[q]: val = y[cr[0] + q]; break
    # C4
    lA = TA.get(xH, float("nan")); tA = lA * s[i]
    capC4 = C4 * dU / s[i]
    lB = TB.get(xH, float("nan"))
    res.append((xH, lpk, capC1, b2, capC4, lA))
    emit(f"x/H {xH:4.1f}: peak y {y[i]:.2f}, crest y {y[cr[0]]:.2f}, delta_h {dh:.3f} (pts in half-width {int(((y>cr[1])&(y<cr[2])).sum())});"
         f" l_pk {lpk:.3f}; l_pk/delta_h {lpk/dh:.3f}; dU {dU:.3f} Uc {Uc:.3f} sqrt(tau)/dU {np.sqrt(-uv[i])/dU:.3f}")
    emit(f"      C1: cap {capC1:.3f} -> cap/meas {capC1/lpk:.2f}, active vs reading A {lA:.3f}: {capC1 < lA}; own-ML C1 cap/meas {capown/lpk:.2f}")
    emit(f"      C2: bound today {b2:.3f} meas/bound {lpk/b2:.2f}; LEA bound {b2l:.3f} meas/bound {lpk/b2l:.2f}; xi/H {xH}")
    emit(f"      C3: valley above crest below y1%: {val}")
    emit(f"      C4: reading-A sqrt(tau)/dU {tA/dU:.3f}; capped l {min(capC4, lA):.3f} -> /meas {min(capC4, lA)/lpk:.2f}")

def score(lst, lo=0.6, hi=1.6):
    return sum(lo <= v <= hi for v in lst)
early = [r for r in res if r[0] <= 4.0]
emit("\nVERDICTS on x/H 1-4 (6 stations), window [0.6, 1.6]:")
emit(f"K1b C1 cap/meas (cap active only if below reading A): {[round(min(r[2], r[5])/r[1], 2) for r in early]} -> {score([min(r[2], r[5])/r[1] for r in early])}/6")
emit(f"K2 C2 meas/bound: {[round(r[1]/r[3], 2) for r in early]} -> {score([r[1]/r[3] for r in early])}/6")
emit(f"K4 C4 capped/meas: {[round(min(r[4], r[5])/r[1], 2) for r in early]} -> {score([min(r[4], r[5])/r[1] for r in early])}/6")
emit(f"reading A /meas (reference): {[round(r[5]/r[1], 2) for r in early]}")

emit("\n=== C2 on other separated flows (xi from the separation point along x)")
# hump: x_sep/c 0.665
rows = [r for r in csv.DictReader(ln for ln in open(D / "hump_greenblatt2006" / "profiles_piv.csv") if not ln.startswith("#"))]
med = []
for st in sorted(set(r["station"] for r in rows), key=float):
    x = float(st)
    if x < 0.75 or x > 1.05: continue
    rr = [r for r in rows if r["station"] == st]
    y = np.array([float(r["y_c"]) for r in rr]); U = np.array([float(r["U"]) for r in rr]); uv = np.array([float(r["uv"]) for r in rr])
    o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]
    s = np.abs(np.gradient(U, y)); i = int(np.argmax(-uv)); lpk = np.sqrt(-uv[i]) / s[i]
    Umin = U[:i+1].min(); Umax = U[i:].max(); dU = Umax - Umin; Uc = 0.5 * (Umax + Umin)
    xi = x - 0.665; b2 = G_today * dU / Uc * xi
    cr = crest(y, s, i); dh = (cr[2] - cr[1]) if cr else float("nan")
    med.append(lpk / b2)
    emit(f"hump x/c {x:.2f}: l_pk/c {lpk:.4f}; dU {dU:.3f} Uc {Uc:.3f}; xi {xi:.3f}; meas/bound {lpk/b2:.2f}; l_pk/delta_h {lpk/dh:.3f}; C1 cap/meas {C1*dh/lpk:.2f}")
emit(f"hump median meas/bound {np.median(med):.2f}")
# curved step: x_sep/H 0.812
rows = [r for r in csv.DictReader(open(D / "curvedstep_bentaleb2012_les" / "columns.csv"))]
xt = sorted(set(float(r["x_target"]) for r in rows)); med2 = []
for x in xt:
    if x < 1.0 or x > 4.0: continue
    rr = [r for r in rows if float(r["x_target"]) == x]
    y = np.array([float(r["y"]) for r in rr]); U = np.array([float(r["U"]) for r in rr]); uv = np.array([float(r["uv"]) for r in rr])
    o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]
    s = np.abs(np.gradient(U, y)); i = int(np.argmax(-uv)); lpk = np.sqrt(-uv[i]) / s[i]
    Umin = U[:i+1].min(); Umax = U[i:].max(); dU = Umax - Umin; Uc = 0.5 * (Umax + Umin)
    xi = float(rr[0]["x"]) - 0.812; b2 = G_today * dU / Uc * xi
    cr = crest(y, s, i); dh = (cr[2] - cr[1]) if cr else float("nan")
    med2.append(lpk / b2)
    emit(f"curved step x/H {x:.1f}: l_pk/H {lpk:.4f}; dU {dU:.3f} Uc {Uc:.3f}; xi {xi:.2f}; meas/bound {lpk/b2:.2f}; l_pk/delta_h {lpk/dh:.3f}; C1 cap/meas {C1*dh/lpk:.2f}")
emit(f"curved step median meas/bound {np.median(med2):.2f}")
# LMK DNS x/h 4 (declared: one station inside the separated layer used as a resolution check)
sys.path.insert(0, str(D / "backstep_le_moin_kim1997"))
from read_lmk import profile
d = profile(360); y, U, uv = d["y_h"], d["U"], d["uv"]
s = np.abs(np.gradient(U, y)); i = int(np.argmax(-uv)); lpk = np.sqrt(-uv[i]) / s[i]
Umin = U[:i+1].min(); Umax = U[i:].max(); dU = Umax - Umin; Uc = 0.5 * (Umax + Umin); b2 = G_today * dU / Uc * 4.0
cr = crest(y, s, i); dh = cr[2] - cr[1]
emit(f"LMK DNS x/h 4: l_pk {lpk:.4f}; meas/bound(C2) {lpk/b2:.2f}; l_pk/delta_h {lpk/dh:.3f}; C1 cap/meas {C1*dh/lpk:.2f}")
emit(f"D&S median meas/bound(C2) x/H 1-4: {np.median([r[1]/r[3] for r in early]):.2f}")
Path(sys.argv[2]).write_text("\n".join(out) + "\n")
emit("\n=== K1a detail: where are the APG crests (y+ of the crest, eta = y/delta99)")
for case in ("b2n", "m16n", "m18n"):
    z = np.load(D / "apg_bl_dns" / f"bobke2017_{case}.npz"); xs = z["x"]; yp = []; et = []
    for k, ii in enumerate(z["idx"]):
        if xs[ii] < 500 or xs[ii] > 2400: continue
        y, U = z["y"][k].astype(float), z["U"][k].astype(float)
        m = (U <= 0.99 * z["Ue"][ii]) & (y > 0)
        s = np.abs(np.gradient(U, y))[m]; cr = crest(y[m], s, 0)
        if cr: yp.append(y[m][cr[0]] * z["ut"][ii] / z["nu"][ii]); et.append(y[m][cr[0]] / z["delta99"][ii])
    emit(f"K1a {case}: crest y+ {min(yp):.1f}-{max(yp):.1f}; eta {min(et):.4f}-{max(et):.4f}")
