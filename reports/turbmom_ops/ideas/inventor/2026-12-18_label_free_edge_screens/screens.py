"""Inventor screens (screen-grade). Data only, committed non-held-out data. Run with python -I."""
import sys, csv
import numpy as np
from pathlib import Path
from scipy.special import erf
R = Path(sys.argv[1]); D = R / "data"
c = 1.118; kap = 0.401
out = []
def emit(s=""):
    print(s); out.append(s)

# ---------------- S1a  LEA on mixing layers (Mehta r 0.5-0.9 measured U*, and erf) ----------------
emit("S1a  mixing layer edge from the centre, units delta_omega: today (anchor 50% point) vs LEA (anchor = far lobe end"
     " = other side's 1% point). Needed (D64, A80, r 0.6): 1.06-1.43")
def y1(y, g, side):
    # g normalised 0 (low) .. 1 (high), y ascending; 1% point going outward from the far end
    if side == "hi":
        d = 1.0 - g          # |U - U_hi| / dU
    else:
        d = g
    dmax = d.max(); im = int(np.argmax(d))
    if side == "hi":
        idx = np.where((np.arange(len(y)) > im) & (d < 0.01 * dmax))[0]
        j = idx[0]; return float(np.interp(0.01 * dmax, [d[j], d[j-1]], [y[j], y[j-1]]))
    idx = np.where((np.arange(len(y)) < im) & (d < 0.01 * dmax))[0]
    j = idx[-1]; return float(np.interp(0.01 * dmax, [d[j], d[j+1]], [y[j], y[j+1]]))
# erf
s = np.linspace(-4, 4, 80001); g = 0.5 * (1 + erf(np.sqrt(np.pi) * s))   # delta_omega = 1
yh, yl = y1(s, g, "hi"), y1(s, g, "lo"); yr = 0.0
emit(f"S1a  erf: y1hi {yh:.3f} y1lo {yl:.3f}; today Y_hi-yr {c*(yh-yr):.3f}; LEA Y_hi-yr {yl + c*(yh-yl) - yr:.3f}")
for k, r in zip(range(1, 6), (0.5, 0.6, 0.7, 0.8, 0.9)):
    rows = []
    for ln in open(D / "mixing_layer_mehta1991" / f"SHL02_C0{k}.dat"):
        t = ln.split()
        if len(t) == 9:
            try: rows.append([float(v) for v in t[:2]])
            except ValueError: pass
    a = np.array(rows); a = a[np.argsort(a[:, 0])]
    # pool stations: bin-average on zeta
    zb = np.linspace(a[:, 0].min(), a[:, 0].max(), 60)
    idx = np.digitize(a[:, 0], zb)
    zz = np.array([a[idx == i, 0].mean() for i in range(1, len(zb)) if (idx == i).any()])
    uu = np.array([a[idx == i, 1].mean() for i in range(1, len(zb)) if (idx == i).any()])
    # U* in Mehta: (U - U2)/(U1 - U2)? normalise by plateaus
    lo, hi = np.median(uu[zz < zz.min() + 0.8]), np.median(uu[zz > zz.max() - 0.8])
    gg = (uu - lo) / (hi - lo)
    # smooth monotone fit by erf: least squares on centre and width, used only for d_omega
    from scipy.optimize import curve_fit
    p, _ = curve_fit(lambda z, z0, w: 0.5 * (1 + erf((z - z0) / w)), zz, gg, p0=[0, 1])
    dom = p[1] * np.sqrt(np.pi)
    try:
        yh, yl = y1(zz, gg, "hi"), y1(zz, gg, "lo")
    except IndexError:
        emit(f"S1a  r {r}: 1% point not resolved"); continue
    yr = float(np.interp(0.5, gg, zz)) if np.all(np.diff(gg) > -0.05) else p[0]
    emit(f"S1a  r {r}: Mehta measured (pooled), d_omega {dom:.3f} zeta; today (Y_hi-yr, yr-Y_lo)/d_om "
         f"{c*(yh-yr)/dom:.3f}, {c*(yr-yl)/dom:.3f}; LEA {(yl + c*(yh-yl) - yr)/dom:.3f}, {(yr - (yh - c*(yh-yl)))/dom:.3f}")

# ---------------- S1b  sign of the total stress from the wall to 1.118 delta99 (ZPG DNS, APG LES) ----------------
emit()
emit("S1b  BL: is the total stress one sign from the wall to 1.118 delta_99 where |tau| > 1% of its max? (LEA anchor = wall)")
for pth in sorted((D / "bl_dns").glob("vel_*_dns.prof")):
    A = np.array([[float(v) for v in ln.split()] for ln in open(pth) if ln.strip() and not ln.startswith("%")])
    et, uv, dU = A[:, 0], A[:, 6], A[:, 12]; tau = dU - uv
    m = et <= c; big = np.abs(tau[m]) > 0.01 * np.abs(tau[m]).max()
    neg = (tau[m][big] < 0).any()
    emit(f"S1b  ZPG {pth.stem.split('_')[1]}: min tau/tau_w on [0, 1.118 d99] {tau[m].min():+.4f}; sign change in lobe: {neg}")
