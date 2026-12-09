"""Result 51: is there ONE dimensionless relation for the measured eddy length across wall flows,
jets, wakes and mixing layers? A search in the data, not a model.

For every flow with mean velocity and Reynolds shear stress profiles:
    nu_t = -uv / (dU/dy),   l_m = sqrt(nu_t / |dU/dy|) = sqrt(|uv|) / |dU/dy|
Candidate inputs are defined identically in every flow (see DEFINITIONS below, fixed before the search
was run; the declaration is in the plan report, Result 51, "Method fixed before searching").
Power-law (log-linear) laws log(l_m/W_tau) = c0 + sum a_i log(pi_i) are searched exhaustively over
subsets of the input library, with leave-one-class-out cross-validation (fit on 10 classes, score the
11th). One nonlinear family (a capped harmonic length) is fitted the same way.

    .venv/bin/python validation/turbmom_unify_invariant.py  -> .log and .json alongside
"""
from __future__ import annotations

import itertools
import json
import re
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.signal import savgol_filter

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "data"
LOG = []


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


# ----------------------------------------------------------------------------------------------
# DEFINITIONS (fixed before the search)
EDGE_FRAC = 0.05     # turbulent/non-turbulent interface: outermost point where |uv| = 5% of the profile max
MASK_TAU = 0.15      # scored points: |uv| >= 15% of the stress region's peak (l_m is singular where uv -> 0)
MASK_RT = 20.0       # scored points: nu_t/nu >= 20 where nu is known (fully turbulent part)
NGRID = 1201
KAPPA = 0.401


def _rows(path, comment=("%", "#", "*")):
    rows = []
    for line in Path(path).read_text(errors="replace").splitlines():
        s = line.strip()
        if not s or s[0] in comment:
            continue
        try:
            rows.append([float(x) for x in s.split()])
        except ValueError:
            pass
    n = max(len(r) for r in rows)
    return np.array([r for r in rows if len(r) == n])


def prof(cls, case, y, U, uv, k=None, nu=None, ends=("wall", "wall"), axis=None, smooth=False,
         kR=None, note=""):
    o = np.argsort(y)
    return dict(cls=cls, case=case, y=np.asarray(y, float)[o], U=np.asarray(U, float)[o],
                uv=np.asarray(uv, float)[o], k=None if k is None else np.asarray(k, float)[o],
                nu=nu, ends=ends, axis=axis, smooth=smooth, kR=kR, note=note)


def mirror_sym(y, U, uv, k, h):
    """half profile 0..h -> full 0..2h; U symmetric, uv antisymmetric (channel, pipe, jets, wakes)."""
    m = y < h - 1e-12
    Y = np.concatenate([y, 2 * h - y[m][::-1]])
    return (Y, np.concatenate([U, U[m][::-1]]), np.concatenate([uv, -uv[m][::-1]]),
            None if k is None else np.concatenate([k, k[m][::-1]]))


# ---------------------------------------------------------------------------------------------- data
def load_channel():
    out = []
    files = sorted((D / "channel_dns").glob("hoyas_jimenez_Re*.prof")) + [D / "channel_dns/lozano_jimenez_Re4200.prof"]
    for f in files:
        a = _rows(f)
        h = a[-1, 1] / a[-1, 0]
        if h < 400:
            continue                      # Re_tau 180: almost no point meets nu_t/nu >= 20 with tau >= 0.15
        y, U, uv = a[:, 1], a[:, 2], a[:, 10]
        k = 0.5 * (a[:, 3] ** 2 + a[:, 4] ** 2 + a[:, 5] ** 2)
        Y, UU, UV, K = mirror_sym(y, U, uv, k, h)
        out.append(prof("channel", f"Re_tau {h:.0f}", Y, UU, UV, K, nu=1.0))
    return out


def load_pipe():
    out = []
    for f in sorted((D / "pipe_dns").glob("Pipe_profiles_Retau*.dat")):
        txt = f.read_text(errors="replace")
        R = float(re.search(r"Friction Reynolds number\s*=\s*([\d.Ee+-]+)", txt).group(1))
        a = _rows(f)
        y, U, uv = a[:, 0], a[:, 1], -np.abs(a[:, 6])
        k = 0.5 * (a[:, 3] + a[:, 4] + a[:, 5])
        m = y <= R
        Y, UU, UV, K = mirror_sym(y[m], U[m], uv[m], k[m], R)
        out.append(prof("pipe", f"Re_tau {R:.0f}", Y, UU, UV, K, nu=1.0, axis=R))
    return out


def load_couette():
    out = []
    for f in sorted((D / "couette_dns").glob("coue*.dat")) + sorted((D / "couette_dns").glob("Cou*.avg.txt")):
        a = _rows(f)
        y, U, uv = a[:, 1], a[:, 2], -np.abs(a[:, 6])
        h = y[-1] / a[-1, 0]
        k = 0.5 * (a[:, 3] ** 2 + a[:, 4] ** 2 + a[:, 5] ** 2)
        m = y < h - 1e-9
        Y = np.concatenate([y, 2 * h - y[m][::-1]])
        Uc = np.interp(h, y, U)
        UU = np.concatenate([U, 2 * Uc - U[m][::-1]])
        UV = np.concatenate([uv, uv[m][::-1]])
        K = np.concatenate([k, k[m][::-1]])
        out.append(prof("couette", f"Re_tau {h:.0f}", Y, UU, UV, K, nu=1.0))
    return out


