"""Result 62: job definitions shared by turbmom_r62_wakes.py and turbmom_r62_heldout.py (no output of its own).

Closures exactly as published (constants frozen; scorecard models r50, r53, r54, k-omega 2006; Result 41's H-sigma;
free-shear Spalart-Allmaras), on the small-deficit round wake (new similarity kind) and the blind sets of Result 61.
"""
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG, freeshear as FS, scorecard as SC  # noqa: E402

CARRIED = dict(inner=2, relax=0.2, iters=4000)                       # Result 53 amendment 1 (scorecard _SIM_CARRIED)
CLOSURES = {
    "principle": dict(closure="principle", sim=dict(iters=1500)),
    "r50": dict(closure="sigma", C=0.1, sim=dict(iters=1500)),
    "r53": dict(closure="carried", C=0.1, alpha=SC.MODELS["r53"]["alpha"], sim=CARRIED),
    "r54": dict(closure="carried", C=0.1, alpha=SC.MODELS["r54"]["alpha"], engulf=True, sim=CARRIED),
    "komega": dict(closure="komega", sim=dict(iters=3000)),
    "sa": dict(closure="sa", sim=CARRIED),
}
LABEL = {"principle": "Principle (R18, local)", "r50": "Result 50 (sigma)", "r53": "Result 53 (carried l)",
         "r54": "Result 54 (engulf)", "komega": "k-omega 2006", "sa": "Spalart-Allmaras", "hsig": "Result 41 H-sigma"}
HSIG_LAM = 7.36                       # Result 41's H-sigma fit (plane jet); also lam 1 and 9.61 reported
Q_AXI = 0.352                         # Result 41: the pipe's axis factor in axisymmetric flows (q = 0 planar)
A1 = 0.3                              # k = sigma / a1 (structure parameter), declared in R62.md
HCG = ROOT / "data" / "round_jet_hcg1994" / "profiles_lda.csv"
S_HCG = 0.094
ETA_U = (0.025, 0.05, 0.075, 0.1, 0.125, 0.15, 0.2)


def _kw(name):
    c = dict(CLOSURES[name]); c.pop("sim")
    return c


def shape_w(kind, xi, f):
    """Similarity stress shape w (tau/U_s^2 = S w) from the momentum integral."""
    if kind == "round_jet":
        G = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] * xi[1:] + f[:-1] * xi[:-1]) * np.diff(xi))])
        return G * f / np.maximum(xi, 1e-12)
    if kind == "plane_jet":
        F = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(xi))])
        return 0.5 * F * f
    return xi * f


def c7(eta):
    return (1 + 0.049 * eta**2 + 0.128 * eta**4) * np.exp(-0.345 * eta**2 - 0.134 * eta**4)


def profiles(kind, xi, f, S):
    """Result 61's held-out profile measures, identical definitions (nu_t = S w/|f'| from momentum)."""
    ws = shape_w(kind, xi, f)
    fp = np.gradient(f, xi)
    if kind == "round_jet":
        d = np.genfromtxt(HCG, delimiter=",", names=True)
        e = d["eta"]; m = (e >= 0.02) & (e <= 0.10) & np.isfinite(d["nut_over_Uc_x"])
        out = {}
        for tag, s in (("own", S), ("matched", S_HCG)):
            eta = s * xi
            uv = s * ws
            with np.errstate(divide="ignore", invalid="ignore"):
                nut = np.where(np.abs(fp) > 1e-12, s * S * ws / np.abs(fp), np.nan)   # s x N, N = S w/|f'|
            k = int(np.argmax(uv))
            ok = np.isfinite(nut)
            out[tag] = dict(S_used=s, U=[float(np.interp(x, eta, f)) for x in ETA_U],
                            dU=float(np.max(np.abs(np.interp(e[e <= 0.2], eta, f) - d["U_Uc"][e <= 0.2]))),
                            uv_peak=float(uv[k]), eta_peak=float(eta[k]),
                            nut_mean=float(np.mean(np.interp(e[m], eta[ok], nut[ok]))),
                            nut=[float(np.interp(x, eta[ok], nut[ok])) for x in (0.02, 0.04, 0.06, 0.08, 0.10)])
        return out
    if kind == "plane_wake":
        g = ws / 2.0; k = int(np.argmax(g))
        return dict(peak=float(g[k]), y_b=float(xi[k] / 2.0))
    if kind == "round_wake":
        q = xi <= 2.5
        return dict(dfmax=float(np.max(np.abs(f[q] - c7(1.375 * xi[q])))),
                    f=[float(np.interp(x, xi, f)) for x in (0.5, 1.0, 1.5, 2.0, 2.5)],
                    fdata=[float(c7(1.375 * x)) for x in (0.5, 1.0, 1.5, 2.0, 2.5)])
    return {}


def intensity(r, name):
    """u'/u0 = 0.9 sqrt(k), k = sigma/a1 (sigma closures) or k (k-omega); (axis, max).  None: no intensity."""
    if name in ("r50", "r53", "r54", "principle_sig"):
        k = np.asarray(r["Sig"]) / A1
    elif name == "komega":
        k = np.asarray(r["K"])
    elif name == "hsig":
        k = np.asarray(r["Q"]) / A1
    else:
        return None
    k = np.nan_to_num(k, nan=0.0)
    return float(0.9 * np.sqrt(max(k[0], 0.0))), float(0.9 * np.sqrt(k.max()))


