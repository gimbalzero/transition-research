"""Result 76: the plane wall jet as the bridge between wall-layer and free-shear transport (data-first, a priori).

Rule committed in reports/turbmom_results/R76.md (b0411f6) before this script was run.
Data: data/wall_jet_ercoftac (Eriksson, Karlsson & Persson 1998), stations x/b 40-200 (tables 5-9);
u_tau cross-check against data/wall_jet_gupta2020 (EKP1 rows). Plane-jet references from R66/R71 machinery.

Outer: B_o = int uv/int v'^2, phi_o, a1_o over R_o = {y > y_m, uv >= 0.15 outer peak}; L_nu/W = median nu_t/sqrt(k)
over R_o / (y_1/2 - y_m). Inner: l_meas = sqrt(|uv|)/|dU/dy| vs principle.length(y+, tau) (defaults).
k = (u'^2 + v'^2 + w'^2)/2 with w'^2 = (u'^2+v'^2)/2 (central), bracket w'^2 in [v'^2, u'^2].
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
sys.path.insert(0, str(ROOT / "src"))
import turbmom_r65_cmu_state as R65  # noqa: E402
import turbmom_r66_vprime as R66  # noqa: E402
from turbmom.principle import length  # noqa: E402

LOG, OUT = [], {}
TOL = 0.15
NU = 1.041e-6                       # ERCOFTAC header (same as turbmom_wall_jet_inner.NU)
DWJ = ROOT / "data" / "wall_jet_ercoftac"
STATIONS = (5, 6, 7, 8, 9)          # x/b 40, 70, 100, 150, 200
SELFSIM = (70.0, 100.0, 150.0, 200.0)
trap = R66.trap
WBRACKET = {"central": 0.5, "w2=v2": 0.0, "w2=u2": 1.0}   # w'^2 = v'^2 + f (u'^2 - v'^2)


def emit(s=""):
    print(s)
    LOG.append(s)


def load(i):
    # header parsing as in turbmom_wall_jet_inner.load (that module runs its study on import, so not imported)
    txt = (DWJ / f"table{i}.dat").read_text().splitlines()
    hdr = " ".join(txt[:12])
    get = lambda key: float(hdr.split(key)[1].split("=")[1].split()[0])
    meta = dict(xb=get("x/b"), ut=get("utau"), ymax=get("Ymax") * 1e-3, Um=get("Umax "))
    rows = [list(map(float, l.split())) for l in txt if l.strip() and not l.startswith("#")]
    allU = np.array([r[:2] for r in rows])
    full = np.array([r for r in rows if len(r) == 6])
    allU = allU[np.argsort(allU[:, 0])]
    yf, inv = np.unique(full[:, 0], return_inverse=True)       # duplicate heights averaged
    full = np.column_stack([yf] + [np.bincount(inv, full[:, c]) / np.bincount(inv) for c in range(1, 6)])
    return dict(xb=meta["xb"], ut=meta["ut"], ymax_hdr=meta["ymax"], Um_hdr=meta["Um"],
                yU=allU[:, 0] * 1e-3, U=allU[:, 1],
                y=full[:, 0] * 1e-3, Uf=full[:, 1], u2=full[:, 2] ** 2, v2=full[:, 4] ** 2, uv=full[:, 5])


def dudy(yU, U, yq, w):
    """Local quadratic least squares of U in ln y over |ln y - ln yq| <= w; returns dU/dy at yq."""
    L = np.log(yU)
    out = np.empty_like(yq)
    for j, yy in enumerate(yq):
        m = np.abs(L - np.log(yy)) <= w
        ww = w
        while m.sum() < 5:
            ww *= 1.3
            m = np.abs(L - np.log(yy)) <= ww
        c = np.polyfit(L[m] - np.log(yy), U[m], 2)
        out[j] = c[1] / yy
    return out


def station(d, w, n, wb="central", ym_mode="pchip"):
    y, uv, u2, v2 = d["y"], d["uv"], d["u2"], d["v2"]
    S = dudy(d["yU"], d["U"], y, w)
    # y_m, U_m, y_1/2 from the PCHIP of all U points (duplicates averaged)
    yu, inv = np.unique(d["yU"], return_inverse=True)
    Uu = np.bincount(inv, d["U"]) / np.bincount(inv)
    P = PchipInterpolator(yu, Uu)
    yy = np.linspace(yu[0], yu[-1], 20001)
    Uy = P(yy)
    im = int(np.argmax(Uy))
    ym, Um = float(yy[im]), float(Uy[im])
    if ym_mode == "fit":
        # Amendment 1: y_m = downward zero of the fitted dU/dy (same local fit as everywhere), the crossing with the
        # largest U, searched where U >= 0.9 U_m (the PCHIP argmax is ill-conditioned on the flat maximum)
        band = np.where(Uy >= 0.9 * Um)[0]
        g = np.geomspace(yy[band[0]], yy[band[-1]], 400)
        Sg = dudy(d["yU"], d["U"], g, w)
        cr = [float(np.interp(0.0, [Sg[j + 1], Sg[j]], [g[j + 1], g[j]])) for j in range(len(g) - 1)
              if Sg[j] > 0 >= Sg[j + 1]]
        if cr:
            ym = max(cr, key=lambda c: float(P(c)))
            im = int(np.argmin(np.abs(yy - ym)))
            Um = float(P(ym))
    jo = im + int(np.argmax(Uy[im:] <= 0.5 * Um))
    yh = float(np.interp(0.5 * Um, [Uy[jo], Uy[jo - 1]], [yy[jo], yy[jo - 1]]))
    W = yh - ym
    ut = d["ut"]
    tau_tot = -uv + NU * S                       # kinematic total stress
    below = y < ym
    sg = np.sign(tau_tot)
    jz = [j for j in range(1, len(y)) if below[j] and sg[j] != sg[j - 1] and y[j] > 30 * NU / ut]
    y0 = float(np.interp(0.0, [tau_tot[jz[0]], tau_tot[jz[0] - 1]], [y[jz[0]], y[jz[0] - 1]])) if jz else np.nan
    f = WBRACKET[wb]
    w2 = v2 + f * (u2 - v2)
    k = 0.5 * (u2 + v2 + w2)
    # ---- outer region: resample on n points with PCHIP over [y_m, y_last]
    o = y > ym
    yo = y[o]
    ug = lambda g: PchipInterpolator(yo, g[o])
    yr = np.linspace(ym + 1e-9, yo[-1], n)
    yr = yr[yr >= yo[0]]
    uvr, v2r, kr, Sr = ug(uv)(yr), ug(v2)(yr), ug(k)(yr), ug(S)(yr)
    Ro = uvr >= 0.15 * uvr.max()
    I = lambda g: trap(np.where(Ro, g, 0.0), yr)
    nut = uvr / np.maximum(-Sr, 1e-12)
    okn = Ro & (Sr < 0)
    Lnu = float(np.median((nut / np.sqrt(kr))[okn]))
    ipk = int(np.argmax(uvr))
    outer = dict(B_int=I(uvr) / I(v2r), phi_int=I(v2r) / I(kr), a1_int=I(uvr) / I(kr), B_pk=uvr[ipk] / v2r[ipk],
                 Lnu_W=Lnu / W, Lnu_yh=Lnu / yh, y_uvpk_ym=float(yr[ipk] / ym))
    # ---- inner: pointwise on measured points
    yp = y * ut / NU
    tau_hat = np.abs(tau_tot) / ut**2
    lp_pred = length(yp, tau_hat)
    lp_meas = np.sqrt(np.abs(uv)) / np.maximum(np.abs(S), 1e-12) * ut / NU
    r = lp_pred / lp_meas
    inn = (yp >= 30) & (y <= 0.5 * ym)
    err = r[inn] - 1
    # switch: lowest y (y+ >= 30, y < y_m) above which every point up to y_m departs by > 15%
    cand = (yp >= 30) & (y < ym)
    idx = np.where(cand)[0]
    dep = np.abs(r[idx] - 1) > TOL
    ys = np.nan
    for kk in range(len(idx)):
        if dep[kk:].all():
            ys = float(y[idx[kk]])
            break
    # down-gradient B profile: -uv sign(dU/dy)/v'^2
    Bdg = -uv * np.sign(S) / v2
    lp_noF = lp_pred / np.maximum(tau_hat, 1e-12) ** 0.639       # kappa y D only (stress factor removed)
    prof = dict(y_ym=(y / ym).tolist(), l_ratio_noF=(lp_noF / lp_meas).tolist(), yplus=yp.tolist(), B_dg=Bdg.tolist(), a1=(np.abs(uv) / k).tolist(),
                phi=(v2 / k).tolist(), l_ratio=r.tolist(), tau_hat=tau_hat.tolist(),
                Lnu_W=(np.abs(uv) / np.maximum(np.abs(S), 1e-12) / np.sqrt(k) / W).tolist())
    return dict(xb=d["xb"], ym=ym, ym_hdr=d["ymax_hdr"], yh=yh, W=W, Um=Um, y0_ym=y0 / ym, ys_ym=ys / ym,
                n_inner=int(inn.sum()), inner_med=float(np.median(np.abs(err))) if inn.any() else np.nan,
                inner_medsigned=float(np.median(err)) if inn.any() else np.nan,
                inner_max=float(np.max(np.abs(err))) if inn.any() else np.nan,
                yp_range=[float(yp[inn].min()), float(yp[inn].max())] if inn.any() else [np.nan, np.nan],
                **outer, prof=prof)


def plane_jet_ref(nw, nj):
    fs = R66.free_shear(nw, nj)["plane jet"]
    M = R65.flows(nw, nj)["plane jet"][0]["M"]
    return dict(B_int=fs["B_int"], B_pk=fs["B_pk"], phi_int=fs["v2k_int"], a1_int=fs["a1_int"], Lnu_W=M)


def plane_jet_kcheck():
    """Same k assumption applied to the plane jet (w' measured there): sqrt(k_meas/k_assumed) over its R."""
    blocks, cur = {}, None
    for line in open(R66.D / "free_shear_agard" / "SHL31_planejet.dat"):
        if line.startswith("# eta"):
            cur = line.split()[-1]
            blocks[cur] = []
        elif not line.startswith("#") and line.strip() and cur:
            blocks[cur].append([float(v) for v in line.split()])
    b = {kk: np.array(v) for kk, v in blocks.items()}
    xmax = min(b["u'v'"][:, 1].max(), b["u'"][:, 1].max(), b["v'"][:, 1].max(), b["w'"][:, 1].max())
    e = np.linspace(0, xmax, 800)
    st = {c: np.interp(e, b[c][:, 1], b[c][:, 2]) ** 2 for c in ("u'", "v'", "w'")}
    uv = np.abs(np.interp(e, b["u'v'"][:, 1], b["u'v'"][:, 2]))
    m = uv >= 0.15 * uv.max()
    km = 0.5 * (st["u'"] + st["v'"] + st["w'"])
    ka = 0.75 * (st["u'"] + st["v'"])
    return dict(w2_over_mean=float(np.median((st["w'"] / (0.5 * (st["u'"] + st["v'"])))[m])),
                sqrt_k_ratio=float(np.median(np.sqrt(km / ka)[m])))


def analyse(mode, data, ref, kc):
    res = {}
    for w in (0.15, 0.10):
        for n in (800, 400):
            for wb in WBRACKET:
                if wb != "central" and (w != 0.15):
                    continue
                res[(w, n, wb)] = [station(d, w, n, wb, mode) for d in data]
    # resolution check (quadrature n 800 vs 400) on every integral/median
    keys = ("B_int", "phi_int", "a1_int", "B_pk", "Lnu_W")
    worst = 0.0
    for w in (0.15, 0.10):
        for a, b in zip(res[(w, 800, "central")], res[(w, 400, "central")]):
            for kk in keys:
                worst = max(worst, abs(a[kk] / b[kk] - 1))
    rw = max(abs(ref["hi"][kk] / ref["lo"][kk] - 1) for kk in ref["hi"])
    emit(f"resolution: worst n800/n400 change over wall-jet outer quantities {100*worst:.2f}%; plane-jet refs {100*rw:.2f}%"
         f" -> {'OK (<2%)' if max(worst, rw) < 0.02 else 'NOT CONVERGED'}")
    R = ref["hi"]

    verdict = {}
    for w in (0.15, 0.10):
        P = res[(w, 800, "central")]
        emit(f"\n================ derivative window w = {w} (ln y), n = 800, w'^2 central ================")
        emit(f"{'x/b':>5s} {'y_m mm':>7s} {'hdr':>5s} {'y1/2':>6s} {'W/ym':>5s} {'y0/ym':>6s} {'ys/ym':>6s} "
             f"{'B_int':>6s} {'B_pk':>6s} {'phi':>6s} {'a1':>6s} {'Lnu/W':>6s} {'Lnu/y12':>7s} {'uvpk/ym':>7s}")
        for s in P:
            emit(f"{s['xb']:5.0f} {1e3*s['ym']:7.2f} {1e3*s['ym_hdr']:5.1f} {1e3*s['yh']:6.1f} {s['W']/s['ym']:5.2f} "
                 f"{s['y0_ym']:6.3f} {s['ys_ym']:6.3f} {s['B_int']:6.3f} {s['B_pk']:6.3f} {s['phi_int']:6.3f} "
                 f"{s['a1_int']:6.3f} {s['Lnu_W']:6.4f} {s['Lnu_yh']:7.4f} {s['y_uvpk_ym']:7.2f}")
        ss = [s for s in P if s["xb"] in SELFSIM]
        mean = {kk: float(np.mean([s[kk] for s in ss])) for kk in keys}
        emit("self-similar mean (x/b 70-200) vs plane jet:")
        for kk in keys:
            emit(f"  {kk:8s} wall jet {mean[kk]:.4f}  plane jet {R[kk]:.4f}  ratio {mean[kk]/R[kk]:.3f}  "
                 f"stations {', '.join(f'{s[kk]/R[kk]:.3f}' for s in ss)}")
        okB = abs(mean["B_int"] / R["B_int"] - 1) <= TOL and all(abs(s["B_int"] / R["B_int"] - 1) <= 0.20 for s in ss)
        okL = abs(mean["Lnu_W"] / R["Lnu_W"] - 1) <= TOL and all(abs(s["Lnu_W"] / R["Lnu_W"] - 1) <= 0.20 for s in ss)
        emit(f"  Lnu_W with the plane jet's k correction (x {1/kc['sqrt_k_ratio']:.3f}, w' as in the plane jet): "
             f"ratio {mean['Lnu_W']/kc['sqrt_k_ratio']/R['Lnu_W']:.3f}")
        emit(f"(i) outer = plane jet: B {'met' if okB else 'missed'}; L_nu/W {'met' if okL else 'missed'}")
        emit("inner: l_pred/l_meas - 1 over y+ >= 30, y <= 0.5 y_m (principle.length defaults, measured tau)")
        for s in P:
            emit(f"  x/b {s['xb']:5.0f}: n {s['n_inner']:2d}  y+ {s['yp_range'][0]:6.1f}-{s['yp_range'][1]:6.1f}  "
                 f"median|e| {100*s['inner_med']:6.1f}%  median e {100*s['inner_medsigned']:+6.1f}%  max|e| {100*s['inner_max']:6.1f}%")
        okI = all(s["inner_med"] <= TOL for s in ss)
        emit(f"(ii) inner = wall principle: {'met' if okI else 'missed'}")
        okH = all(abs(s["ys_ym"] - s["y0_ym"]) <= 0.1 for s in ss if np.isfinite(s["ys_ym"]))
        emit(f"(iii) H (switch at zero stress, |ys - y0| <= 0.1 y_m): {'met' if okH else 'missed'}  "
             f"(ys/ym {', '.join(f'{s['ys_ym']:.2f}' for s in ss)}; y0/ym {', '.join(f'{s['y0_ym']:.2f}' for s in ss)})")
        verdict[w] = dict(B=okB, Lnu=okL, inner=okI, H=okH, decisive=okB and okL and okI, mean=mean)
        emit(f"DECISIVE (i AND ii): {'PASS' if verdict[w]['decisive'] else 'FAIL'}")

    emit("\n== k bracket (w = 0.15, n = 800): w'^2 = v'^2 / central / u'^2 ==")
    for kk in ("phi_int", "a1_int", "Lnu_W"):
        vals = {wb: float(np.mean([s[kk] for s in res[(0.15, 800, wb)] if s["xb"] in SELFSIM])) for wb in WBRACKET}
        emit(f"  {kk:8s} " + "  ".join(f"{wb} {v:.4f} ({v/R[kk]:.3f} x jet)" for wb, v in vals.items()))
        for wb in WBRACKET:
            emit(f"    {wb:8s} stations/jet: " + ", ".join(f"{s['xb']:.0f}: {s[kk]/R[kk]:.3f}" for s in res[(0.15, 800, wb)]))

    emit("\n== Profiles across the junction (w = 0.15), medians in y/y_m bins over x/b 70-200 ==")
    bins = [(0.0, 0.2), (0.2, 0.4), (0.4, 0.6), (0.6, 0.8), (0.8, 1.0), (1.0, 1.3), (1.3, 2.0), (2.0, 3.0),
            (3.0, 4.5), (4.5, 6.5)]
    P = [s for s in res[(0.15, 800, "central")] if s["xb"] in SELFSIM]
    cat = {kk: np.concatenate([np.array(s["prof"][kk]) for s in P]) for kk in P[0]["prof"]}
    yp_ok = cat["yplus"] >= 30
    emit(f"{'y/y_m':>10s} {'n':>3s} {'B_dg':>7s} {'a1':>6s} {'phi':>6s} {'tau/tw':>7s} {'lpred/lmeas':>11s} {'kyD/lmeas':>9s} {'nut/sqk/W':>9s}")
    binrows = []
    for lo, hi in bins:
        m = (cat["y_ym"] >= lo) & (cat["y_ym"] < hi) & yp_ok
        if not m.any():
            continue
        row = dict(lo=lo, hi=hi, n=int(m.sum()), **{kk: float(np.median(cat[kk][m])) for kk in
                                                   ("B_dg", "a1", "phi", "tau_hat", "l_ratio", "l_ratio_noF", "Lnu_W")})
        binrows.append(row)
        emit(f"{lo:4.1f}-{hi:4.1f} {row['n']:3d} {row['B_dg']:7.3f} {row['a1']:6.3f} {row['phi']:6.3f} "
             f"{row['tau_hat']:7.2f} {row['l_ratio']:11.3f} {row['l_ratio_noF']:9.3f} {row['Lnu_W']:9.4f}")

    return dict(verdict={str(k): v for k, v in verdict.items()}, bins=binrows,
                stations={str(w): [{k: v for k, v in s.items() if k != "prof"} for s in res[(w, 800, "central")]]
                          for w in (0.15, 0.10)},
                bracket={wb: [{k: v for k, v in s.items() if k != "prof"} for s in res[(0.15, 800, wb)]]
                         for wb in WBRACKET},
                worst_resolution=max(worst, rw))


def main():
    emit("Result 76: wall jet as wall/free-shear bridge (rule committed in R76.md, b0411f6)")
    ref = {res: plane_jet_ref(nw, nj) for res, nw, nj in (("hi", 4001, 800), ("lo", 2001, 400))}
    data = [load(i) for i in STATIONS]
    G = {r[5]: float(r[7]) for r in (l.split() for l in
         (ROOT / "data/wall_jet_gupta2020/gupta2020_table1.dat").read_text().splitlines()
         if l.startswith("EKP1"))}
    emit("\nu_tau cross-check (ERCOFTAC header vs Gupta 2020 Table 1, EKP1): " +
         ", ".join(f"x/b {d['xb']:.0f}: {d['ut']:.4f}/{G[str(int(d['xb']))]:.4f}" for d in data if str(int(d['xb'])) in G))

    R = ref["hi"]
    emit("\nplane jet reference (R66/R71 machinery, hi): " + "  ".join(f"{k} {v:.4f}" for k, v in R.items()))
    kc = plane_jet_kcheck()
    emit(f"k assumption on the plane jet (w' measured): median w'^2/((u'^2+v'^2)/2) {kc['w2_over_mean']:.3f}; "
         f"median sqrt(k_meas/k_assumed) {kc['sqrt_k_ratio']:.3f}")
    emit("\n#################### COMMITTED: y_m = PCHIP argmax of U ####################")
    A = analyse("pchip", data, ref, kc)
    emit("\n#################### AMENDMENT 1 (post hoc): y_m = zero of the fitted dU/dy ####################")
    B = analyse("fit", data, ref, kc)
    OUT.update(ref=ref, kcheck=kc, committed=A, amendment1=B)
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")
    Path(__file__).with_suffix(".json").write_text(json.dumps(OUT, indent=1, default=float))


if __name__ == "__main__":
    main()
