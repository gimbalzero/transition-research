"""Task A: I27 first kill screen, pinch-point omega_0i on measured mean profiles (P1-P5 frozen in PREDICTIONS.md).
SCREEN-GRADE. Usage: OMP_NUM_THREADS=1 python -I task_a.py   (uses 4 worker processes)"""
import sys, re, csv, json
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import numpy as np
from multiprocessing import Pool
from scipy.interpolate import make_smoothing_spline
from scipy.stats import spearmanr
from osabs import OS
import profiles as P

R = P.R; D = P.D
sys.path.insert(0, str(R / "src"))


def smooth(y, v, frac=0.01):
    """PCHIP resample onto 2001 uniform points, Gaussian filter sigma = frac * span, interpolating cubic spline.
    (Addendum 2: the GCV smoothing spline of addendum 1 collapsed to a straight line on these non-uniform grids.)"""
    from scipy.interpolate import PchipInterpolator, CubicSpline
    from scipy.ndimage import gaussian_filter1d
    yy = np.linspace(y[0], y[-1], 2001)
    vv = PchipInterpolator(y, v)(yy)
    if frac > 0: vv = gaussian_filter1d(vv, frac * 2000, mode="nearest")
    return CubicSpline(yy, vv)


def build(y, U, uv, nu, mode):
    """mode: 'wall' (wall at y=0, cut at U max, constant above, lid at 2h); 'walljet' (wall at 0, full data, lid at 2h);
    'channel' (wall at 0, centre at y_max, mirrored, wall at 2 y_max); 'couette' (half, antisymmetric mirror, mid frame);
    'free' (both sides constant, lids one half-span beyond the data); 'sym' (y >= 0 data, even mirror, lids at 2 y_max)."""
    o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]
    k = np.r_[True, np.diff(y) > 1e-12 * max(abs(y).max(), 1)]; y, U, uv = y[k], U[k], uv[k]
    if mode in ("wall", "walljet", "channel", "couette") and y[0] > 1e-9 * y[-1]:
        y = np.r_[0.0, y]; U = np.r_[0.0, U]; uv = np.r_[0.0, uv]
    if mode in ("channel", "couette", "sym"):
        yc = y[-1]
        if mode == "couette":
            Uc = U[-1]; U = U - Uc
            yf = np.r_[y, 2 * yc - y[-2::-1]]; Uf = np.r_[U, -U[-2::-1]]; uvf = np.r_[uv, uv[-2::-1]]
        elif mode == "channel":
            yf = np.r_[y, 2 * yc - y[-2::-1]]; Uf = np.r_[U, U[-2::-1]]; uvf = np.r_[uv, -uv[-2::-1]]
        else:   # sym jet, data y >= 0
            if y[0] > 0: y = np.r_[0.0, y]; U = np.r_[U[0], U]; uv = np.r_[0.0, uv]
            yf = np.r_[-y[:0:-1], y]; Uf = np.r_[U[:0:-1], U]; uvf = np.r_[-uv[:0:-1], uv]
        y, U, uv = yf, Uf, uvf
    sU = smooth(y, U); U1 = sU.derivative(1)(y)
    nut = np.maximum(0.0, -uv * U1 / (U1 ** 2 + (0.05 * np.abs(U1).max()) ** 2))
    sN = smooth(y, nut, 0.02)
    y0, y1 = y[0], y[-1]; h = y1 - y0
    if mode in ("wall", "walljet"):
        lo, hi, top = y0, y1, y0 + 2 * h
        ext_lo, ext_hi = False, True
    elif mode in ("channel", "couette"):
        lo, hi, top = y0, y1, y1; ext_lo = ext_hi = False
    elif mode == "sym":
        lo, hi = y0, y1; ext_lo = ext_hi = True; top = y1 + h / 2; y0 = y0 - h / 2
    else:
        lo, hi = y0, y1; ext_lo = ext_hi = True; top = y1 + h / 2; y0 = y0 - h / 2
    w = 0.1 * (hi - lo)
    def prof(z):
        zc = np.clip(z, lo, hi)
        Uz = sU(zc); U2 = np.where((z >= lo) & (z <= hi), sU.derivative(2)(zc), 0.0)
        g = np.ones_like(z)
        if ext_hi: g = np.where(z > hi, np.exp(-((z - hi) / w) ** 2), g)
        if ext_lo: g = np.where(z < lo, np.exp(-((z - lo) / w) ** 2), g)
        n0 = np.maximum(sN(zc), 0.0) * g
        zz = np.linspace(y0, top, 4001); gg = np.ones_like(zz)
        if ext_hi: gg = np.where(zz > hi, np.exp(-((zz - hi) / w) ** 2), gg)
        if ext_lo: gg = np.where(zz < lo, np.exp(-((zz - lo) / w) ** 2), gg)
        nz = np.maximum(sN(np.clip(zz, lo, hi)), 0.0) * gg
        n1z = np.gradient(nz, zz); n2z = np.gradient(n1z, zz)
        return Uz, U2, nu + n0, np.interp(z, zz, n1z), np.interp(z, zz, n2z)
    return prof, (y0, top), (sU, sN, lo, hi)