def load_open_channel():
    out = []
    for f in sorted((D / "open_channel_dns").glob("oc_Retau*_profiles.dat")):
        a = _rows(f)
        line = [l for l in Path(str(f).replace("_profiles", "_flowprop")).read_text().splitlines()
                if l.strip() and not l.lstrip().startswith("#")][0]
        R = float(line.split()[1])
        if R < 400:
            continue
        k = 0.5 * (a[:, 2] + a[:, 3] + a[:, 4])
        out.append(prof("open_channel", f"Re_tau {R:.0f}", a[:, 0], a[:, 1], -np.abs(a[:, 5]), k, nu=1.0,
                        ends=("wall", "surface")))  # free-slip surface: a boundary of the turbulent region, not a wall
    return out


def load_bl():
    out = []
    for re_th in ("1000", "2000", "3030", "4060"):
        f = D / "bl_dns" / f"vel_{re_th}_dns.prof"
        a = _rows(f)
        y, U, uv = a[:, 1], a[:, 2], a[:, 6]
        k = 0.5 * (a[:, 3] ** 2 + a[:, 4] ** 2 + a[:, 5] ** 2)
        out.append(prof("bl_zpg", f"Re_theta {re_th}", y, U, uv, k, nu=1.0, ends=("wall", "free")))
    return out


def load_apg():
    out = []
    for c in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        d = np.load(D / "apg_bl_dns" / f"bobke2017_{c}.npz")
        idx = d["idx"]
        for frac in (0.5, 0.7, 0.9):
            j = int(frac * (len(idx) - 1))
            i = idx[j]
            y, U, uv = d["y"][j], d["U"][j], d["uv"][j]
            k = 0.5 * (d["uu"][j] + d["vv"][j] + d["ww"][j])
            out.append(prof("bl_apg", f"{c} Re_theta {d['Reth'][i]:.0f} beta {d['beta'][i]:.2f}", y, U, uv, k,
                            nu=float(d["nu"][i]), ends=("wall", "free")))
    return out


def load_wall_jet():
    out = []
    # x/b 150 and 200 stop before the turbulent edge (|uv| still ~30% of its peak at the last point)
    for n, xb in ((5, 40), (6, 70), (7, 100)):
        f = D / "wall_jet_ercoftac" / f"table{n}.dat"
        txt = f.read_text(errors="replace")
        nu = float(re.search(r"=\s*([\d.E+-]+)\s*m2/s", txt).group(1))
        a = _rows(f)                                 # rows with all 6 columns: Y U Ustd V Vstd uv
        y = a[:, 0] * 1e-3
        k = 0.5 * (a[:, 2] ** 2 + 2 * a[:, 4] ** 2)  # w'^2 not measured: w'^2 = v'^2 assumed
        out.append(prof("wall_jet", f"x/b {xb}", y, a[:, 1], a[:, 5], k, nu=nu, ends=("wall", "free"),
                        smooth=True, note="LDV; k uses w'2 = v'2"))
    return out


def load_plane_jet():
    blocks, cur = {}, None
    for line in open(D / "free_shear_agard" / "SHL31_planejet.dat"):
        if line.startswith("# eta"):
            cur = line.split()[-1]
            blocks[cur] = []
        elif not line.startswith("#") and line.strip() and cur:
            blocks[cur].append([float(v) for v in line.split()])
    b = {kk: np.array(v) for kk, v in blocks.items()}
    xi = np.linspace(0, min(b["U"][:, 1].max(), b["u'v'"][:, 1].max()), 300)
    U = np.interp(xi, b["U"][:, 1], b["U"][:, 2])
    uv = np.interp(xi, b["u'v'"][:, 1], np.abs(b["u'v'"][:, 2]))
    uv[0] = 0.0
    k = 0.5 * sum(np.interp(xi, b[c][:, 1], b[c][:, 2]) ** 2 for c in ("u'", "v'", "w'"))
    h = xi[-1]
    Y, UU, UV, K = mirror_sym(xi, U, uv, k, h)       # U falls with y > 0: down-gradient flux has uv > 0
    Y = Y - h
    return [prof("plane_jet", "Gutmark & Wygnanski 1976", Y, UU, UV[::1], K, ends=("free", "free"),
                 smooth=True)]


def _round_fit(name, eta):
    for line in open(D / "free_shear_agard" / "SHL30_roundjet.dat"):
        t = line.split()
        if t and t[0] == name and len(t) == 10:
            c = [float(v) for v in t[1:9]]
            return sum(ci * eta ** i for i, ci in enumerate(c)) * np.exp(-float(t[9]) * eta ** 2)
    raise KeyError(name)


