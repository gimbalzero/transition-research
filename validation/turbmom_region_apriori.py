"""Result 56, a-priori check (data only, no model solution): which region-size measure collapses the
measured eddy length once the wall length is taken out?

For every profile of Result 51 (DNS / LES / measured; the plane wake's stress from the momentum balance
of its measured Gaussian profile, at the Weygandt & Mehta S = 0.085 and at the Moser-Rogers-Ewing
unforced / weakly forced S = 0.060 / 0.105):

    l_m = sqrt(|uv|)/|dU/dy|                                   (measured)
    l_w = kappa D d_w tau_hat^p (r/R)^q                         (the principle's wall length; tau_hat =
          |tau|/tau_w of the OWNING wall, tau = |uv| + nu dU/dy; owner = the wall whose stress region holds
          the point; l_w = infinity where no wall owns the point: free flows, wall-jet outer layer)
    rule:  l = min(l_w, Lambda M)

Candidate region sizes M (all from the measured stress; tau_R = peak |tau| of the region):
    Ws    stress-weighted size of the point's STRESS region (one sign of uv; Result 51's W_tau),
          planar int |tau| dy / tau_R everywhere (also in axisymmetric flows)
    Wsa   the same with the axisymmetric weighting r dr: area-equivalent radius sqrt(2 int|tau| r dr/tau_R)
          for a region that contains the axis, (2/(r0+r1)) int|tau| r dr/tau_R for an annulus
          (= the width for uniform stress in both cases); planar flows: = Ws
    Wt    stress-weighted size of the whole TURBULENT region (walls and TNTIs; zero-stress surfaces
          are interior, Results 33/51): int |tau| / max|tau| over wall-to-wall / wall-to-front / front-to-front,
          with the r dr weighting (area-equivalent radius / mean-circumference form) in axisymmetric flows
    Wf    geometric width of the turbulent region (front-to-front, wall-to-front; TNTI at 5% |uv|)

Per class: Lambda fitted (weighted log least squares, every case equal weight) on the scored points of
Result 51 (|uv| >= 0.15 tau_R, nu_t/nu >= 20); for classes where the wall length is everywhere below
Lambda M the fit is unbounded and the class is marked '>=' with the largest Lambda that changes l at any
scored point. Also: Lambda_min = the smallest Lambda at which the rule leaves the principle's own wall
length untouched in the parallel flows (exactness margin), computed from the exact stress (1 - eta etc.).

    .venv/bin/python validation/turbmom_region_apriori.py  -> .log alongside
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from scipy.signal import savgol_filter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_unify_invariant as INV  # noqa: E402  (data loaders of Result 51, unchanged)

KAPPA, P, Q, A = 0.401, 0.639, 0.352, 25.2
LOG = []


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


def smooth_profile(p):
    """Result 51's interpolation/smoothing (INV.features), returning the arrays."""
    y, U, uv, k = p["y"], p["U"], p["uv"], p["k"]
    Y = np.linspace(y[0], y[-1], INV.NGRID); dy = Y[1] - Y[0]
    if p["smooth"]:
        Ui, uvi = np.interp(Y, y, U), np.interp(Y, y, uv)
        if p["cls"] == "wall_jet":
            def bm(v):
                out = []
                for a in Y:
                    m = (y >= a * 0.85) & (y <= a * 1.15 + 2e-4)
                    out.append(v[m].mean() if m.any() else np.nan)
                return np.array(out)
            Ui, uvi = bm(U), bm(uv)
            g = np.isfinite(Ui) & np.isfinite(uvi)
            Ui, uvi = np.interp(Y, Y[g], Ui[g]), np.interp(Y, Y[g], uvi[g])
        w = max(7, int(0.04 * INV.NGRID) | 1)
        Ui, uvi = savgol_filter(Ui, w, 3), savgol_filter(uvi, w, 3)
        dUi = np.gradient(Ui, dy)
    else:
        dU = np.gradient(U, y)
        Ui, uvi, dUi = np.interp(Y, y, U), np.interp(Y, y, uv), np.interp(Y, y, dU)
    return Y, Ui, uvi, dUi


def wsize(Y, tau, m, axis, contains_axis):
    """stress-weighted size over mask m: planar, and with the r dr weighting."""
    tR = tau[m].max()
    Wp = np.trapezoid(tau[m], Y[m]) / tR
    if axis is None:
        return Wp, Wp
    r = np.abs(Y - axis)
    # integrate over one side of the axis only (the mirrored profile carries both sides)
    side = m & ((Y >= axis) if (Y[m].mean() >= axis) else (Y <= axis))
    I = abs(np.trapezoid(tau[side] * r[side], Y[side])) / tR
    rr = r[side]
    if contains_axis:
        return Wp, np.sqrt(2.0 * I)
    return Wp, 2.0 * I / (rr.min() + rr.max())


