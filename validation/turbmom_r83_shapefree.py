"""Result 83: shape-free integral transport measures across free-shear flows (A) and convected-frame growth (B).

Rule committed in reports/turbmom_results/R83.md (f07fd8f) before this script was written.
  dU: wake centre deficit, jet centre excess, mixing layer U1-U2. Wakes/jets one side; mixing layer full layer.
  M1 = int|uv| / (dU int sqrt(k))   over k >= 0.10 k_max (0.05 reported)
  M2 = max|uv| / (dU sqrt(k_max))
  M3 = max|uv| / (dU q_uv),  q_uv = int sqrt(k)|uv| / int|uv|
  guard: T1 = int|uv| / (dU^2 W_k1), W_k1 = int sqrt(k)/sqrt(k_max) (same mask);  T2 = T3 = max|uv|/dU^2
  B: G = (U_conv/dU) d(width)/dx, U_conv weighted by the momentum-thickness integrand.
Two resolutions: n 400 and 800.

    python3 validation/turbmom_r83_shapefree.py   -> .log and .json alongside
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.special import erf

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r66_vprime as R66  # noqa: E402
import turbmom_r79_temporal_jet as R79  # noqa: E402
import turbmom_round_wake_budget as R64  # noqa: E402
from turbmom_unify_invariant import _tecplot_curves  # noqa: E402

D = ROOT / "data"
LOG, OUT = [], {}
TOL = 0.15
trap = R64.trap
PASS_SET = ("temporal jet vRH2014", "temporal jet Cimarelli2021", "plane wake MRE unforced",
            "plane wake MRE weakly forced", "plane wake W&M", "spatial plane jet G&W", "temporal ML R&M TBL",
            "temporal ML R&M FTBL", "temporal ML R&M GTBL", "spatial ML Bell&Mehta", "spatial ML Mehta r0.5",
            "spatial ML Mehta r0.6", "spatial ML Mehta r0.7")
R71_LNU = {"temporal jet vRH2014": 0.142, "temporal jet Cimarelli2021": 0.151, "plane wake MRE unforced": 0.172,
           "plane wake MRE weakly forced": 0.207, "plane wake W&M": 0.189, "spatial plane jet G&W": 0.116,
           "spatial ML Bell&Mehta": 0.130}


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


def pchip(x, y, z):
    x, y = np.asarray(x, float), np.asarray(y, float)
    o = np.argsort(x)
    x, y = x[o], y[o]
    keep = np.r_[True, np.diff(x) > 0]
    return PchipInterpolator(x[keep], y[keep], extrapolate=False)(z)


# --------------------------------------------------------------------------------------------- measures
def measures(y, uv, k, dU=1.0, frac=0.10):
    uv, k = np.abs(uv), np.clip(k, 0, None)
    q = np.sqrt(k)
    m = k >= frac * k.max()
    Iuv_m = trap(np.where(m, uv, 0.0), y)
    Iq_m = trap(np.where(m, q, 0.0), y)
    Iuv = trap(uv, y)
    q_uv = trap(q * uv, y) / Iuv
    W_k1 = Iq_m / q.max()
    return dict(M1=Iuv_m / (dU * Iq_m), M2=uv.max() / (dU * q.max()), M3=uv.max() / (dU * q_uv),
                T1=Iuv_m / (dU ** 2 * W_k1), T2=uv.max() / dU ** 2, q_uv=q_uv, k_max=float(k.max()),
                uv_max=float(uv.max()), W_uv=Iuv / uv.max(), W_k1=W_k1,
                k_edge=float(k[-1] / k.max()), k_edge_lo=float(k[0] / k.max()))


# --------------------------------------------------------------------------------------------- loaders
def rm_load():
    d = {}
    for l in open(D / "mixing_layer_rogers_moser1994" / "fig14_normal_stresses.csv"):
        if l.startswith("#") or l.startswith("component"):
            continue
        c, case, x, v = l.strip().split(",")
        d.setdefault(case, {}).setdefault(c, []).append((float(x), float(v)))
    return d


def rm_case(n, case, r):
    """R&M temporal layer: measured normal stresses (xi = y/delta_m), erf mean with that delta_m, uv from the
    temporal momentum balance -uv/dU^2 = -r int_{-inf}^{eta} eta' F' d eta'."""
    d = rm_load()[case]
    z = np.linspace(-5.0, 5.0, n)
    comp = {c: np.nan_to_num(np.clip(pchip(*np.array(d[c]).T, z), 0, None)) for c in ("u2", "v2", "w2")}
    k = 0.5 * (comp["u2"] + comp["v2"] + comp["w2"])
    s = 1.0 / 0.398942                      # erf scale with delta_m = 1 (theta = s/sqrt(2 pi))
    zf = np.linspace(-12, 5.0, 20 * n)
    Fp = np.exp(-(zf / s) ** 2) / (s * np.sqrt(np.pi))
    tau = -r * np.concatenate([[0.0], np.cumsum(0.5 * (zf[1:] * Fp[1:] + zf[:-1] * Fp[:-1]) * np.diff(zf))])
    uv = np.interp(z, zf, tau)
    U = 0.5 * (1 + erf(z / s))
    return z, U, uv, k