def load_round_jet():
    S = 0.094
    xi = np.linspace(0, 0.25 / S, 400)
    eta = xi * S
    U = _round_fit("U", eta)
    uv = np.abs(_round_fit("uv", eta))
    k = 0.5 * (_round_fit("u^2", eta) + _round_fit("v^2", eta) + _round_fit("w^2", eta))
    h = xi[-1]
    Y, UU, UV, K = mirror_sym(xi, U, uv, k, h)
    return [prof("round_jet", "Hussein, Capp & George 1994 (curve fits)", Y - h, UU, UV, K,
                 ends=("free", "free"), axis=0.0)]


def _tecplot_curves(fn):
    curves, cur = [], None
    for line in open(fn):
        t = line.split()
        if "LEGEND" in line:
            cur = []
            curves.append(cur)
        elif line.strip() == "END CURVE":
            cur = None
        elif cur is not None and len(t) == 2:
            try:
                cur.append([float(t[0]), float(t[1])])
            except ValueError:
                pass
    return [np.array(c) for c in curves if len(c) > 5]


def load_mixing_layer():
    allc = _tecplot_curves(D / "free_shear_agard" / "SHL01_C01.dat")
    z = np.linspace(-3.0, 3.0, 400)
    avg = lambda cs: np.mean([np.interp(z, c[:, 0], c[:, 1]) for c in cs], axis=0)
    U = avg(allc[1:8])
    uu, vv, ww = avg(allc[10:17]), avg(allc[18:25]), avg(allc[26:33])
    uv = -np.abs(avg(allc[34:41]))
    U = savgol_filter(U, 31, 3)
    # U decreases with z (high-speed side at z < 0): down-gradient flux has uv > 0 there
    return [prof("mixing_layer", "Bell & Mehta 1990, U2/U1 = 0.6 (7 stations pooled)", z, U, -uv,
                 0.5 * (uu + vv + ww), ends=("free", "free"), smooth=True)]


def load_wake(S=0.085, label="Weygandt & Mehta 1989 flat plate"):
    """Self-similar small-deficit plane wake. The measured mean profile is Gaussian (W&M 1989) and the
    spreading rate S = (U_e/U_0) dy_1/2/dx = 0.085 comes from the measured stations. Momentum balance:
    -uv/U_0^2 = S xi f(xi). Peak 0.515 S = 0.0438 against 0.044-0.047 measured (x/theta 436-1064).
    Local k is NOT measured: only peak stresses (k_R from the peaks, an upper bound)."""
    xi = np.linspace(0, 3.5, 400)
    f = np.exp(-np.log(2) * xi ** 2)
    U = 1.0 - f                                     # U_e = 1 (any), U_0 = 1
    uvd = -S * xi * f                               # U increases with xi: down-gradient flux uv < 0
    Y, UU, UV, _ = mirror_sym(xi, U, uvd, None, xi[-1])
    peaks = np.loadtxt(D / "plane_wake_weygandt_mehta1989" / "stations_turb.dat")
    far = peaks[peaks[:, 0] > 400]
    kR = float(np.mean(0.5 * (far[:, 1] + far[:, 2] + far[:, 3])))
    return [prof("plane_wake", label, Y - xi[-1], UU, UV, None, ends=("free", "free"), kR=kR,
                 note="uv from momentum balance of the measured Gaussian profile and measured S")]


# ---------------------------------------------------------------------------------------------- features
def _crossings(x, g, level):
    s = np.sign(g - level)
    s[s == 0] = 1.0                      # exact zeros (mirror planes) count as a crossing once
    i = np.where(s[:-1] * s[1:] < 0)[0]
    return [x[j] + (level - g[j]) * (x[j + 1] - x[j]) / (g[j + 1] - g[j]) for j in i]