def analyse(p):
    Y, Ui, uvi, dUi = smooth_profile(p)
    nu = p["nu"] if p["nu"] is not None else 0.0
    tau = np.abs(uvi)
    tmax = tau.max()
    a, b = Y[0], Y[-1]
    if p["ends"][0] == "free":
        a = min(INV._crossings(Y, tau, INV.EDGE_FRAC * tmax))
    if p["ends"][1] == "free":
        b = max(INV._crossings(Y, tau, INV.EDGE_FRAC * tmax))
    inside = (Y >= a) & (Y <= b)
    Wf = b - a
    zs = [z for z in INV._crossings(Y, uvi, 0.0) if a + 0.01 * Wf < z < b - 0.01 * Wf]
    bounds = [a] + zs + [b]
    ttot = np.abs(uvi + (nu * dUi * np.sign(-uvi) * -1 if nu else 0.0))  # |uv| + nu|dU/dy| with signs aligned
    ttot = tau + nu * np.abs(dUi)
    # turbulent region size (axisymmetric: one side of the axis, the disc)
    ax = p["axis"]
    if ax is None:
        Wt = np.trapezoid(ttot[inside], Y[inside]) / ttot[inside].max()
        if p["ends"] == ("free", "free") or p["cls"] in ("channel", "couette"):
            pass
    else:
        half = inside & (Y >= ax)
        Wt = wsize(Y, ttot, half, ax, True)[1]
    Wtp = np.trapezoid(ttot[inside], Y[inside]) / ttot[inside].max()     # planar weighting everywhere
    tRt = ttot[inside].max()
    lm = np.sqrt(tau) / np.abs(dUi)
    nut = tau / np.abs(dUi)
    rows = []
    for r0, r1 in zip(bounds[:-1], bounds[1:]):
        m = (Y >= r0) & (Y <= r1)
        if m.sum() < 10:
            continue
        tR = tau[m].max()
        contains_axis = ax is not None and (r0 <= ax + 1e-9 * Wf or r1 >= ax - 1e-9 * Wf) and \
            (abs(r0 - ax) < 1e-6 * Wf or abs(r1 - ax) < 1e-6 * Wf or (r0 < ax < r1))
        Ws, Wsa = wsize(Y, ttot, m, ax, contains_axis)
        # owning wall: a wall end of this stress region
        wall_lo = p["ends"][0] == "wall" and abs(r0 - Y[0]) < 1e-9 * Wf
        wall_hi = p["ends"][1] == "wall" and abs(r1 - Y[-1]) < 1e-9 * Wf
        if p["cls"] == "couette":                 # one stress region, split at mid-gap (principle)
            wall_lo = wall_hi = True
        sel = m & (tau >= INV.MASK_TAU * tR) & np.isfinite(lm) & (np.abs(dUi) > 0)
        if p["nu"] is not None:
            sel &= nut / p["nu"] >= INV.MASK_RT
        for j in np.where(sel)[0]:
            yy = Y[j]
            dlo, dhi = yy - Y[0], Y[-1] - yy
            cand = []
            if wall_lo:
                cand.append((dlo, 0))
            if wall_hi:
                cand.append((dhi, -1))
            if cand:
                if p["cls"] == "couette":
                    dw, iw = min(cand)
                else:
                    dw, iw = cand[0]
                tw = ttot[iw]
                th = ttot[j] / tw
                D = 1 - np.exp(-dw * np.sqrt(tw) / nu * np.sqrt(th) / A) if nu else 1.0
                cv = (abs(yy - ax) / abs(Y[iw] - ax)) ** Q if ax is not None else 1.0
                lw = KAPPA * D * dw * th ** P * cv
            else:
                lw = np.inf
            rows.append(dict(lm=lm[j], lw=lw, Ws=Ws, Wsa=Wsa, Wt=Wt, Wtp=Wtp, Wf=Wf, y=yy, d=dw if cand else np.nan,
                             nut=nut[j], nutw=lw**2 * abs(dUi[j]), uR=np.sqrt(tRt)))
    return rows, dict(a=a, b=b, Wf=Wf)