def station_scales(y, U, uv):
    o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]
    s = np.abs(np.gradient(U, y)); i = int(np.argmax(-uv))
    jlo = int(np.argmin(U[:i + 1])); jhi = i + int(np.argmax(U[i:]))
    dU = U[jhi] - U[jlo]; dom = dU / s[jlo:jhi + 1].max()
    return dU, dom, 0.5 * (U[jhi] + U[jlo])


def solve(job):
    key, y, U, uv, nu, mode, N, dU, dom = job
    try:
        prof, (a, b), _ = build(y, U, uv, nu, mode)
        os_ = OS(N, a, b, prof); os2 = OS(int(1.5 * N), a, b, prof)
        al = np.linspace(0.05, 2.5, 25) * 2 / dom
        r = os_.omega0(al, other=os2)
        out = dict(key=key, N=N, w0i=r["w0i"], wit=r["wi_temporal"], kind=r["kind"], w0p=r["w0i"] * dom / dU if np.isfinite(r["w0i"]) else r["w0i"],
                   witp=r["wi_temporal"] * dom / dU, a0=str(r.get("a0")))
    except Exception as e:
        out = dict(key=key, N=N, w0i=np.nan, w0p=np.nan, wit=np.nan, witp=np.nan, kind="error: " + repr(e)[:80], a0="")
    return out


def controls():
    from turbmom import data as TD
    C = {}
    prof = TD.load_all(include_bl=True)
    ch = {round(p.Re_tau): p for p in prof if p.geometry == "channel"}
    for target in (550, 2000):
        p = min(ch.values(), key=lambda q: abs(q.Re_tau - target))
        C[f"channel {p.Re_tau:.0f}"] = (p.yp, p.U, p.uv, 1.0, "channel", p.Re_tau)
    cou = [p for p in prof if p.geometry == "couette"]
    p = min(cou, key=lambda q: abs(q.Re_tau - 500))
    C[f"Couette {p.Re_tau:.0f}"] = (p.yp, p.U, p.uv, 1.0, "couette", p.Re_tau)
    bl = [p for p in prof if p.geometry == "bl"]; p = max(bl, key=lambda q: q.meta["Re_theta"])
    C[f"ZPG Schlatter Re_th {p.meta['Re_theta']:.0f}"] = (p.yp, p.U, p.uv, 1.0, "wall", p.Re_tau)
    B = np.load(D / "apg_bl_dns" / "bobke2017_m18n.npz"); k = len(B["idx"]) // 2; j = int(B["idx"][k])
    yb, Ub, uvb = B["y"][k], B["U"][k], B["uv"][k]; nb = float(B["nu"][j]); ut = float(B["ut"][j])
    C[f"Bobke m18n x={B['x'][j]:.0f}"] = (yb, Ub, uvb, nb, "wall", ut / nb)
    txt = (D / "mixing_layer_mehta1991" / "SHL02_C01.dat").read_text()
    blocks = re.split(r"LEGEND = '([^']*)'", txt); best = None
    for lab, body in zip(blocks[1::2], blocks[2::2]):
        a = np.array([[float(v) for v in l.split()] for l in body.splitlines() if l.strip() and re.match(r"^\s*-?\d", l) and len(l.split()) == 9])
        if len(a) >= 10: best = (lab, a)
    lab, a = best
    # U* = (U - U2)/(U1 - U2), r = U2/U1 = 0.5, lab (splitter-plate) frame in units of U1; zeta similarity units;
    # stress sign taken as -|uv| (momentum flux down the gradient); molecular nu ~ 3e-5 in (U1, delta) units
    C[f"Mehta r0.5 {lab}"] = (a[:, 0], 0.5 + 0.5 * a[:, 1], -np.abs(a[:, 5]), 3e-5, "free", None)
    rows = [r for r in csv.reader(l for l in open(D / "plane_jet_temporal" / "vrh2014_fig4.csv") if not l.startswith("#"))][1:]
    b = np.array([[float(r[1]), float(r[2])] for r in rows if r[0] == "b"]); c = np.array([[float(r[1]), float(r[2])] for r in rows if r[0] == "c"])
    uvj = -np.interp(b[:, 0], c[:, 0], c[:, 1])   # panel c is -u'v'/u_c^2 (positive for y > 0)
    C["plane jet vRH2014"] = (b[:, 0], b[:, 1], uvj, 1e-4, "sym", None)
    A = np.array([[float(v) for v in l.split()] for l in open(D / "wall_jet_ercoftac" / "table7.dat") if l.strip() and not l.startswith("#") and len(l.split()) == 6])
    A = A[np.argsort(A[:, 0])]; A = A[np.r_[True, np.diff(A[:, 0]) > 0]]          # one duplicated y row dropped
    C["wall jet ERCOFTAC x/b=100"] = (A[:, 0] * 1e-3, A[:, 1], A[:, 5], 1.041e-6, "walljet", 0.02015 / 1.041e-6)
    return C