def features(p):
    y, U, uv, k = p["y"], p["U"], p["uv"], p["k"]
    if not p["smooth"]:
        dU = np.gradient(U, y)
    Y = np.linspace(y[0], y[-1], NGRID)
    dy = Y[1] - Y[0]
    if p["smooth"]:
        # experimental: bin-average onto the uniform grid then Savitzky-Golay (window ~4% of the domain)
        Ui, uvi = np.interp(Y, y, U), np.interp(Y, y, uv)
        ki = None if k is None else np.interp(Y, y, k)
        if p["cls"] == "wall_jet":
            # scattered LDV rows: running mean in log-spaced windows near the wall, linear further out
            Ui = np.array([U[(y >= a * 0.85) & (y <= a * 1.15 + 2e-4)].mean() if np.any((y >= a * 0.85) & (y <= a * 1.15 + 2e-4)) else np.nan for a in Y])
            uvi = np.array([uv[(y >= a * 0.85) & (y <= a * 1.15 + 2e-4)].mean() if np.any((y >= a * 0.85) & (y <= a * 1.15 + 2e-4)) else np.nan for a in Y])
            kk = np.array([k[(y >= a * 0.85) & (y <= a * 1.15 + 2e-4)].mean() if np.any((y >= a * 0.85) & (y <= a * 1.15 + 2e-4)) else np.nan for a in Y])
            good = np.isfinite(Ui) & np.isfinite(uvi)
            Ui, uvi, ki = (np.interp(Y, Y[good], v[good]) for v in (Ui, uvi, kk))
        w = max(7, int(0.04 * NGRID) | 1)
        Ui, uvi = savgol_filter(Ui, w, 3), savgol_filter(uvi, w, 3)
        if ki is not None:
            ki = savgol_filter(ki, w, 3)
        dUi = np.gradient(Ui, dy)
    else:
        Ui, uvi, dUi = np.interp(Y, y, U), np.interp(Y, y, uv), np.interp(Y, y, dU)
        ki = None if k is None else np.interp(Y, y, k)
    tau = np.abs(uvi)
    tmax = tau.max()
    # turbulent region: walls, or the TNTI (outermost |uv| = EDGE_FRAC * max) on a free side
    a, b = Y[0], Y[-1]
    if p["ends"][0] == "free":
        a = min(_crossings(Y, tau, EDGE_FRAC * tmax))
    if p["ends"][1] == "free":
        b = max(_crossings(Y, tau, EDGE_FRAC * tmax))
    Wt = b - a
    inside = (Y >= a) & (Y <= b)
    # stress regions: split at zero crossings of uv inside the turbulent region
    zs = [z for z in _crossings(Y, uvi, 0.0) if a + 0.01 * Wt < z < b - 0.01 * Wt]
    bounds = [a] + zs + [b]
    tau_s = savgol_filter(tau, max(7, int(0.02 * NGRID) | 1), 3)
    dtau = np.gradient(tau_s, dy)
    d2tau = np.gradient(savgol_filter(dtau, max(7, int(0.02 * NGRID) | 1), 3), dy)
    nut = -uvi / np.where(np.abs(dUi) > 1e-30, dUi, np.nan)
    lm = np.sqrt(tau) / np.abs(dUi)
    dUt = Ui[inside].max() - Ui[inside].min()
    rows = []
    for r0, r1 in zip(bounds[:-1], bounds[1:]):
        m = (Y >= r0) & (Y <= r1)
        if m.sum() < 10:
            continue
        tR = tau[m].max()
        WR = r1 - r0
        Wtau = np.trapezoid(tau[m], Y[m]) / tR
        dUR = Ui[m].max() - Ui[m].min()
        kR = p["kR"] if p["kR"] is not None else (None if ki is None else ki[m].max())
        sel = m & (tau >= MASK_TAU * tR) & (nut > 0) & np.isfinite(lm)
        if p["nu"] is not None:
            sel &= nut / p["nu"] >= MASK_RT
        for j in np.where(sel)[0]:
            yy = Y[j]
            d1, d2 = yy - a, b - yy
            s1, s2 = yy - r0, r1 - yy
            if min(d1, d2, s1, s2) <= 0:
                continue
            if p["axis"] is not None:     # transverse curvature: local radius / radius of the nearest boundary
                rr = abs(yy - p["axis"])
                rb = (b - p["axis"]) if yy >= p["axis"] else (p["axis"] - a)
                cax = max(rr / rb, 1e-3)
            else:
                cax = 1.0
            dw = min(d1 if p["ends"][0] == "wall" else np.inf, d2 if p["ends"][1] == "wall" else np.inf)
            rows.append(dict(
                dw=dw, lm=lm[j], nut=nut[j], Wtau=Wtau,
                Ht=d1 * d2 / (d1 + d2), dt=min(d1, d2), Hs=s1 * s2 / (s1 + s2), ds=min(s1, s2),
                WR=WR, Wt=Wt, tr=tau[j] / tR,
                Lg=min(tau_s[j] / max(abs(dtau[j]), 1e-30), Wt),
                Lc=min(np.sqrt(tau_s[j] / max(abs(d2tau[j]), 1e-30)), Wt),
                PiR=np.sqrt(tR) / dUR, Pit=np.sqrt(tR) / dUt,
                kt=(ki[j] / tau[j]) if (ki is not None) else np.nan,
                kRtR=(kR / tR) if kR is not None else np.nan,
                cax=cax, eta=(yy - r0) / WR))
    return rows, dict(a=a, b=b, bounds=bounds, Wt=Wt)