def fit_lambda(R, key):
    """weighted log LSQ for Lambda in l = min(l_w, Lambda M); R: list of (rows, weight-per-case)."""
    lam_grid = np.geomspace(0.02, 3.0, 1500)
    best, val = None, None
    lm = np.concatenate([[r["lm"] for r in rows] for rows in R])
    lw = np.concatenate([[r["lw"] for r in rows] for rows in R])
    M = np.concatenate([[r[key] for r in rows] for rows in R])
    w = np.concatenate([np.full(len(rows), 1.0 / (len(R) * max(len(rows), 1))) for rows in R])
    errs = []
    for L in lam_grid:
        e = np.log(np.minimum(lw, L * M) / lm)
        errs.append(np.sum(w * e**2))
    errs = np.array(errs)
    i = int(np.argmin(errs))
    # bound: the largest Lambda that changes l at any point
    bites = np.max(lw / M) if np.all(np.isfinite(lw)) else np.inf
    unbounded = i == len(lam_grid) - 1 or lam_grid[i] >= 0.98 * bites
    rms = float(np.sqrt(errs[i] / w.sum()))
    e = np.log(np.minimum(lw, lam_grid[i] * M) / lm)
    bias = float(np.sum(w * e) / w.sum())
    # free-region plateau: median l_m / M where the wall length does not bind
    free = lw > 2 * lm
    med = float(np.median(lm[free] / M[free])) if free.any() else np.nan
    return lam_grid[i], unbounded, bites, rms, bias, med


def exact_margin():
    """Smallest Lambda for which min(l_w, Lambda M) = l_w in the parallel flows (D = 1, exact stress)."""
    eta = np.linspace(1e-6, 1 - 1e-6, 200001)
    out = {}
    lw = KAPPA * eta * (1 - eta) ** P                           # channel / open channel half, tau = 1 - eta
    Ws = 0.5; Wt_ch = 1.0
    out["channel (half h)"] = (lw.max() / Ws, lw.max() / Wt_ch, lw.max() / 0.5, lw.max() / 2.0)
    out["open channel (depth h)"] = (lw.max() / Ws, lw.max() / 0.5, lw.max() / 0.5, lw.max() / 1.0)
    lwp = KAPPA * eta * (1 - eta) ** (P + Q)                    # pipe, tau = r/R, (r/R)^q
    r = 1 - eta
    Wsa = np.sqrt(2 * np.trapezoid(r * r, r[::-1] * 0 + r) * 0 + 2.0 / 3.0)   # sqrt(2 int r^2 dr) = sqrt(2/3)
    out["pipe (radius R)"] = (lwp.max() / 0.5, lwp.max() / Wsa, lwp.max() / Wsa, lwp.max() / 2.0)
    lwc = KAPPA * np.minimum(eta, 1 - eta) * 2                  # Couette, gap 2h in units of h: eta in [0,1] of the gap
    out["Couette (gap 2h)"] = (lwc.max() / 2.0, lwc.max() / 2.0, lwc.max() / 2.0, lwc.max() / 2.0)
    return out