def main():
    F = P.load()
    jobs, meta = [], {}
    for nm, f in F.items():
        for (x, yw, y, U, uv) in f["stations"]:
            xi = x - f["xs"]
            if not (0 < xi <= f["Lb"]): continue
            yw = y.min() if yw is None else yw
            dU, dom, Uc = station_scales(y, U, uv)
            key = f"{nm}|{x:.4f}"; meta[key] = dict(flow=nm, xi=xi, dU=dU, dom=dom, Uc=Uc)
            jobs.append((key, y - yw, U, uv, f["nu"], "wall", 80, dU, dom))
    Cn = controls()
    for nm, (y, U, uv, nu, mode, ret) in Cn.items():
        if mode in ("free", "sym"):
            o = np.argsort(y); dU = U.max() - U.min(); s = np.abs(np.gradient(U[o], y[o])); dom = dU / s.max()
        elif mode == "walljet":
            dU = U.max(); im = int(np.argmax(U)); dom = dU / np.abs(np.gradient(U[im:], y[im:])).max()
        else:
            o = np.argsort(y); dU = U.max() - U.min(); dom = dU / np.abs(np.gradient(U[o], y[o])).max()
        key = f"CONTROL {nm}"; meta[key] = dict(flow=nm, xi=0, dU=dU, dom=dom, ret=ret)
        jobs.append((key, y, U, uv, nu, mode, 80, dU, dom))
    with Pool(4) as pool:
        r80 = {r["key"]: r for r in pool.map(solve, jobs, chunksize=1)}
    first = {}
    for k in r80:
        first.setdefault(meta[k]["flow"], k)
    redo = [j[:6] + (120,) + j[7:] for j in jobs if (np.nan_to_num(r80[j[0]]["w0p"], nan=1.0) > -0.05) or first[meta[j[0]]["flow"]] == j[0]]
    with Pool(4) as pool:
        r120 = {r["key"]: r for r in pool.map(solve, redo, chunksize=1)}
    json.dump(dict(meta=meta, r80=r80, r120=r120), open(HERE / "task_a_results.json", "w"), indent=0, default=str)
    report(F, meta, r80, r120)