FEAT = {   # name: (description, function of a row -> positive number)
    "Ht": ("harmonic distance to the turbulent-region boundaries (walls, TNTI) / W_tau", lambda r: r["Ht"] / r["Wtau"]),
    "dt": ("nearest turbulent-region boundary / W_tau", lambda r: r["dt"] / r["Wtau"]),
    "Hs": ("harmonic distance to the stress-region boundaries / W_tau", lambda r: r["Hs"] / r["Wtau"]),
    "ds": ("nearest stress-region boundary / W_tau", lambda r: r["ds"] / r["Wtau"]),
    "WR": ("stress-region width / W_tau", lambda r: r["WR"] / r["Wtau"]),
    "Wt": ("turbulent-region width / W_tau", lambda r: r["Wt"] / r["Wtau"]),
    "tr": ("local stress / region peak stress", lambda r: r["tr"]),
    "Lg": ("stress-gradient length tau/|tau'| / W_tau", lambda r: r["Lg"] / r["Wtau"]),
    "Lc": ("stress-curvature length sqrt(tau/|tau''|) / W_tau", lambda r: r["Lc"] / r["Wtau"]),
    "PiR": ("sqrt(tau_R) / velocity difference across the stress region", lambda r: r["PiR"]),
    "Pit": ("sqrt(tau_R) / velocity difference across the turbulent region", lambda r: r["Pit"]),
    "kRtR": ("region peak k / region peak stress", lambda r: r["kRtR"]),
    "cax": ("local radius / radius of the nearest boundary (axisymmetric only, else 1)", lambda r: r["cax"]),
    "kt": ("local k / local stress", lambda r: r["kt"]),
}
CORE = ["Ht", "dt", "Hs", "ds", "WR", "Wt", "tr", "Lg", "Lc", "PiR", "Pit", "cax"]


# ---------------------------------------------------------------------------------------------- fitting
def build(profiles):
    rows, meta = [], {}
    for p in profiles:
        r, m = features(p)
        for x in r:
            x["cls"], x["case"] = p["cls"], p["case"]
        rows += r
        meta[(p["cls"], p["case"])] = (m, len(r))
    cls = np.array([r["cls"] for r in rows])
    case = np.array([r["cls"] + "|" + r["case"] for r in rows])
    w = np.zeros(len(rows))
    classes = list(dict.fromkeys(cls))
    for c in classes:
        cases = np.unique(case[cls == c])
        for cc in cases:
            m = case == cc
            w[m] = 1.0 / (len(cases) * m.sum())
    t = np.log(np.array([r["lm"] / r["Wtau"] for r in rows]))
    X = {f: np.log(np.array([FEAT[f][1](r) for r in rows], float)) for f in FEAT}
    return dict(rows=rows, cls=cls, case=case, w=w, t=t, X=X, classes=classes, meta=meta)


def wls(A, t, w):
    sw = np.sqrt(w)
    coef, *_ = np.linalg.lstsq(A * sw[:, None], t * sw, rcond=None)
    return coef


def design(B, feats, m):
    return np.column_stack([np.ones(m.sum())] + [B["X"][f][m] for f in feats])


def class_stats(res, w, cls, classes):
    out = {}
    for c in classes:
        m = cls == c
        if not m.any():
            continue
        ww = w[m] / w[m].sum()
        out[c] = (float(np.sqrt(np.sum(ww * res[m] ** 2))), float(np.sum(ww * res[m])))
    return out


def loco(B, feats, classes=None, fitter=None):
    """held-out residual log(l_pred/l_meas) for every point, each class predicted from the others."""
    classes = classes or B["classes"]
    ok = np.ones(len(B["t"]), bool)
    for f in feats:
        ok &= np.isfinite(B["X"][f])
    ok &= np.isin(B["cls"], classes)
    res = np.full(len(B["t"]), np.nan)
    coefs = {}
    for c in classes:
        tr, te = ok & (B["cls"] != c), ok & (B["cls"] == c)
        if not te.any():
            continue
        if fitter is None:
            coef = wls(design(B, feats, tr), B["t"][tr], B["w"][tr])
            res[te] = design(B, feats, te) @ coef - B["t"][te]
        else:
            coef, pred = fitter(B, tr, te)
            res[te] = pred - B["t"][te]
        coefs[c] = coef
    st = class_stats(res, B["w"], B["cls"], classes)
    return res, st, coefs


def full_fit(B, feats, classes):
    ok = np.isin(B["cls"], classes)
    for f in feats:
        ok &= np.isfinite(B["X"][f])
    coef = wls(design(B, feats, ok), B["t"][ok], B["w"][ok])
    res = np.full(len(B["t"]), np.nan)
    res[ok] = design(B, feats, ok) @ coef - B["t"][ok]
    return coef, class_stats(res, B["w"], B["cls"], classes)


def pct(x):
    return 100 * (np.exp(x) - 1)


def table(title, st, classes):
    emit(title)
    emit("  " + "  ".join(f"{c[:12]:>12s}" for c in classes) + "   |  mean   max")
    emit("  " + "  ".join(f"{pct(st[c][0]):5.0f}({pct(st[c][1]):+4.0f})" for c in classes)
         + f"   | {pct(np.mean([st[c][0] for c in classes])):5.0f} {pct(max(st[c][0] for c in classes)):5.0f}")