def shl01_far(n):
    """Bell & Mehta SHL01 C01: mean of the four far stations (U 4:8, u2 13:17, v2 21:25, w2 29:33, uv 37:41)."""
    a = _tecplot_curves(D / "free_shear_agard" / "SHL01_C01.dat")
    z = np.linspace(-3.0, 3.0, n)
    avg = lambda cs: np.mean([np.interp(z, c[:, 0], c[:, 1]) for c in cs], axis=0)
    U, uu, vv, ww, uv = avg(a[4:8]), avg(a[13:17]), avg(a[21:25]), avg(a[29:33]), np.abs(avg(a[37:41]))
    return z, U, uv, 0.5 * (uu + vv + ww), vv, ww


def mehta_profiles(r_idx, n):
    """Mehta 1991 SHL02 C0r: mean of the four far stations (x 144-267 cm) on zeta in [-3, 3]."""
    blocks, cur = [], None
    for l in open(D / "mixing_layer_mehta1991" / f"SHL02_C0{r_idx}.dat"):
        if "LEGEND" in l:
            cur = []
            blocks.append((l.split("'")[1], cur))
            continue
        try:
            v = [float(x) for x in l.split()]
        except ValueError:
            continue
        if len(v) == 9 and cur is not None:
            cur.append(v)
    far = blocks[-4:]
    z = np.linspace(-3.0, 3.0, n)
    cols = {}
    for name, ci in (("U", 1), ("erf", 2), ("u2", 3), ("v2", 4), ("uv", 5)):
        prof = []
        for _, b in far:
            b = np.array(b)
            v = pchip(b[:, 0], b[:, ci], z)
            if name in ("U", "erf"):            # beyond the data: U* = 0 on the low side, 1 on the high side
                v = np.where(np.isnan(v) & (z < b[:, 0].min()), 0.0, v)
                v = np.where(np.isnan(v) & (z > b[:, 0].max()), 1.0, v)
            prof.append(np.nan_to_num(v, nan=0.0))
        cols[name] = np.mean(prof, axis=0)
    erf_chk = float(np.max(np.abs(np.array(far[0][1])[:, 2] - 0.5 * (1 + erf(np.array(far[0][1])[:, 0])))))
    return z, cols, [nm for nm, _ in far], erf_chk


def mehta_case(r_idx, n, c_w):
    z, c, names, erf_chk = mehta_profiles(r_idx, n)
    u2, v2 = np.clip(c["u2"], 0, None), np.clip(c["v2"], 0, None)
    k = 0.5 * (u2 + v2 + c_w * v2)
    return z, c["U"], np.abs(c["uv"]), k, names, erf_chk


def mehta_growth():
    """C06: delta(x) symbols and the paper's dashed fits, per r."""
    curves, cur, kind, lab = [], None, None, None
    for l in open(D / "mixing_layer_mehta1991" / "SHL02_C06.dat"):
        if "LEGEND" in l:
            lab = l.split("'")[1]
        if "LINE" in l:
            kind = "sym" if "SYMBOLS" in l else "fit"
        if l.strip().startswith("$END"):
            cur = []
            curves.append((kind, lab, cur))
            continue
        try:
            v = [float(x) for x in l.split()]
        except ValueError:
            continue
        if len(v) == 2 and cur is not None:
            cur.append(v)
    out, seen = {}, set()
    for kind, lab, pts in curves:
        if not pts or lab is None:
            continue
        key = (kind, lab)
        if key in seen:          # the file repeats the figure in a second frame
            continue
        seen.add(key)
        out.setdefault(lab, {})[kind] = np.array(pts)
    return out