for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    z = np.load(D / "apg_bl_dns" / f"bobke2017_{case}.npz")
    nsc, nst, worst = 0, 0, 9.0
    xs = z["x"]; idx = z["idx"]
    for k, ii in enumerate(idx):
        x = xs[ii]
        if x < 500 or x > 2400: continue
        y, U, uv = z["y"][k].astype(float), z["U"][k].astype(float), z["uv"][k].astype(float)
        nu = z["nu"][ii]; d99 = z["delta99"][ii]
        tau = nu * np.gradient(U, y) - uv; tw = tau[0]
        m = y <= c * d99; tt = tau[m] / tw
        big = np.abs(tt) > 0.01 * np.abs(tt).max()
        nst += 1; nsc += int((tt[big] < 0).any()); worst = min(worst, tt.min())
    emit(f"S1b  APG {case}: stations x 500-2400: {nst}; with a sign change inside the lobe: {nsc}; min tau/tau_w {worst:+.4f}")

# ---------------- S1c  wall jet: stress zero y0 against y_m and the edge ----------------
emit()
emit("S1c  wall jet (Eriksson et al. ERCOFTAC 055): LEA anchor = zero of the total stress (lobe end) instead of the wall;"
     " edge shift -(c-1) y0 relative to today's edge c*y1%")
nu = 1.128e-6
for k in (6, 7, 8, 9):
    rows = [ln.split() for ln in open(D / "wall_jet_ercoftac" / f"table{k}.dat") if ln.strip() and not ln.startswith("#") and len(ln.split()) == 6]
    a = np.array([[float(v) for v in r[:6]] for r in rows]); y = a[:, 0] * 1e-3; U = a[:, 1]; uv = a[:, 5]
    hdr = [ln for ln in open(D / "wall_jet_ercoftac" / f"table{k}.dat") if ln.startswith("#")]
    tau = nu * np.gradient(U, y) - uv
    im = int(np.argmax(U)); ym = y[im]; Um = U[im]
    j = np.where((np.arange(len(y)) > im) & (U < 0.01 * Um))[0]
    y1p = float(y[j[0]]) if len(j) else float("nan")
    sc = np.where(np.sign(tau[:-1]) != np.sign(tau[1:]))[0]
    y0 = float(np.interp(0.0, [tau[sc[0]+1], tau[sc[0]]], [y[sc[0]+1], y[sc[0]]])) if len(sc) else float("nan")
    yh = float(y[im + int(np.argmax(U[im:] < 0.5 * Um))])
    emit(f"S1c  {hdr[2].strip()[2:]}: y_m/y_half {ym/yh:.3f}; y0/y_m {y0/ym:.3f}; y1%/y_half {y1p/yh:.2f}; "
         f"edge shift {-(c-1)*y0/(c*y1p)*100:+.2f}% of Y; bound with y0 <= y_m: {-(c-1)*ym/(c*y1p)*100:+.2f}%")

# ---------------- S2  stress-curvature length: inflection points inside the core ----------------
emit()
emit("S2  curvature length L_c = sqrt(|tau|/|tau''|): where is tau'' = 0 relative to the core (|tau| > 0.5 max)?")
ss = np.linspace(-3, 3, 60001); t = np.exp(-np.pi * ss**2); t2 = np.gradient(np.gradient(t, ss), ss)
i0 = np.where((ss[:-1] > 0) & (np.sign(t2[:-1]) != np.sign(t2[1:])))[0][0]
emit(f"S2  erf mixing layer: tau'' = 0 at xi {ss[i0]:.3f} delta_omega, tau/tau_max there {t[i0]:.3f} (core edge 0.5)")
for pth in sorted((D / "bl_dns").glob("vel_*_dns.prof"))[::3]:
    A = np.array([[float(v) for v in ln.split()] for ln in open(pth) if ln.strip() and not ln.startswith("%")])
    et, uv, dU = A[:, 0], A[:, 6], A[:, 12]; tau = dU - uv
    e = np.linspace(0.05, 1.1, 400); ti = np.interp(e, et, tau)
    cc = np.polyfit(e, ti, 9); t2 = np.polyval(np.polyder(cc, 2), e)
    zs = e[np.where(np.sign(t2[:-1]) != np.sign(t2[1:]))[0]]
    emit(f"S2  ZPG {pth.stem.split('_')[1]}: tau'' zeros at eta {np.round(zs, 2).tolist()}; tau/tau_w there "
         f"{np.round(np.interp(zs, et, tau), 2).tolist()}")
# plane jet, similarity stress from SHL31 mean U
blk, cur = {}, None
for line in open(D / "free_shear_agard" / "SHL31_planejet.dat"):
    if line.startswith("# eta"):
        cur = line.split()[-1]; blk[cur] = []
    elif not line.startswith("#") and line.strip() and cur:
        blk[cur].append([float(v) for v in line.split()])