# ---------------------------------------------------------------------------------------------- post hoc
def posthoc(B, classes, out):
    """POST HOC (added after the declared search had been run and its diagnostics seen; disclosed).
    Two-branch form read off the binned data: nu_t = sqrt(tau_R) * softmin(kappa d_w sqrt(tau/tau_R), C W_tau [x g]),
    d_w = distance to the nearest NO-SLIP wall (infinite in free flows), kappa = 0.401 frozen (channel value).
    In l_m units: l_m/W_tau = softmin(kappa (d_w/W_tau) sqrt(tr), C g) / sqrt(tr)."""
    emit("POST HOC (disclosed: added after the declared search and its diagnostics)")
    q = np.exp(B["t"]) * np.sqrt(np.exp(B["X"]["tr"]))
    emit(" diagnostic: nu_t/(sqrt(tau_R) W_tau) binned by H_s/W_tau (wall flows rise like kappa*y, free flows are flat)")
    bins = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7]
    emit(f"  {'':13s}" + " ".join(f"{a:.1f}-{b:.1f}" for a, b in zip(bins[:-1], bins[1:])))
    hs = np.exp(B["X"]["Hs"])
    for c in classes:
        m = B["cls"] == c
        v = [np.median(q[m & (hs >= a) & (hs < b)]) if (m & (hs >= a) & (hs < b)).sum() > 3 else np.nan
             for a, b in zip(bins[:-1], bins[1:])]
        emit(f"  {c:13s}" + " ".join(f"{x:7.3f}" for x in v))
    dw = np.array([r["dw"] / r["Wtau"] for r in B["rows"]])
    ltr = B["X"]["tr"]
    extras = {"none": None, "Wt": "Wt", "WR": "WR", "PiR": "PiR", "kRtR": "kRtR", "Lg": "Lg"}
    res_all = {}
    for name, g in extras.items():
        def model(par, m, g=g):
            lC = par[0] + (par[1] * B["X"][g][m] if g else 0.0)
            wall = np.log(KAPPA * dw[m]) + 0.5 * ltr[m]          # log of kappa d_w sqrt(tr)  (-> inf in free flows)
            soft = -0.25 * np.logaddexp(-4 * wall, -4 * lC)       # softmin, n = 4
            return soft - 0.5 * ltr[m]

        def fitter(Bd, tr, te, model=model, g=g):
            sw = np.sqrt(Bd["w"][tr])
            x0 = [np.log(0.15), 0.0][: (2 if g else 1)]
            sol = least_squares(lambda par: (model(list(par) + [0.0] * (2 - len(par)), tr) - Bd["t"][tr]) * sw, x0)
            par = list(sol.x) + [0.0] * (2 - len(sol.x))
            return par, model(par, te)
        _, st, cf = loco(B, [], fitter=fitter)
        res_all[name] = st
        lab = "nu_t = sqrt(tau_R) softmin(kappa d_w sqrt(tr), C W_tau" + (f" ({g})^a" if g else "") + ")"
        table(f" {lab}, held out:", st, classes)
        Cs = [np.exp(v[0]) for v in cf.values()]
        emit(f"   folds: C {min(Cs):.3f}..{max(Cs):.3f}" + (f", a {min(v[1] for v in cf.values()):+.2f}..{max(v[1] for v in cf.values()):+.2f}" if g else "")
             + f"; wake/jet residual ratio {np.exp(st['plane_wake'][1] - st['plane_jet'][1]):.2f}")
        out[f"posthoc_{name}"] = {c: list(st[c]) for c in classes}
    # the class constant each class wants on its own (in-sample, one class at a time)
    emit(" plateau constant C each class needs on its own (fit on that class alone):")
    line = []
    for c in classes:
        m = B["cls"] == c
        def r1(par, m=m):
            wall = np.log(KAPPA * dw[m]) + 0.5 * ltr[m]
            return (-0.25 * np.logaddexp(-4 * wall, -4 * par[0]) - 0.5 * ltr[m] - B["t"][m]) * np.sqrt(B["w"][m])
        sol = least_squares(r1, [np.log(0.15)])
        line.append(f"{c} {np.exp(sol.x[0]):.3f}")
    emit("   " + ", ".join(line))
    out["posthoc_class_C"] = line
    emit("")