def job_sim(name, kind, n):
    c = CLOSURES[name]
    r = SG.similarity(kind, n=n, **_kw(name), **c["sim"])
    out = dict(S=float(r["S"]), conv=bool(r["converged"]), iters=int(r["iters"]), drift=float(r["S_drift"]),
               x01=float(r["x01"]), prof=profiles(kind, r["xi"], r["f"], float(r["S"])), I=intensity(r, name))
    return out


def job_hsig(kind, lam, h):
    q = Q_AXI if kind in ("round_jet", "round_wake") else 0.0
    r = FS.symmetric_history(kind, hist="sigma", lam=lam, q=q, h=h)
    return dict(S=float(r["S"]), conv=bool(r["converged"]), iters=int(r["iters"]), drift=float(r["S_spread"]),
                x01=float(r["x01"]), prof=profiles(kind, r["xi"], r["f"], float(r["S"])), I=intensity(r, "hsig"))


def job_wakemarch(name, axisym, dxf):
    """The scorecard's wake cross-check (initial deficit 0.1 f0 on y_1/2 = 1), axisym for the round wake;
    S = (U_inf/u0) dy_1/2/dx averaged over y_1/2 15-30 (plane) or 4-8 (round)."""
    yin = np.linspace(0, 3, 301); yout = 3 * np.geomspace(1, 3000, 300)[1:]
    y = np.concatenate([yin, yout]); f0 = np.clip(1 - (y / 2.27) ** 1.5, 0, None) ** 2
    lo, hi = (4.0, 8.0) if axisym else (15.0, 30.0)
    top = 32.0 if axisym else hi                     # round wake: continue to r_1/2 = 32 (self-similarity check)
    h, fin = SG.march(y, 1 - 0.1 * f0, 1e12, "symmetry", 1.0, nu=1e-7, dx_frac=dxf, umin_rel=1e-2, axisym=axisym,
                      stop=lambda r: r is not None and (r["yh"] > top or not np.isfinite(r["yh"])), **_kw(name))
    x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h]); U0 = np.abs([r["Us"] for r in h])
    Sloc = np.gradient(yh, x) / U0; k = (yh >= lo) & (yh <= hi)
    out = dict(S=float(np.mean(Sloc[k])), Smin=float(Sloc[k].min()), Smax=float(Sloc[k].max()), u0_end=float(U0[-1]),
               steps=len(h))
    if axisym:
        out["Swin"] = [float(np.mean(Sloc[(yh >= a) & (yh <= 2 * a)])) if np.any((yh >= a) & (yh <= 2 * a)) else float("nan")
                       for a in (2.0, 4.0, 8.0, 16.0)]
    yy, uu = fin["y"], fin["u"]
    d = (1.0 - uu) / max(1.0 - uu[0], 1e-300); yh_ = float(np.interp(0.5, d[::-1], yy[::-1]))
    kk = None
    if name in ("r50", "r53", "r54"):
        kk = fin["sig"] / A1
    elif name == "komega":
        kk = fin["k"]
    if kk is not None:
        u0 = 1.0 - uu[0]
        out["I"] = (float(0.9 * np.sqrt(kk[0]) / u0), float(0.9 * np.sqrt(kk.max()) / u0))
    xi = yy / yh_
    out["f"] = [float(np.interp(x_, xi, d)) for x_ in (0.5, 1.0, 1.5, 2.0, 2.5)]
    return out


def job_mix(name, r, n, dxf):
    """Scorecard mixing-layer march (full: n 801, dx 0.01); r_m = S delta_m/(y09 - y01) from the final profile."""
    y = np.linspace(-1, 1, n) * 0.6; u0 = r + (1 - r) * 0.5 * (1 + np.tanh(y / 0.05))
    h, fin = SG.march(y, u0, 1e12, "stream", 1.0, U_lo=r, nu=1e-7, dx_frac=dxf, remesh=True, umin_rel=1e-2,
                      stop=lambda q: q is not None and (q["y09"] - q["y01"]) > 40 * 0.0659, **_kw(name))
    x = np.array([q["x"] for q in h]); dd = np.array([q["y09"] - q["y01"] for q in h])
    k = (dd >= 0.5 * dd[-1]) & (dd <= dd[-1])
    S = float(0.5 * (1 + r) / (1 - r) * np.polyfit(x[k], dd[k], 1)[0])
    g = (fin["u"] - r) / (1 - r); yy = fin["y"]
    dm = float(np.trapezoid(g * (1 - g), yy)); D = float(np.interp(0.9, g, yy) - np.interp(0.1, g, yy))
    return dict(S=S, dm_D=dm / D, rm=S * dm / D)


def job_mix_hsig(r, n, lam=HSIG_LAM):
    m = FS.mixing_layer_history(hist="sigma", lam=lam, r=r, n=n)
    g = (m["u"] - r) / (1 - r); eta = m["eta"]
    dm = float(np.trapezoid(g * (1 - g), eta)); D = float(np.interp(0.9, g, eta) - np.interp(0.1, g, eta))
    return dict(S=float(m["S"]), dm_D=dm / D, rm=float(m["S"]) * dm / D, conv=bool(m["converged"]))


def run(a):
    k = a[0]
    try:
        if k == "sim":
            return a, job_sim(*a[1:])
        if k == "hsig":
            return a, job_hsig(*a[1:])
        if k == "wm":
            return a, job_wakemarch(*a[1:])
        if k == "mix":
            return a, job_mix(*a[1:])
        if k == "mixh":
            return a, job_mix_hsig(*a[1:])
    except Exception as e:  # noqa: BLE001  (a failed solve is a result: reported, not hidden)
        return a, dict(S=float("nan"), error=repr(e)[:200])
    raise ValueError(k)