def nut_form(by, profs):
    """eddy-viscosity form: nu_t = min(l_w^2 |dU/dy|, Lambda M sqrt(tau_R)), tau_R = peak |tau| of the
    turbulent region (zero-stress surfaces interior). Plateau = median nu_t/(sqrt(tau_R) M) over the scored
    points where the wall branch exceeds the measured nu_t by 2x (or has no wall)."""
    emit()
    emit("EDDY-VISCOSITY FORM: nu_t = min(l_w^2|dU/dy|, Lambda M sqrt(tau_R)); tau_R = peak |tau| of the TURBULENT region")
    emit("  M = Wt (turbulent-region stress-weighted size; r dr weighting = equivalent-disc radius in axisymmetric flows)")
    emit("  M = Wtp (the same with planar weighting along a diameter in axisymmetric flows)")
    emit("  M = Ws, Wsa (stress region, planar / r dr), Wf (front-to-front width): as in the l-form table")
    emit("  plateau = median nu_t/(sqrt(tau_R) M) where nu_t,w > 2 nu_t (region-limited points); n = number of such points")
    out = {}
    for key in ("Wt", "Wtp", "Ws", "Wsa", "Wf"):
        line = f"  {key:4s}"
        for c, R in by.items():
            v = [r["nut"] / (r["uR"] * r[key]) for rows in R for r in rows if r["nutw"] > 2 * r["nut"]]
            # per-case medians, then the class mean (every case equal weight)
            meds = []
            for rows in R:
                vv = [r["nut"] / (r["uR"] * r[key]) for r in rows if r["nutw"] > 2 * r["nut"]]
                if vv:
                    meds.append(np.median(vv))
            out[(c, key)] = float(np.mean(meds)) if meds else np.nan
            line += f"  {c} {out[(c, key)]:.3f} (n {len(v)})"
        emit(line)
    for key in ("Wt", "Wtp", "Ws", "Wsa", "Wf"):
        fs = {c: out[(c, key)] for c in ("plane_jet", "round_jet", "mixing_layer", "plane_wake", "bl_zpg", "bl_apg")}
        emit(f"  {key}: max/min over plane jet, round jet, mixing layer, wake (W&M), ZPG, APG = "
             f"{max(fs.values())/min(fs.values()):.2f}")
        z = out[("bl_zpg", key)]
        for c, S in (("plane_jet", 0.105), ("round_jet", 0.094), ("mixing_layer", 0.069), ("plane_wake", 0.085),
                     ("wake_MRE_unforced", 0.060), ("wake_MRE_forced", 0.105)):
            emit(f"     with Lambda = ZPG plateau {z:.3f}: {c:18s} needs {out[(c, key)]:.3f} -> S ~ {S:.3f} x "
                 f"({z:.3f}/{out[(c, key)]:.3f})^2 = {S*(z/out[(c, key)])**2:.3f}")
    # exactness margins (exact stress, D = 1): nu_t,w = l_w sqrt(tau) in equilibrium
    emit("  EXACTNESS MARGIN, nu_t form (smallest Lambda leaving the principle untouched; exact stress, D = 1):")
    eta = np.linspace(1e-6, 1 - 1e-6, 400001)
    ch = (KAPPA * eta * (1 - eta) ** (P + 0.5)).max()
    pp = (KAPPA * eta * (1 - eta) ** (P + Q + 0.5)).max()
    emit(f"    channel / open channel (free surface mirrored), Wt = h: {ch:.4f}")
    emit(f"    pipe, Wt = sqrt(2/3) R (r dr) : {pp/np.sqrt(2/3):.4f};  Wtp = R: {pp:.4f}")
    emit(f"    Couette, Wt = gap 2h, l_w = kappa min(y, 2h - y): {KAPPA*1.0/2.0:.4f}")
    # KKH-type Couette-Poiseuille: linear stress tau = 1 - y/y0 (y0 zero-stress height, gap 1), moving-wall
    # stress tau_m = |1 - 1/y0| (in fixed-wall units); principle: each region owned by its wall
    for y0, lab in ((0.79, "CP1-like y0 0.79"), (0.88, "CP2-like y0 0.88"), (0.97, "CP3-like y0 0.97")):
        y = np.linspace(1e-6, 1 - 1e-6, 200001); t = np.abs(1 - y / y0)
        tm = abs(1 - 1 / y0)
        fix = y < y0
        lw = np.where(fix, KAPPA * y * t ** P, KAPPA * (1 - y) * (t / tm) ** P)
        nw = lw * np.sqrt(t)
        Wt = np.trapezoid(t, y) / t.max()
        emit(f"    {lab}: Wt = {Wt:.3f}, margin {nw.max()/Wt:.4f}")
    return out


