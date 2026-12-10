"""Result 79: temporal plane jets vs plane wakes. Is the wake/jet L_nu factor spatial development (a) or history (b)?

Rule committed in reports/turbmom_results/R79.md (e73dc80) before the jets were digitised.
L_nu/width = median of nu_t/sqrt(k) over -uv >= 0.15 max, over the mean half-width (R64 jet_metrics/wake_metrics, M).
B = int uv / int v'^2 and phi = int v'^2 / int k over the same core (R66 coeffs, B_int and v2k_int).
Decisive: temporal plane jet within 15% of 0.189 -> (a); within 15% of 0.116 -> (b); else undecided.
Two resolutions: n 400 and 800 on the similarity coordinate.

    python3 validation/turbmom_r79_temporal_jet.py   -> .log and .json alongside
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r66_vprime as R66  # noqa: E402
import turbmom_round_wake_budget as R64  # noqa: E402

D = ROOT / "data"
LOG, OUT = [], {}
TOL = 0.15
PW_REF, PJ_REF = 0.189, 0.116
LN2 = np.log(2.0)
trap = R64.trap


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


def pchip(x, y, z):
    o = np.argsort(x)
    return PchipInterpolator(np.asarray(x)[o], np.asarray(y)[o], extrapolate=True)(z)


def gauss_quartic(eta, c):
    """f = exp(-(ln2 - c) eta^2 - c eta^4): f(0)=1, f(1)=1/2 by construction."""
    return np.exp(-(LN2 - c) * eta ** 2 - c * eta ** 4)


def mom_S(eta, f, uv, top=2.0):
    """Least-squares S in -uv/u_c^2 = S eta f (temporal-flow momentum balance)."""
    m = eta <= top
    g = eta[m] * f[m]
    return float(np.dot(g, uv[m]) / np.dot(g, g))


def state(eta, U, dU, uv, k, v2=None, geom="plane", wake=False, S=None):
    if wake:
        mt = R64.wake_metrics(eta, U, dU, uv, k, S, geom)
    else:
        mt = R64.jet_metrics(eta, U, dU, uv, k, 0.1, geom)       # Lp enters only eps/hats, not M
    d = dict(Lnu=mt["M"], k_pk=float(k.max()), k_ax_over_pk=float(k[0] / k.max()), uv_pk=float(uv.max()),
             eta_uv_pk=float(eta[np.argmax(uv)]),
             k_half=float(eta[np.where(k >= 0.5 * k.max())[0].max()]))
    if v2 is not None:
        c = R66.coeffs(eta, uv, k, v2, 1.0)
        d.update(B=c["B_int"], phi=c["v2k_int"])
    else:
        d.update(B=float("nan"), phi=float("nan"))
    return d


# --------------------------------------------------------------------------------------------- data
def vrh_load():
    rows = [l.strip().split(",") for l in open(D / "plane_jet_temporal" / "vrh2014_fig4.csv")
            if l[0] != "#" and not l.startswith("panel")]
    p = {}
    for a, x, v in rows:
        p.setdefault(a, []).append((float(x), float(v)))
    return {k: np.array(v) for k, v in p.items()}


def vrh(n, umode="fit"):
    p = vrh_load()
    eta = np.linspace(0, 2.5, n)
    b = p["b"]
    sel = b[:, 0] <= 1.8
    res = minimize_scalar(lambda c: np.sum((gauss_quartic(b[sel, 0], c) - b[sel, 1]) ** 2), bounds=(-0.3, 0.3),
                          method="bounded")
    cfit = float(res.x)
    if umode == "fit":
        U = gauss_quartic(eta, cfit)
        dU = -(2 * (LN2 - cfit) * eta + 4 * cfit * eta ** 3) * U
    else:                                                     # smoothed digitised points, PCHIP
        x = np.r_[0.0, b[:, 0]]
        y = np.r_[1.0, np.minimum.accumulate(b[:, 1])]
        U = np.clip(pchip(x, y, eta), 0, None)
        dU = np.gradient(U, eta)
    uv = np.clip(pchip(np.r_[0.0, p["c"][:, 0]], np.r_[0.0, p["c"][:, 1]], eta), 0, None)
    k = np.clip(pchip(np.r_[0.0, p["e"][:, 0]], np.r_[p["e"][0, 1], p["e"][:, 1]], eta), 0, None) ** 2
    return eta, U, dU, uv, k, cfit, p["a"]


def cim(n):
    a = np.loadtxt(D / "plane_jet_temporal" / "cimarelli2021_fig4.csv", delimiter=",", comments="#", skiprows=0,
                   dtype=str)
    a = np.array([[float(v) for v in r] for r in a[1:]])
    z, U, u, v, w, ph = a.T
    Uc = U[0]
    b = float(np.interp(0.5, (U / Uc)[::-1], z[::-1]))
    eta = np.linspace(0, 300 / b, n)
    Ui = np.clip(pchip(z / b, U / Uc, eta), 0, None)
    dU = np.gradient(Ui, eta)
    uv = np.clip(pchip(z / b, ph / Uc ** 2, eta), 0, None)
    k = 0.5 * sum(np.clip(pchip(z / b, (q / Uc) ** 2, eta), 0, None) for q in (u, v, w))
    v2 = np.clip(pchip(z / b, (v / Uc) ** 2, eta), 0, None)
    f2 = np.loadtxt(D / "plane_jet_temporal" / "cimarelli2021_fig2.csv", delimiter=",", comments=("#", "t"))
    t, iu2, h2 = f2.T
    ch = np.polyfit(t, h2, 1)[0]
    i = int(np.argmin(abs(t - 120)))
    S_fig2 = ch / (2 * np.sqrt(h2[i]) / np.sqrt(iu2[i]))          # (dh/dt)/U_cl at t = 120
    return eta, Ui, dU, uv, k, v2, dict(b_star=b, Uc_star=float(Uc), S_fig2=float(S_fig2))


def mre(n, case, S):
    d = np.genfromtxt(D / "plane_wake_moser1998" / "fig5_normal_stresses.csv", delimiter=",", dtype=None,
                      encoding=None, skip_header=2)
    eta = np.linspace(0, 3.0, n)                                # y/b_MRE <= 1.5 -> eta <= 3 (half-width units)
    comp = {}
    for c in ("u2", "v2", "w2"):
        r = np.array([(float(x[2]), float(x[3])) for x in d if x[0] == c and x[1] == case])
        comp[c] = np.clip(pchip(2 * r[:, 0], r[:, 1], eta), 1e-6, None)
    k = 0.5 * (comp["u2"] + comp["v2"] + comp["w2"])
    f = np.exp(-LN2 * eta ** 2)
    df = -2 * LN2 * eta * f
    uv = S * eta * f
    return eta, f, df, uv, k, comp["v2"]


def run(n):
    R = {}
    # temporal plane jet A: vRH 2014
    for um in ("fit", "pchip"):
        eta, U, dU, uv, k, cfit, a = vrh(n, um)
        d = state(eta, U, dU, uv, k)
        d["S_mom"] = mom_S(eta, U, uv)
        d["c_quartic"] = cfit
        # momentum-consistent uv (exact temporal identity) at the fitted S
        d2 = state(eta, U, dU, d["S_mom"] * eta * U, k)
        d["Lnu_mom_uv"] = d2["Lnu"]
        cb = np.polyfit(a[(a[:, 0] >= 150), 0], a[(a[:, 0] >= 150), 1], 1)[0]
        I = 2 * trap(U, eta)                                    # int f d eta, both sides
        d["b2_slope"] = float(cb)
        d["S_b2_Q2q0"] = float(cb * I / 4)                      # if int u dy = 2 q0 (Re = 2 q0/nu)
        d["S_b2_Qq0"] = float(cb * I / 2)                       # if int u dy = q0
        # committed fallback: uv from the momentum balance with S read from b(t), both flux readings
        d["Lnu_b2_Q2q0"] = state(eta, U, dU, d["S_b2_Q2q0"] * eta * U, k)["Lnu"]
        d["Lnu_b2_Qq0"] = state(eta, U, dU, d["S_b2_Qq0"] * eta * U, k)["Lnu"]
        R[f"temporal jet vRH2014 (U {um})"] = d
    # temporal plane jet B: Cimarelli et al. 2021
    eta, U, dU, uv, k, v2, extra = cim(n)
    d = state(eta, U, dU, uv, k, v2)
    d["S_mom"] = mom_S(eta, U, uv)
    d.update(extra)
    d2 = state(eta, U, dU, d["S_mom"] * eta * U, k, v2)
    d["Lnu_mom_uv"] = d2["Lnu"]
    R["temporal jet Cimarelli2021"] = d
    # plane wakes (MRE fig. 5 profiles; uv from the momentum balance at each case's S)
    for case, S, nm in (("unf", 0.060, "plane wake MRE unforced (temporal)"),
                        ("wf", 0.105, "plane wake MRE weakly forced (temporal)"),
                        ("wm", 0.085, "plane wake W&M (spatial)")):
        eta, f, df, uv, k, v2 = mre(n, case, S)
        d = state(eta, f, df, uv, k, v2, wake=True, S=S)
        d["S_mom"] = S
        R[nm] = d
    # repo plane-wake row (R64 shape A) for reference
    eta = np.linspace(0, 4.0, 2 * n + 1)
    kpk = float(np.mean([0.5 * (r[1] + r[2] + r[3]) for r in
                         np.loadtxt(D / "plane_wake_weygandt_mehta1989" / "stations_turb.dat") if r[0] > 400]))
    f, df, uv, k = R64.plane_wake(0.085, eta, kpk, "A")
    d = state(eta, f, df, uv, k, wake=True, S=0.085)
    d["S_mom"] = 0.085
    R["plane wake repo (R64 shape A)"] = d
    # spatial plane jet: Gutmark & Wygnanski (SHL31)
    e, U, dU, uv, k, v2 = R66.plane_jet(n)
    d = state(e, U, dU, uv, k, v2)
    d["S_mom"] = float("nan")
    R["spatial jet G&W (SHL31)"] = d
    return R


def overlay_check():
    """G&W symbols in vRH fig. 4e against our SHL31 sqrt(k)."""
    rows = [l.strip().split(",") for l in open(D / "plane_jet_temporal" / "vrh2014_fig4_overlays.csv")
            if l[0] != "#" and not l.startswith("panel")]
    e, U, dU, uv, k = R64.plane_jet_profiles()
    out = []
    for p, s, x, v in rows:
        if s == "GW" and p == "e":
            out.append((float(x), float(v), float(np.interp(float(x), e, np.sqrt(k)))))
    dsp = [(float(x), float(v)) for p, s, x, v in rows if s == "dSP" and p == "e"]
    return out, dsp


def main():
    emit("Result 79: temporal plane jets vs plane wakes (rule committed in R79.md, e73dc80)")
    Rs = {n: run(n) for n in (400, 800)}
    hi, lo = Rs[800], Rs[400]
    worst, worst_all = 0.0, 0.0
    for nm in hi:
        for kk in ("Lnu", "B", "phi", "k_pk", "uv_pk", "Lnu_mom_uv", "Lnu_b2_Q2q0"):
            if kk in hi[nm] and np.isfinite(hi[nm][kk]):
                r = abs(hi[nm][kk] / lo[nm][kk] - 1)
                worst_all = max(worst_all, r)
                if "pchip" not in nm:
                    worst = max(worst, r)
    emit(f"Resolution: n 400 vs 800, worst relative change {worst:.2%} (limit 2%): "
         f"{'CONVERGED' if worst < 0.02 else 'NOT CONVERGED'}; including the PCHIP-U sensitivity rows "
         f"(np.gradient of digitised U): {worst_all:.2%}")
    emit("\n== Digitisation check: G&W symbols in vRH fig. 4e vs our SHL31 sqrt(k)/U_c ==")
    ov, dsp = overlay_check()
    for x, v, ours in ov:
        emit(f"  y/b {x:4.2f}  vRH-overlay {v:.3f}  SHL31 {ours:.3f}  diff {v / ours - 1:+.1%}")
    kdiff = max(abs((v / o) ** 2 - 1) for x, v, o in ov if x <= 1.5)
    emit(f"  worst k difference (y/b <= 1.5): {kdiff:.1%} (limit 15%): {'PASS' if kdiff < TOL else 'FAIL'}")
    emit("  da Silva & Pereira 2008 temporal DNS symbols, sqrt(k)/U_c: "
         + ", ".join(f"{x:.2f}:{v:.3f}" for x, v in dsp))

    emit("\n== State table (n 800). L_nu/width = median nu_t/sqrt(k) over -uv >= 0.15 max, / mean half-width ==")
    emit(f"{'flow':42s} {'L_nu/w':>7s} {'S':>6s} {'uv_pk':>6s} {'k_pk':>6s} {'k0/kpk':>6s} {'k_half':>6s} "
         f"{'B':>6s} {'phi':>6s}")
    for nm, d in hi.items():
        emit(f"{nm:42s} {d['Lnu']:7.3f} {d['S_mom']:6.3f} {d['uv_pk']:6.4f} {d['k_pk']:6.4f} "
             f"{d['k_ax_over_pk']:6.3f} {d['k_half']:6.3f} {d['B']:6.3f} {d['phi']:6.3f}")
    emit("(S: temporal (1/u_c) db/dt from the least-squares fit of -uv/u_c^2 = S eta f; wakes: the case's S)")

    emit("\n== Momentum checks for the temporal jets ==")
    for nm in ("temporal jet vRH2014 (U fit)", "temporal jet vRH2014 (U pchip)", "temporal jet Cimarelli2021"):
        d = hi[nm]
        emit(f"{nm}: S_mom {d['S_mom']:.4f}; L_nu with uv = S_mom eta f: {d['Lnu_mom_uv']:.3f} "
             f"(digitised uv: {d['Lnu']:.3f}, diff {d['Lnu_mom_uv'] / d['Lnu'] - 1:+.1%})")
    d = hi["temporal jet vRH2014 (U fit)"]
    emit(f"vRH: quartic-Gaussian U fit c = {d['c_quartic']:+.4f}; b^2 slope (t/t* >= 150) {d['b2_slope']:.4f} b0^2/t*; "
         f"S from b(t) = {d['S_b2_Q2q0']:.4f} if int u dy = 2 q0, {d['S_b2_Qq0']:.4f} if int u dy = q0")
    peak_ok = abs(d["S_b2_Q2q0"] / d["S_mom"] - 1)
    emit(f"  digitised-uv S vs b(t) S (2 q0 reading): {peak_ok:+.1%}")
    emit(f"  committed fallback (uv = S_b(t) eta f): L_nu/width {d['Lnu_b2_Q2q0']:.3f} (2 q0 reading), "
         f"{d['Lnu_b2_Qq0']:.3f} (q0 reading)")
    d = hi["temporal jet Cimarelli2021"]
    emit(f"Cimarelli: b* = {d['b_star']:.1f}, U_c* = {d['Uc_star']:.2f}; S from fig. 2 (dh/dt / U_cl, t = 120) "
         f"{d['S_fig2']:.4f}; S_mom {d['S_mom']:.4f} ({d['S_mom'] / d['S_fig2'] - 1:+.1%})")

    emit("\n== Decisive criterion (committed) ==")
    band_a = (PW_REF * (1 - TOL), PW_REF * (1 + TOL))
    band_b = (PJ_REF * (1 - TOL), PJ_REF * (1 + TOL))
    emit(f"(a) band {band_a[0]:.3f}-{band_a[1]:.3f}; (b) band {band_b[0]:.3f}-{band_b[1]:.3f}")
    verdicts = {}
    for nm in ("temporal jet vRH2014 (U fit)", "temporal jet Cimarelli2021"):
        L = hi[nm]["Lnu"]
        v = "(a)" if band_a[0] <= L <= band_a[1] else "(b)" if band_b[0] <= L <= band_b[1] else "undecided"
        verdicts[nm] = v
        emit(f"  {nm}: L_nu/width {L:.3f} = {L / PW_REF:.2f} x plane wake, {L / PJ_REF:.2f} x spatial jet -> {v}")
    vs = set(verdicts.values())
    final = vs.pop() if len(vs) == 1 else "undecided (datasets disagree)"
    emit(f"DECISIVE: {final}")
    sens = hi["temporal jet vRH2014 (U pchip)"]["Lnu"]
    emit(f"  sensitivity: vRH with PCHIP U instead of the fit: {sens:.3f}")
    pw = [hi[k]["Lnu"] for k in hi if k.startswith("plane wake") and "repo" not in k]
    emit(f"Plane-wake scatter (MRE unforced, weakly forced, W&M): {min(pw):.3f}-{max(pw):.3f}, "
         f"{max(pw) / min(pw):.2f}x (threshold 1.3x): {'> 1.3x' if max(pw) / min(pw) > 1.3 else 'within 1.3x'}")
    tj = [hi[k]["Lnu"] for k in ("temporal jet vRH2014 (U fit)", "temporal jet Cimarelli2021")]
    allv = pw + tj
    emit(f"Temporal jets + plane wakes together: {min(allv):.3f}-{max(allv):.3f} ({max(allv) / min(allv):.2f}x); "
         f"spatial jet {hi['spatial jet G&W (SHL31)']['Lnu']:.3f}")

    OUT.update(results={str(n): R for n, R in Rs.items()}, resolution_worst=worst, verdicts=verdicts, decisive=final,
               overlay_k_worst=kdiff)
    out = Path(__file__).with_suffix("")
    out.with_suffix(".log").write_text("\n".join(LOG) + "\n")
    out.with_suffix(".json").write_text(json.dumps(OUT, indent=1, default=float))


if __name__ == "__main__":
    main()