Upj = np.array(blk["U"]); xg = np.linspace(0, 3, 3001)
f = np.clip(np.interp(xg, Upj[:, 1], Upj[:, 2], right=0.0), 0, None)
cc = np.polyfit(np.concatenate([-xg[::-1], xg]), np.concatenate([f[::-1], f]), 16); f = np.clip(np.polyval(cc, xg), 0, None)
cum = np.concatenate([[0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(xg))]); tj = 0.5 * f * cum
t2 = np.gradient(np.gradient(tj, xg), xg); m = (xg > 0.2) & (xg < 2.5)
zs = xg[m][np.where(np.sign(t2[m][:-1]) != np.sign(t2[m][1:]))[0]]
emit(f"S2  plane jet (SHL31 U, similarity stress): tau'' zeros at xi {np.round(zs, 2).tolist()} y_half; tau/tau_max "
     f"{np.round(np.interp(zs, xg, tj) / tj.max(), 2).tolist()}")

# ---------------- S3/S4  backward-facing step ----------------
emit()
emit("S3  step (D&S alpha 0): core plateau (|U - U_core| < 1% of dU on the chord) above the shear layer; jet-axis"
     " plateau for comparison (Gaussian: 0.12 y_half against y1% 2.58 y_half, ratio 0.05)")
emit("S4  step: lobe-stretched free-layer edges: a = lobe end below the -uv peak (zero of dU/dy, i.e. sign change of"
     " the eddy-viscosity stress); e = 1% point to the core plateau velocity; Y_hi = a + c(e-a), Y_lo = e - c(e-a);"
     " l = kappa H(y-Y_lo, Y_hi-y) at the -uv peak; and the measured-uv lobe variant (a' = where -uv falls to 1% below)")
rowsb = [r for r in csv.DictReader(ln for ln in open(D / "backstep_driver1985_profiles" / "profiles_alpha0.csv")
                                   if not ln.startswith("#"))]
Hh = lambda a, b: a * b / (a + b) if a > 0 and b > 0 else 0.0
for stn in sorted(set(int(r["station"]) for r in rowsb)):
    rr = [r for r in rowsb if int(r["station"]) == stn]
    xH = float(rr[0]["x_H"])
    if xH < 0.5 or xH > 12: continue
    y = np.array([float(r["y_H"]) for r in rr]); U = np.array([float(r["U"]) for r in rr]); uv = np.array([float(r["uv"]) for r in rr])
    o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]
    dU = np.gradient(U, y); i = int(np.argmax(-uv)); lm = float(np.sqrt(-uv[i]) / abs(dU[i]))
    # core: maximum of U above the peak, below the top-wall layer (data stop near y 8.2)
    up = np.arange(len(y)) > i
    ic = int(np.argmax(np.where(up, U, -9))); Uc = U[ic]; dUc = Uc - U.min()
    pl = up & (np.abs(U - Uc) < 0.01 * dUc)
    ys = y[pl]; wpl = ys.max() - ys.min() if len(ys) > 1 else 0.0
    # 1% point to Uc going up from the peak
    j = i + int(np.argmax((U[i:] >= Uc - 0.01 * dUc)))
    e = float(np.interp(Uc - 0.01 * dUc, [U[j-1], U[j]], [y[j-1], y[j]])) if j > i else y[i]
    # a: zero of dU/dy below the peak (U minimum)
    below = np.arange(len(y)) < i
    ia = int(np.argmin(np.where(below, U, 9))); a = y[ia]
    # a': -uv falls to 1% of peak below the peak
    k2 = np.where(below & (-uv < 0.01 * (-uv[i])))[0]; a2 = y[k2[-1]] if len(k2) else y[0]
    k3 = np.where(below & (-uv < 0.10 * (-uv[i])))[0]; a3 = y[k3[-1]] if len(k3) else y[0]
    def lC4(a_):
        Yhi = a_ + c * (e - a_); Ylo = e - c * (e - a_)
        return kap * Hh(y[i] - Ylo, Yhi - y[i])
    l4, l4b, l4c = lC4(a), lC4(a2), lC4(a3)
    emit(f"S3/S4 x/H {xH:4.1f}: peak y {y[i]:.2f}; core U {Uc:.3f} plateau width {wpl:.2f} H (from {ys.min() if len(ys) else float('nan'):.2f});"
         f" e {e:.2f}; a(Umin) {a:.2f} a'(1%uv) {a2:.2f} a''(10%uv) {a3:.2f}; l meas {lm:.3f}; meas/model: Umin-lobe {lm/l4:.2f},"
         f" 1%uv-lobe {lm/l4b if l4b else float('nan'):.2f}, 10%uv-lobe {lm/l4c if l4c else float('nan'):.2f}")
Path(sys.argv[2]).write_text("\n".join(out) + "\n")