# ---------------------------------------------------------------------------------------------- main
def main():
    global EDGE_FRAC, MASK_TAU
    loaders = [load_channel, load_open_channel, load_pipe, load_couette, load_bl, load_apg, load_wall_jet,
               load_plane_jet, load_round_jet, load_mixing_layer, load_wake]
    profiles = sum((L() for L in loaders), [])
    B = build(profiles)
    classes = B["classes"]
    out = dict(classes=classes)

    emit("Result 51: search for one dimensionless relation for the measured eddy length")
    emit("=" * 100)
    emit(f"definitions: TNTI at |uv| = {EDGE_FRAC} max; scored where |uv| >= {MASK_TAU} tau_R, nu_t > 0, nu_t/nu >= {MASK_RT}")
    emit("target: log(l_m / W_tau), W_tau = integral(|uv|) / max|uv| over the stress region")
    emit("scatter: weighted RMS of log(l_pred/l_meas), shown as % (exp(rms)-1); bias in brackets; each class equal weight")
    emit("")
    emit("DATA (cases, scored points, region diagnostics)")
    for (c, cs), (m, n) in B["meta"].items():
        emit(f"  {c:13s} {cs:45s} points {n:4d}   stress regions {len(m['bounds']) - 1}")
    emit("")
    # per-class medians of the target and each feature
    emit("PER-CLASS MEDIANS (weighted points): l_m/W_tau and the inputs")
    hdr = ["lm/Wt"] + list(FEAT)
    emit(f"  {'class':13s} " + " ".join(f"{h:>6s}" for h in hdr))
    med = {}
    for c in classes:
        m = B["cls"] == c
        vals = [np.exp(np.median(B["t"][m]))] + [np.exp(np.nanmedian(B["X"][f][m])) if np.isfinite(B["X"][f][m]).any() else np.nan for f in FEAT]
        med[c] = dict(zip(hdr, map(float, vals)))
        emit(f"  {c:13s} " + " ".join(f"{v:6.3f}" for v in vals))
    out["medians"] = med
    emit("")

    # baselines
    emit("BASELINES (no search)")
    for name, feats in (("l_m = C W_tau (one constant)", []),):
        _, st, _ = loco(B, feats)
        table(f" {name}, held out:", st, classes)
    # fixed-form geometric: l = kappa H_t
    res = np.log(KAPPA * np.exp(B["X"]["Ht"])) - B["t"]
    table(" l_m = kappa H_t (walls and TNTI alike, kappa = 0.401, nothing fitted):", class_stats(res, B["w"], B["cls"], classes), classes)
    res = np.log(KAPPA * np.exp(B["X"]["Hs"])) - B["t"]
    table(" l_m = kappa H_s (stress-region boundaries, nothing fitted):", class_stats(res, B["w"], B["cls"], classes), classes)
    emit("")

    # exhaustive power-law search over CORE (all classes)
    emit("EXHAUSTIVE POWER-LAW SEARCH, leave-one-class-out, inputs available in every class")
    results = []
    for n in range(0, 5):
        for feats in itertools.combinations(CORE, n):
            _, st, _ = loco(B, list(feats))
            mean = float(np.mean([st[c][0] for c in classes]))
            mx = float(max(st[c][0] for c in classes))
            results.append((mean, mx, feats, st))
    results.sort(key=lambda r: r[0])
    best_by_n = {}
    for r in results:
        best_by_n.setdefault(len(r[2]), r)
    for n in sorted(best_by_n):
        mean, mx, feats, st = best_by_n[n]
        emit(f" best with {n} inputs: {', '.join(feats) or '(none)'}   held-out mean {pct(mean):.0f}%  max {pct(mx):.0f}%")
    emit(" top 10 overall (by mean held-out scatter):")
    for mean, mx, feats, st in results[:10]:
        emit(f"   {pct(mean):5.1f}%  max {pct(mx):5.1f}%  {', '.join(feats)}")
    results_mx = sorted(results, key=lambda r: r[1])
    emit(" top 5 by worst-class held-out scatter:")
    for mean, mx, feats, st in results_mx[:5]:
        emit(f"   max {pct(mx):5.1f}%  mean {pct(mean):5.1f}%  {', '.join(feats)}")
    # minimal set rule (declared): add an input only if the held-out mean drops by > 10% (relative)
    chosen = best_by_n[0]
    for n in range(1, 5):
        if best_by_n[n][0] < 0.9 * chosen[0]:
            chosen = best_by_n[n]
        else:
            break
    emit(f" MINIMAL SET (declared rule: stop when one more input gains < 10%): {', '.join(chosen[2]) or '(none)'}")
    table("  held-out scatter per class:", chosen[3], classes)
    coef, stf = full_fit(B, list(chosen[2]), classes)
    emit("  fitted on all classes: log(l_m/W_tau) = " + f"{coef[0]:+.3f} " +
         " ".join(f"{a:+.3f} log({f})" for a, f in zip(coef[1:], chosen[2])))
    table("  in-sample scatter (all classes fitted):", stf, classes)
    _, _, cfs = loco(B, list(chosen[2]))
    emit("  coefficient spread over the 11 folds: " + "; ".join(
        f"{nm}: {min(cf[i] for cf in cfs.values()):+.2f}..{max(cf[i] for cf in cfs.values()):+.2f}"
        for i, nm in enumerate(["c0"] + list(chosen[2]))))
    out["minimal_set"] = dict(feats=list(chosen[2]), heldout={c: list(chosen[3][c]) for c in classes},
                              coef_all=list(map(float, coef)))
    out["best_by_n"] = {n: dict(feats=list(v[2]), mean=v[0], max=v[1]) for n, v in best_by_n.items()}
    best4 = best_by_n[4]
    table(f"  best 4-input law ({', '.join(best4[2])}) held out:", best4[3], classes)
    emit("")

    # k-based inputs (classes with k)
    kcls = [c for c in classes if np.isfinite(B["X"]["kt"][B["cls"] == c]).all()]
    emit(f"ENERGY INPUTS (local k only in: {', '.join(kcls)}; wake has peak k only, wall jet uses w'2 = v'2)")
    for feats in (["kRtR"], ["tr", "kRtR"], ["Ht", "tr", "kRtR"], list(chosen[2]) + ["kRtR"]):
        feats = list(dict.fromkeys(feats))
        _, st, _ = loco(B, feats)
        table(f" {', '.join(feats)} (all classes):", st, classes)
    for feats in (["kt"], list(chosen[2]), list(chosen[2]) + ["kt"]):
        feats = list(dict.fromkeys(feats))
        _, st, _ = loco(B, feats, classes=kcls)
        table(f" {', '.join(feats)} (classes with local k):", st, kcls)
    emit("")

    # nonlinear: capped harmonic, l = A H_t tr^c / (1 + (A H_t/(Bc W_tau))^n)^(1/n), n = 4
    emit("NONLINEAR FAMILY: l_m = A H tr^c / (1 + (A H / (Bc W_tau))^4)^(1/4), H = H_t or H_s")
    for H in ("Ht", "Hs"):
        def fitter(Bd, tr, te, H=H):
            def model(par, m):
                lA, lB, c = par
                h = Bd["X"][H][m]
                return lA + h + c * Bd["X"]["tr"][m] - 0.25 * np.log1p(np.exp(4 * (lA + h - lB)))
            sw = np.sqrt(Bd["w"][tr])
            sol = least_squares(lambda par: (model(par, tr) - Bd["t"][tr]) * sw, [np.log(0.4), np.log(0.3), 0.0])
            return sol.x, model(sol.x, te)
        _, st, cf = loco(B, [], fitter=fitter)
        table(f" H = {H}, held out:", st, classes)
        emit("   folds A, Bc, c: " + ", ".join(f"{np.exp(v[0]):.2f}/{np.exp(v[1]):.2f}/{v[2]:+.2f}" for v in list(cf.values())[:3]) + " ...")
        out[f"nonlinear_{H}"] = {c: list(st[c]) for c in classes}
    emit("")

    # wake / jet test
    emit("WAKE / JET: does any input absorb the difference? (held-out bias of l_m; ratio = exp(bias_wake - bias_jet))")
    emit(f"  measured median l_m/W_tau: plane jet {med['plane_jet']['lm/Wt']:.3f}, wake {med['plane_wake']['lm/Wt']:.3f}, "
         f"ratio {med['plane_wake']['lm/Wt'] / med['plane_jet']['lm/Wt']:.2f} (nu_t ratio at equal stress shape: square of this)")
    for feats in ([], ["tr"], ["PiR"], ["Pit"], ["kRtR"], ["tr", "PiR"], ["tr", "kRtR"], list(chosen[2]), list(best4[2])):
        _, st, _ = loco(B, list(feats))
        r = np.exp(st["plane_wake"][1] - st["plane_jet"][1])
        emit(f"  {', '.join(feats) or '(constant)':30s} wake bias {pct(st['plane_wake'][1]):+5.0f}%  jet bias {pct(st['plane_jet'][1]):+5.0f}%  "
             f"wake/jet residual ratio {r:.2f}  (1.00 = absorbed)")
    # sensitivity to the wake body (generator): S = 0.072 strip, 0.103 airfoil (Gaussian assumed)
    emit("  wake body sensitivity (Gaussian profile, momentum-balance stress), measured l_m/W_tau median:")
    for S, lab in ((0.072, "solid strip, S 0.072"), (0.085, "flat plate, S 0.085"), (0.103, "airfoil, S 0.103")):
        Bw = build(load_wake(S, lab))
        emit(f"    {lab:22s} l_m/W_tau = {np.exp(np.median(Bw['t'])):.3f}   PiR = {np.exp(np.median(Bw['X']['PiR'])):.3f}")
    emit("")

    posthoc(B, classes, out)

    # sensitivity of the definitions
    emit("SENSITIVITY OF THE DEFINITIONS (minimal set refitted, held-out mean / max)")
    base = (EDGE_FRAC, MASK_TAU)
    for ef, mt in ((0.02, 0.15), (0.10, 0.15), (0.05, 0.10), (0.05, 0.30)):
        EDGE_FRAC, MASK_TAU = ef, mt
        Bs = build(profiles)
        _, st, _ = loco(Bs, list(chosen[2]))
        _, st0, _ = loco(Bs, [])
        emit(f"  edge {ef:.2f}, mask {mt:.2f}: minimal set {pct(np.mean([st[c][0] for c in classes])):.0f}% / "
             f"{pct(max(st[c][0] for c in classes)):.0f}%   constant {pct(np.mean([st0[c][0] for c in classes])):.0f}% / "
             f"{pct(max(st0[c][0] for c in classes)):.0f}%   wake/jet ratio {np.exp(st['plane_wake'][1] - st['plane_jet'][1]):.2f}")
    EDGE_FRAC, MASK_TAU = base

    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