# --------------------------------------------------------------------------------------------- part A
def part_a(n):
    R = {}
    eta, U, dU, uv, k, cfit, a = R79.vrh(n, "fit")
    R["temporal jet vRH2014"] = measures(eta, uv, k)
    eta, U, dU, uv, k, v2, extra = R79.cim(n)
    R["temporal jet Cimarelli2021"] = measures(eta, uv, k)
    for case, S, nm in (("unf", 0.060, "plane wake MRE unforced"), ("wf", 0.105, "plane wake MRE weakly forced"),
                        ("wm", 0.085, "plane wake W&M")):
        eta, f, df, uv, k, v2 = R79.mre(n, case, S)
        R[nm] = measures(eta, uv, k)
    e, U, dU, uv, k, v2 = R66.plane_jet(n)
    R["spatial plane jet G&W"] = measures(e, uv, k)
    for case, r in (("TBL", 0.014), ("FTBL", 0.014), ("GTBL", 0.017)):
        z, U, uv, k = rm_case(n, case, r)
        R[f"temporal ML R&M {case}"] = measures(z, uv, k)
    z, U, uv, k, vv, ww = shl01_far(n)
    R["spatial ML Bell&Mehta"] = measures(z, uv, k)
    c_w = trap(ww, z) / trap(vv, z)
    for i, rr in enumerate((0.5, 0.6, 0.7, 0.8, 0.9), start=1):
        z, U, uv, k, names, erf_chk = mehta_case(i, n, c_w)
        R[f"spatial ML Mehta r{rr}"] = measures(z, uv, k)
        R[f"spatial ML Mehta r{rr}"]["erf_check"] = erf_chk
    # reported only
    eta = np.linspace(0, 4.0, 2 * n + 1)
    kpk = float(np.mean([0.5 * (r[1] + r[2] + r[3]) for r in
                         np.loadtxt(D / "plane_wake_weygandt_mehta1989" / "stations_turb.dat") if r[0] > 400]))
    f, df, uv, k = R64.plane_wake(0.085, eta, kpk, "A")
    R["plane wake repo (R64 shape A)"] = measures(eta, uv, k)
    e, U, dU, uv, k, v2 = R66.round_jet(n)
    R["round jet HCG"] = measures(e, uv, k)
    R["round jet HCG (r dr weighted)"] = measures_r(e, uv, k)
    S_disk = R64.R12 * R64.A_DISK / (3 * R64.B_DISK)
    S_dns = R64.R12 * R64.A_DNS / (3 * R64.B_DNS)
    umx = np.array([float(r[2]) for r in R64.umax if r[0] == "dns" and float(r[1]) >= 1000])
    sc_dns = umx.mean() / R64.prof_u[:, 3].max()
    eta = np.linspace(0, 4.0, 2 * n + 1)
    for nm, S, sc in (("round wake disk", S_disk, 1.0), ("round wake DNS", S_dns, sc_dns)):
        f, df, uv, k = R64.round_wake(S, sc, 1.25, eta)
        R[nm] = measures(eta, uv, k)
    return R, c_w


def measures_r(y, uv, k):
    """Round flows, area-weighted variant (r dr), reported only."""
    w = y
    uv, k = np.abs(uv), np.clip(k, 0, None)
    q = np.sqrt(k)
    m = k >= 0.1 * k.max()
    q_uv = trap(q * uv * w, y) / trap(uv * w, y)
    return dict(M1=trap(np.where(m, uv * w, 0), y) / trap(np.where(m, q * w, 0), y), M2=uv.max() / q.max(),
                M3=uv.max() / q_uv, T1=float("nan"), T2=uv.max(), q_uv=q_uv, k_max=float(k.max()),
                uv_max=float(uv.max()), W_uv=float("nan"), W_k1=float("nan"), k_edge=float(k[-1] / k.max()),
                k_edge_lo=1.0)