def main():
    loaders = [INV.load_channel, INV.load_open_channel, INV.load_pipe, INV.load_couette, INV.load_bl, INV.load_apg,
               INV.load_wall_jet, INV.load_plane_jet, INV.load_round_jet, INV.load_mixing_layer]
    profs = [p for L in loaders for p in L()]
    for S, lab in ((0.085, "Weygandt & Mehta (S 0.085)"), (0.060, "MRE unforced (S 0.060)"),
                   (0.105, "MRE weakly forced (S 0.105)")):
        w = INV.load_wake(S, lab)[0]
        w["cls"] = {0.085: "plane_wake", 0.060: "wake_MRE_unforced", 0.105: "wake_MRE_forced"}[S]
        profs.append(w)
    by = {}
    meta = {}
    for p in profs:
        rows, mt = analyse(p)
        by.setdefault(p["cls"], []).append(rows)
        meta[(p["cls"], p["case"])] = (mt, rows)
    emit("A-PRIORI CHECK (data only): l = min(l_w, Lambda M); Lambda fitted per class; rms = exp(RMS log err)-1")
    emit("keys: Ws stress-region W_tau (planar), Wsa same with r dr weighting, Wt turbulent-region stress-weighted size,")
    emit("      Wf front-to-front (wall-to-front) width.  '>=' : the wall length binds everywhere (Lambda unbounded)")
    emit("      plateau = median l_m/M where l_w > 2 l_m (the region-limited points)")
    emit()
    keys = ("Ws", "Wsa", "Wt", "Wf")
    res = {}
    emit(f"{'class':20s} " + " ".join(f"{k+': Lam  rms  bias plateau':>31s}" for k in keys))
    for c, R in by.items():
        line = f"{c:20s} "
        for k in keys:
            L, unb, bites, rms, bias, med = fit_lambda(R, k)
            res[(c, k)] = (L, unb, med)
            tag = f">={min(bites, 9.99):.3f}" if unb else f"{L:6.3f}"
            line += f"   {tag:>7s} {100*(np.exp(rms)-1):4.0f}% {100*bias:+4.0f}% {med:7.3f}"
        emit(line)
    emit()
    emit("EXACTNESS MARGIN (parallel flows, exact stress, D = 1): smallest Lambda with min(l_w, Lambda M) = l_w")
    emit("  columns: M = Ws, Wsa, Wt (turbulent region, |tau| over the whole channel), Wf")
    for k, v in exact_margin().items():
        emit(f"  {k:24s} " + "  ".join(f"{x:.3f}" for x in v))

    # free-shear and BL plateaus side by side: the collapse question
    emit()
    emit("PLATEAU l_m/M of the region-limited points (the constant the rule must share), by class:")
    cls_show = ["bl_zpg", "bl_apg", "plane_jet", "round_jet", "mixing_layer", "plane_wake", "wake_MRE_unforced",
                "wake_MRE_forced", "wall_jet"]
    for k in keys:
        vals = {c: res[(c, k)][2] for c in cls_show if (c, k) in res}
        emit(f"  {k:4s} " + "  ".join(f"{c} {v:.3f}" for c, v in vals.items()))
        fs = [vals[c] for c in ("plane_jet", "round_jet", "mixing_layer", "plane_wake")]
        emit(f"       spread over plane jet / round jet / mixing layer / wake (W&M): max/min = {max(fs)/min(fs):.2f};"
             f"  ZPG / mean(free) = {vals['bl_zpg']/np.exp(np.mean(np.log(fs))):.2f}")
    # wake / jet ratio implied (S ~ Lambda^2 at fixed shape): with one Lambda, S_wake/S_jet predicted
    emit()
    emit("IMPLIED wake/plane-jet ratio with ONE Lambda (S ~ (l/M)^2 at fixed profile shape):")
    for k in keys:
        pj = res[("plane_jet", k)][2]
        for c, S in (("plane_wake", 0.085), ("wake_MRE_unforced", 0.060), ("wake_MRE_forced", 0.105)):
            wv = res[(c, k)][2]
            emit(f"  {k:4s} {c:18s}: wake needs l/M = {wv:.3f}, jet {pj:.3f} -> with the jet's Lambda the wake runs at"
                 f" S = {S*(pj/wv)**2:.3f}; wake/jet (jet 0.105) = {S*(pj/wv)**2/0.105:.2f}")
    emit("  round/plane jet implied: " + "  ".join(
        f"{k} {0.094*(res[('plane_jet', k)][2]/res[('round_jet', k)][2])**2/0.105:.2f}" for k in keys)
        + "   (round jet S 0.094 measured, plane 0.105)")

    # boundary layers: region size relative to delta99, and the APG runaway check
    emit()
    emit("BOUNDARY LAYERS: region sizes / delta99 (delta99 from the profile), and l/(kappa y) at eta 0.3/0.5/0.7")
    emit("  data vs the rule with Lambda = the ZPG fit (each M)")
    LZ = {k: res[("bl_zpg", k)][0] for k in keys}
    for (c, case), (mt, rows) in meta.items():
        if c not in ("bl_zpg", "bl_apg"):
            continue
        p = [q for q in profs if q["cls"] == c and q["case"] == case][0]
        U = p["U"]; y = p["y"]
        d99 = float(y[np.argmax(U >= 0.99 * U.max())])
        r0 = rows[0]
        ys = np.array([r["y"] for r in rows]); lm = np.array([r["lm"] for r in rows]); lw = np.array([r["lw"] for r in rows])
        s = f"  {c:6s} {case:34s} d99 {d99:9.4g}  Ws/d {r0['Ws']/d99:.3f} Wt/d {r0['Wt']/d99:.3f} Wf/d {r0['Wf']/d99:.3f}  l/(ky):"
        for e in (0.3, 0.5, 0.7):
            yy = e * d99
            if ys.min() <= yy <= ys.max():
                dat = np.interp(yy, ys, lm) / (KAPPA * yy)
                mod = [min(np.interp(yy, ys, lw), LZ[k] * r0[k]) / (KAPPA * yy) for k in ("Ws", "Wt")]
                s += f"  {e}: {dat:.2f} (Ws {mod[0]:.2f}, Wt {mod[1]:.2f}, l_w {np.interp(yy, ys, lw)/(KAPPA*yy):.2f})"
        emit(s)
    nut_form(by, profs)
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")


if __name__ == "__main__":
    main()