def report(F, meta, r80, r120, und_on=True):
    def val(r):
        # UNDETERMINED (temporally unstable, no verified saddle) counts as ON: tiny positive marker
        if r["kind"].startswith("saddle not found"): return 1e-300 if und_on else -1e-300
        return r["w0i"]
    def cls(k):
        a = val(r80[k]); b = val(r120[k]) if k in r120 else None
        v = b if b is not None else a
        unres = b is not None and np.isfinite(a) and np.isfinite(b) and (a > 0) != (b > 0)
        return v, unres
    print("SCREEN-GRADE. omega_0i+ = omega_0i delta_om/dU. kind: 'temporal bound' = temporally stable (omega_0i <= value < 0).")
    print("\n== per station: flow | xi/Lb | N80 w0i+ (kind) | N120 w0i+ | temporal max+")
    flows = {}
    for k, m in meta.items(): flows.setdefault(m["flow"], []).append(k)
    unresolved = []
    for fl, ks in flows.items():
        for k in sorted(ks, key=lambda q: meta[q]["xi"]):
            m = meta[k]; a = r80[k]; b = r120.get(k)
            Lb = F[fl]["Lb"] if fl in F else 1
            v, un = cls(k)
            if un: unresolved.append(k)
            print(f"{fl:28s} {m['xi']/Lb:5.2f} | {a['w0p']:+8.4f} {a['kind'][:15]:15s} | {('%+8.4f' % b['w0p']) if b else '    -   '} | {a['witp']:+.4f}{'  UNRESOLVED' if un else ''}{'  SPLINE' if fl in F and F[fl]['sparse'] else ''}")
    def any_pos(fl, lo, hi):
        ks = [k for k in flows.get(fl, []) if lo < meta[k]["xi"] / F[fl]["Lb"] <= hi]
        return any(cls(k)[0] > 0 for k in ks), len(ks)
    print("\n== P1 attached controls (omega_0i <= 0 required)")
    p1 = True
    for k in [k for k in meta if k.startswith("CONTROL")]:
        v, _ = cls(k); p1 &= not (v > 0)
        print(f"  {meta[k]['flow']:30s} w0i {v:+.4e}  ({r80[k]['kind']})")
    print("  P1:", "PASS" if p1 else "FAIL")
    print("\n== P2 sharp lips, 0 < xi <= 0.3 Lb (SPLINE)")
    p2 = True
    for fl in ("D&S a0", "D&S a6"):
        on, n = any_pos(fl, 0, 0.3); p2 &= not on; print(f"  {fl}: any omega_0i > 0: {on} (n {n})")
    print("  P2:", "PASS" if p2 else "FAIL")
    print("\n== P3 thin flows, every station 0 < xi <= Lb")
    p3 = True; thin_on = []
    for fl in ("Coleman A", "Coleman B", "Coleman C", "Gaussian bump", "conv-div"):
        on, n = any_pos(fl, 0, 1.0); p3 &= not on; thin_on += [fl] if on else []; print(f"  {fl}: any omega_0i > 0: {on} (n {n})")
    print("  P3:", "PASS" if p3 else "FAIL")
    smooth = [fl for fl in F if F[fl]["kind"] == "smooth"]
    on_s = {fl: any_pos(fl, 0, 1.0)[0] for fl in smooth}
    frac = np.mean(list(on_s.values()))
    print(f"\n== P4 smooth flows ({len(smooth)}): ON somewhere in 0-1 Lb: {sum(on_s.values())} ({frac:.0%})")
    for fl in smooth: print(f"  {fl:28s} {'ON' if on_s[fl] else 'off'}")
    cs_on = on_s["curved step"]; a6_off = not any_pos("D&S a6", 0, 0.3)[0]
    split = cs_on and a6_off
    print(f"  curved step ON: {cs_on}; D&S a6 OFF (0-0.3 Lb): {a6_off}; split: {split}")
    p4 = frac >= 0.8 and split
    print("  P4:", "PASS" if p4 else "FAIL")
    # P5
    ratio = {"D&S a0": 1.02, "D&S a6": 1.06, "curved step": 2.29, "Krank hill 10595": 2.21, "Krank hill 5600": 2.07, "hump PIV": 1.72,
             "Gaussian bump": 0.79, "conv-div": 0.95, "hump Uzun": 1.51, "Coleman A": 0.56, "Coleman B": 0.52, "Coleman C": 0.29}
    s5 = (R / "reports/turbmom_ops/ideas/inventor/2026-12-19_separated_growth_rate_screens/screen5.log").read_text()
    for m in re.finditer(r"X (\S+)\s+ratio_l ([\d.]+)", s5): ratio["X " + m.group(1)] = float(m.group(2))
    def integ(fl):
        ks = sorted([k for k in flows[fl] if 0 < meta[k]["xi"] <= F[fl]["Lb"]], key=lambda q: meta[q]["xi"])
        if not ks: return np.nan
        xi = np.array([meta[k]["xi"] for k in ks]); v = np.array([max(cls(k)[0], 0) / meta[k]["dU"] for k in ks])
        v[v < 1e-200] = 0.0                                   # UNDETERMINED contributes 0 to I
        return float(np.trapezoid(v, xi)) if len(ks) > 1 else float(v[0] * F[fl]["Lb"])
    names = [n for n in ratio if n in F]
    I = {n: integ(n) for n in names}
    I["Balakumar hill"] = integ("Balakumar hill")
    print(f"\n== P5 ordering: I = int max(w0i,0)/dU dxi over the bubble; n {len(names)}")
    for n in names: print(f"  {n:28s} ratio_l {ratio[n]:.2f}  I {I[n]:.4f}")
    def sp(ns):
        x = np.array([ratio[n] for n in ns]); y = np.array([I[n] for n in ns])
        if np.ptp(y) == 0: return float("nan")
        return float(spearmanr(x, y).statistic)
    sa = sp(names); sx = sp([n for n in names if n.startswith("X ")])
    ratio["Balakumar hill"] = 1.78; sb = sp(names + ["Balakumar hill"])
    print(f"  Spearman all (n {len(names)}): {sa:+.2f}   within Xiao (n {len([n for n in names if n.startswith('X ')])}): {sx:+.2f}   (side: with Balakumar n {len(names)+1}: {sb:+.2f})")
    p5 = (sa >= 0.5) and (sx >= 0.4)
    print("  P5:", "PASS" if p5 else "FAIL", "(nan = I constant, Spearman undefined -> FAIL)")
    print("\n== KILL CONDITION (frozen text)")
    k1 = not p1
    mis_s = 1 - frac
    sharp_on = [fl for fl in ("D&S a0", "D&S a6") if any_pos(fl, 0, 0.3)[0]]
    k2 = mis_s > 0.2 or bool(sharp_on) or bool(thin_on)
    k3 = not split
    k4 = not (sa >= 0.3)            # nan (I constant) -> P5 not >= +0.3 -> kill clause true
    print(f"  P1 fails outside y+ 30: {k1}")
    print(f"  on/off misclassifies >20% of smooth ({mis_s:.0%}) or any sharp ({sharp_on}) or thin ({thin_on}): {k2}")
    print(f"  curved-step / D&S a6 not split: {k3}")
    print(f"  P5 below +0.3 (Spearman all {sa:+.2f}): {k4}")
    print("  KILL VERDICT:", "KILLED" if (k1 or k2 or k3 or k4) else "SURVIVES")
    print(f"  unresolved stations (sign differs N80/N120): {len(unresolved)} {unresolved[:10]}")
    und = [k for k in meta if (r120.get(k) or r80[k])["kind"].startswith("saddle not found")]
    print(f"  UNDETERMINED stations (counted ON): {len(und)}: " + ", ".join(sorted({meta[k]['flow'] for k in und})))


if __name__ == "__main__":
    if "--from-json" in sys.argv:      # re-print the report from the committed results of the full run (about 1 h)
        d = json.load(open(HERE / "task_a_results.json")); F = P.load()
        for rr in (d["r80"], d["r120"]):
            for r in rr.values():
                for k in ("w0i", "w0p", "wit", "witp"): r[k] = float(r[k])
        for m in d["meta"].values():
            for k in ("xi", "dU", "dom", "Uc"):
                if k in m: m[k] = float(m[k])
        print("Report re-printed from task_a_results.json (full run: python -I task_a.py, about 1 h on 4 cores).")
        print("\n######## READING 1 (frozen, addendum 2): UNDETERMINED stations count as ON")
        report(F, d["meta"], d["r80"], d["r120"], und_on=True)
        print("\n######## READING 2 (sensitivity, not frozen): UNDETERMINED stations count as OFF")
        report(F, d["meta"], d["r80"], d["r120"], und_on=False)
    else:
        main()