# --------------------------------------------------------------------------------------------- part B
def part_b(n):
    B = {}
    # still-air plane jet G&W: U_conv/U_c = int U^3 / int U^2 (w = U |U - 0|)
    e, U, dU, uv, k, v2 = R66.plane_jet(n)
    Ucv = trap(U * U * U, e) / trap(U * U, e)
    B["jet G&W still air"] = dict(Uconv_over_dU=Ucv, dwidth_dx=0.100, G=Ucv * 0.100, G_hi=Ucv * 0.110)
    # temporal jets: frame of the jet, G = S
    B["temporal jet ref"] = dict(G=0.5 * (0.0715 + 0.071))
    # Mehta family
    gr = mehta_growth()
    for i, rr in enumerate((0.5, 0.6, 0.7, 0.8, 0.9), start=1):
        z, c, names, _ = mehta_profiles(i, n)
        Us = np.clip(c["U"], 0, 1)
        w = Us * (1 - Us)
        dm_over_delta = trap(w, z)
        Ucv = trap((rr / (1 - rr) + Us) * w, z) / trap(w, z)
        g = gr[f"r = {rr}"]
        s = g["sym"]
        sel = s[:, 0] >= 100.0
        slope = float(np.polyfit(s[sel, 0], s[sel, 1], 1)[0])
        fit = g["fit"]
        slope_paper = float((fit[1, 1] - fit[0, 1]) / (fit[1, 0] - fit[0, 0]))
        lam = (1 - rr) / (1 + rr)
        B[f"ML Mehta r{rr}"] = dict(Uconv_over_dU=Ucv, Uconv_ideal=0.5 * (1 + rr) / (1 - rr), dm_over_delta=dm_over_delta,
                                    ddelta_dx=slope, ddelta_dx_paper=slope_paper, slope_over_lambda=slope / lam,
                                    G=Ucv * dm_over_delta * slope, G_paper=Ucv * dm_over_delta * slope_paper,
                                    stations=names)
    B["ML Bell&Mehta (R&M quote)"] = dict(G=0.016)
    B["ML single stream L&L (R&M README)"] = dict(G=0.081 / 4.8)
    B["ML single stream W&F (R&M README)"] = dict(G=0.098 / 4.8)
    B["ML temporal R&M TBL ref"] = dict(G=0.014)
    B["ML temporal R&M GTBL (forced)"] = dict(G=0.017)
    return B


# --------------------------------------------------------------------------------------------- main
def spread(vals):
    v = np.array(list(vals))
    return float(v.max() / v.min())


def main():
    emit("Result 83: shape-free transport measures (A) and convected-frame growth (B); rule committed f07fd8f")
    RA = {nn: part_a(nn) for nn in (400, 800)}
    RB = {nn: part_b(nn) for nn in (400, 800)}
    hi, c_w = RA[800]
    lo = RA[400][0]
    worst = 0.0
    for nm in hi:
        for kk in ("M1", "M2", "M3", "T1", "T2"):
            if np.isfinite(hi[nm][kk]):
                worst = max(worst, abs(hi[nm][kk] / lo[nm][kk] - 1))
    for nm in RB[800]:
        for kk in ("G", "Uconv_over_dU", "dm_over_delta"):
            if kk in RB[800][nm]:
                worst = max(worst, abs(RB[800][nm][kk] / RB[400][nm][kk] - 1))
    emit(f"Resolution: n 400 vs 800, worst relative change {worst:.2%} (limit 2%): "
         f"{'CONVERGED' if worst < 0.02 else 'NOT CONVERGED'}")
    emit(f"Mehta k uses w'^2 = c v'^2 with c = {c_w:.3f} (Bell & Mehta SHL01 far stations, int w'^2 / int v'^2)")
    emit("Mehta erf column check, max |erf col - 0.5(1+erf(zeta))| per case: "
         + ", ".join(f"r{rr} {hi[f'spatial ML Mehta r{rr}']['erf_check']:.1e}" for rr in (0.5, 0.6, 0.7, 0.8, 0.9)))

    emit("\n== Part A: measures (n 800). One shear layer per integral; dU = 1 ==")
    emit(f"{'flow':34s} {'M1':>6s} {'M2':>6s} {'M3':>6s} {'T1':>7s} {'T2':>7s} {'uv_max':>7s} {'k_max':>6s} "
         f"{'q_uv':>6s} {'W_uv':>6s} {'k_end/kmax':>10s} {'M1@0.05':>7s} {'R71 Lnu':>7s}")
    lo05 = {}
    for nm, d in hi.items():
        emit(f"{nm:34s} {d['M1']:6.4f} {d['M2']:6.4f} {d['M3']:6.4f} {d['T1']:7.4f} {d['T2']:7.4f} "
             f"{d['uv_max']:7.4f} {d['k_max']:6.4f} {d['q_uv']:6.4f} {d['W_uv']:6.3f} "
             f"{min(d['k_edge'], d['k_edge_lo']):10.3f} {'':7s} {R71_LNU.get(nm, float('nan')):7.3f}")
    # M1 truncation sensitivity (recompute at 0.05)
    emit("M1 with the k >= 0.05 k_max mask (sensitivity, not used):")
    sens = sensitivity_05(800, c_w)
    for nm, v in sens.items():
        emit(f"  {nm:34s} M1@0.05 {v:.4f} ({v / hi[nm]['M1'] - 1:+.1%})")

    emit("\n== Part A: spread over the planar pass set (max/min; limit 1.15) ==")
    verdict_A = False
    res = {}
    for kk in ("M1", "M2", "M3"):
        vals = {nm: hi[nm][kk] for nm in PASS_SET}
        sp = spread(vals.values())
        nmax = max(vals, key=vals.get)
        nmin = min(vals, key=vals.get)
        res[kk] = sp
        emit(f"{kk}: spread {sp:.2f}  (max {nmax} {vals[nmax]:.4f}; min {nmin} {vals[nmin]:.4f})  "
             f"{'COLLAPSE' if sp <= 1 + TOL else 'no collapse'}")
        # class means
        cls = {"temporal jets": PASS_SET[0:2], "plane wakes": PASS_SET[2:5], "spatial jet": PASS_SET[5:6],
               "temporal ML": PASS_SET[6:9], "spatial ML": PASS_SET[9:13]}
        emit("   class ranges: " + "; ".join(
            f"{c} {min(hi[x][kk] for x in m):.4f}-{max(hi[x][kk] for x in m):.4f}" for c, m in cls.items()))
    emit(f"Reference: R71 L_nu/half-width spread 1.63x (mean half-width), R71 amendment 1 best 1.46x (stress width)")

    emit("\n== Part A: sensitivity guard (Ti forced/unforced vs S ratio within 15%) and within-class Mi ratios ==")
    guard = {}
    for pair, (f_, u_), Sr in (("plane wake MRE", ("plane wake MRE weakly forced", "plane wake MRE unforced"), 0.105 / 0.060),
                               ("mixing layer R&M", ("temporal ML R&M GTBL", "temporal ML R&M TBL"), 0.017 / 0.014)):
        for kk in ("T1", "T2"):
            rT = hi[f_][kk] / hi[u_][kk]
            ok = abs(rT / Sr - 1) <= TOL
            guard[(pair, kk)] = ok
            emit(f"{pair}: {kk} forced/unforced {rT:.3f} vs S ratio {Sr:.3f} ({rT / Sr - 1:+.1%}) "
                 f"{'PASS' if ok else 'FAIL'}")
        emit(f"{pair}: M forced/unforced ratios " + ", ".join(
            f"{kk} {hi[f_][kk] / hi[u_][kk]:.3f}" for kk in ("M1", "M2", "M3"))
             + f"  (R71 L_nu/width within-class spread: wake 1.14, ML 1.08)")
    g_ok = {kk: guard[("plane wake MRE", "T1" if kk == "M1" else "T2")]
            and guard[("mixing layer R&M", "T1" if kk == "M1" else "T2")] for kk in ("M1", "M2", "M3")}
    for kk in ("M1", "M2", "M3"):
        emit(f"{kk}: collapse {'yes' if res[kk] <= 1 + TOL else 'no'} ({res[kk]:.2f}); guard {'PASS' if g_ok[kk] else 'FAIL'}")
        verdict_A = verdict_A or (res[kk] <= 1 + TOL and g_ok[kk])
    emit(f"DECISIVE (Part A): {'PASS' if verdict_A else 'FAIL'}")

    emit("\n== Post hoc (declared after the decisive answer; diagnostic only): class-mean ratios ==")
    cm = lambda kk, m: float(np.mean([hi[x][kk] for x in m]))
    L = dict(R71_LNU)
    pairs = (("plane wakes / temporal jets", PASS_SET[2:5], PASS_SET[0:2]),
             ("temporal jets / spatial jet", PASS_SET[0:2], PASS_SET[5:6]),
             ("plane wakes / spatial ML", PASS_SET[2:5], PASS_SET[9:13]),
             ("spatial ML / temporal ML", PASS_SET[9:13], PASS_SET[6:9]),
             ("spatial jet / spatial ML", PASS_SET[5:6], PASS_SET[9:13]))
    for lab, a_, b_ in pairs:
        line = f"{lab:30s} " + "  ".join(f"{kk} {cm(kk, a_) / cm(kk, b_):.3f}" for kk in ("M1", "M2", "M3", "T2"))
        la = [L[x] for x in a_ if x in L]
        lb = [L[x] for x in b_ if x in L]
        if la and lb:
            line += f"  L_nu/half-width (R71/R79) {np.mean(la) / np.mean(lb):.3f}"
        emit(line)
    emit("\n== Part A, reported only: Mehta r 0.8/0.9, round flows, R64 shape-A wake row ==")
    for nm in ("spatial ML Mehta r0.8", "spatial ML Mehta r0.9", "plane wake repo (R64 shape A)", "round jet HCG",
               "round jet HCG (r dr weighted)", "round wake disk", "round wake DNS"):
        d = hi[nm]
        emit(f"{nm:34s} M1 {d['M1']:.4f}  M2 {d['M2']:.4f}  M3 {d['M3']:.4f}")
    rset = ("round jet HCG", "round wake disk", "round wake DNS")
    for kk in ("M1", "M2", "M3"):
        emit(f"round flows {kk} spread {spread(hi[x][kk] for x in rset):.2f}; "
             f"with the planar pass set {spread([hi[x][kk] for x in rset + PASS_SET]):.2f}")

    emit("\n== Part B: convected-frame growth G = (U_conv/dU) d(width)/dx ==")
    b = RB[800]
    gj = b["jet G&W still air"]
    ref_j = b["temporal jet ref"]["G"]
    ej = gj["G"] / ref_j - 1
    emit(f"Still-air plane jet G&W: U_conv/U_c = {gj['Uconv_over_dU']:.4f}; db/dx 0.100 -> G = {gj['G']:.4f} "
         f"(0.110 -> {gj['G_hi']:.4f}); temporal jet 0.0713: {ej:+.1%} ({gj['G_hi'] / ref_j - 1:+.1%}) "
         f"B-jet {'PASS' if abs(ej) <= TOL else 'FAIL'}")
    emit(f"  (frame without the weighting, U_conv = U_c: G = 0.100, {0.100 / ref_j - 1:+.1%})")
    emit(f"{'case':36s} {'Uconv/dU':>8s} {'(1+r)/2(1-r)':>12s} {'dm/delta':>8s} {'ddelta/dx':>9s} {'paper':>7s} "
         f"{'slope/lam':>9s} {'G':>7s} {'G paper':>7s} {'vs 0.014':>8s}")
    fam = {}
    for rr in (0.5, 0.6, 0.7, 0.8, 0.9):
        d = b[f"ML Mehta r{rr}"]
        fam[rr] = d["G"]
        emit(f"{'ML Mehta r' + str(rr):36s} {d['Uconv_over_dU']:8.4f} {d['Uconv_ideal']:12.4f} {d['dm_over_delta']:8.4f} "
             f"{d['ddelta_dx']:9.5f} {d['ddelta_dx_paper']:7.5f} {d['slope_over_lambda']:9.4f} {d['G']:7.4f} "
             f"{d['G_paper']:7.4f} {d['G'] / 0.014 - 1:+8.1%}")
    for nm in ("ML Bell&Mehta (R&M quote)", "ML single stream L&L (R&M README)", "ML single stream W&F (R&M README)",
               "ML temporal R&M GTBL (forced)"):
        emit(f"{nm:36s} G {b[nm]['G']:.4f}  vs 0.014: {b[nm]['G'] / 0.014 - 1:+.1%}")
    ml_ok = {}
    for nm, v in [(f"Mehta r{rr}", fam[rr]) for rr in (0.5, 0.6, 0.7)] + [
            ("Bell&Mehta", 0.016), ("single stream L&L", 0.081 / 4.8), ("single stream W&F", 0.098 / 4.8)]:
        ml_ok[nm] = abs(v / 0.014 - 1) <= TOL
    emit("B-ML (each self-similar spatial layer within 15% of 0.014): "
         + ", ".join(f"{k_} {'PASS' if v else 'FAIL'}" for k_, v in ml_ok.items()))
    fsp = spread(fam[rr] for rr in (0.5, 0.6, 0.7))
    fmean = float(np.mean([fam[rr] for rr in (0.5, 0.6, 0.7)]))
    emit(f"B-family: Mehta r 0.5-0.7 spread {fsp:.3f} (limit 1.15): {'PASS' if fsp <= 1 + TOL else 'FAIL'}; "
         f"family mean {fmean:.4f}")
    for rr in (0.8, 0.9):
        emit(f"  r {rr}: G/mean {fam[rr] / fmean:.3f} {'DEPARTS (>15%)' if abs(fam[rr] / fmean - 1) > TOL else 'within 15%'}")
    emit(f"  family mean vs temporal R&M TBL 0.014: {fmean / 0.014 - 1:+.1%}; vs forced GTBL 0.017: {fmean / 0.017 - 1:+.1%}")
    emit(f"  single-stream (r=0) vs family mean: L&L {0.081 / 4.8 / fmean - 1:+.1%}, W&F {0.098 / 4.8 / fmean - 1:+.1%}")

    OUT.update(partA={nm: {kk: v for kk, v in d.items()} for nm, d in hi.items()},
               spreads=res, guard={f"{a_}|{b_}": v for (a_, b_), v in guard.items()}, decisive_A=verdict_A,
               partB={nm: {kk: v for kk, v in d.items()} for nm, d in RB[800].items()}, c_w=c_w,
               worst_resolution_change=worst)
    here = Path(__file__).with_suffix("")
    Path(str(here) + ".log").write_text("\n".join(LOG) + "\n")
    Path(str(here) + ".json").write_text(json.dumps(OUT, indent=1, default=float))


def sensitivity_05(n, c_w):
    out = {}
    eta, U, dU, uv, k, cfit, a = R79.vrh(n, "fit")
    out["temporal jet vRH2014"] = measures(eta, uv, k, frac=0.05)["M1"]
    eta, U, dU, uv, k, v2, extra = R79.cim(n)
    out["temporal jet Cimarelli2021"] = measures(eta, uv, k, frac=0.05)["M1"]
    for case, S, nm in (("unf", 0.060, "plane wake MRE unforced"), ("wf", 0.105, "plane wake MRE weakly forced"),
                        ("wm", 0.085, "plane wake W&M")):
        eta, f, df, uv, k, v2 = R79.mre(n, case, S)
        out[nm] = measures(eta, uv, k, frac=0.05)["M1"]
    e, U, dU, uv, k, v2 = R66.plane_jet(n)
    out["spatial plane jet G&W"] = measures(e, uv, k, frac=0.05)["M1"]
    for case, r in (("TBL", 0.014), ("GTBL", 0.017)):
        z, U, uv, k = rm_case(n, case, r)
        out[f"temporal ML R&M {case}"] = measures(z, uv, k, frac=0.05)["M1"]
    z, U, uv, k, vv, ww = shl01_far(n)
    out["spatial ML Bell&Mehta"] = measures(z, uv, k, frac=0.05)["M1"]
    z, U, uv, k, names, _ = mehta_case(2, n, c_w)
    out["spatial ML Mehta r0.6"] = measures(z, uv, k, frac=0.05)["M1"]
    return out


if __name__ == "__main__":
    main()
