"""Result 58, Stage A (data only, no model solution of any wall flow): the SHAPE of nu_t inside a turbulent
region, and which shape laws can reach the free-shear ratios at all.

Part 1, data.  For every profile with measured U and uv (Result 51's loaders and smoothing, unchanged):
    nu_t = |uv|/|dU/dy|, normalised by its region maximum nu_max, on the OUTWARD branch (from the nu_t
    maximum to the turbulent front; in boundary layers and the wall jet: above the nu_t maximum of the
    outer region, i.e. where the wall branch no longer acts).
    Region: walls and fronts; front = outermost |uv| = 1% of tau_R where the data reach it (else 5%).
    Positions: (y_front - y)/W (W = stress-weighted size, Result 56) and the stress-weighted position.
    Candidate local quantities, each normalised by its region maximum (q_hat in [0, 1]):
      k      k/k_R
      tau    |tau|/tau_R
      defect |U - U_ext|/dU (jets U/U_c; wake deficit/U_0; mixing layer 2 min(g, 1-g), g = (U-U2)/(U1-U2);
             boundary layer (U_e - U)/U_e; wall-jet outer layer U/U_m)
      sfrac  fraction of the region's stress integral between the point and its nearest front, over the
             region maximum of that fraction (r dr weighting in axisymmetric flows)
      gam    intermittency proxy: the same integral over its value at the stress peak, capped at 1
    For each: the least-squares exponent a of nu_t/nu_max = q_hat^a per flow, its rms, and the pooled a
    over the free-shear flows.  The plane wake has no measured local stress profile (Result 51 derives it
    from the Gaussian deficit, which makes nu_t uniform by construction): it enters Part 2 only.

Part 2, similarity shooting (the free-shear similarity equations, sigma._shoot_f, a few lines):
    nu_t = Lambda W sqrt(tau_R) F(q_hat)   (W, tau_R of the solution itself; F = q_hat^a)
    gives S = C Lambda^2 for plane jet, round jet (r dr weighting), plane wake and the (linearised)
    mixing layer, so the ratios wake/plane jet and round/plane jet are Lambda-independent.  Reported for
    a scan of a for each candidate (k: the measured k/k_R profiles of the jets and the mixing layer
    prescribed in the similarity coordinate; no wake k profile exists, so k gives round/plane only), and
    for the MEASURED nu_t/nu_max(y/y_1/2) shapes inserted directly (the data's own ceiling; wake uniform).
    Velocity scale sqrt(k_R): S scales by k_R/tau_R of each flow (data), reported as a second ratio row.

    .venv/bin/python validation/turbmom_shape_apriori.py  -> .log and .json alongside
"""
from __future__ import annotations

import json
import warnings
import sys
from pathlib import Path

import numpy as np
from scipy.signal import savgol_filter
from scipy.special import erfinv

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
sys.path.insert(0, str(ROOT / "src"))
import turbmom_unify_invariant as INV  # noqa: E402
from turbmom import sigma as SG  # noqa: E402

LOG = []
OUT = {}
FRONT = 0.01
RANGES = dict(plane_jet=(0.100, 0.110), round_jet=(0.086, 0.102), wake=(0.060, 0.105), mixing=(0.060, 0.110),
              wake_jet=(0.55, 1.05), round_plane=(0.82, 1.0))
CANDS = ("k", "tau", "defect", "sfrac", "gam")


def emit(s=""):
    LOG.append(s)
    print(s, flush=True)


# ----------------------------------------------------------------------------------------------------- data
def smooth(p):
    y, U, uv, k = p["y"], p["U"], p["uv"], p["k"]
    Y = np.linspace(y[0], y[-1], INV.NGRID); dy = Y[1] - Y[0]
    if p["smooth"]:
        if p["cls"] == "wall_jet":
            def bm(v):
                o = []
                for a in Y:
                    m = (y >= a * 0.85) & (y <= a * 1.15 + 2e-4)
                    o.append(v[m].mean() if m.any() else np.nan)
                return np.array(o)
            Ui, uvi, ki = bm(U), bm(uv), bm(k)
            g = np.isfinite(Ui) & np.isfinite(uvi)
            Ui, uvi, ki = (np.interp(Y, Y[g], v[g]) for v in (Ui, uvi, ki))
        else:
            Ui, uvi = np.interp(Y, y, U), np.interp(Y, y, uv)
            ki = None if k is None else np.interp(Y, y, k)
        w = max(7, int(0.04 * INV.NGRID) | 1)
        Ui, uvi = savgol_filter(Ui, w, 3), savgol_filter(uvi, w, 3)
        ki = None if ki is None else savgol_filter(ki, w, 3)
        dUi = np.gradient(Ui, dy)
    else:
        dU = np.gradient(U, y)
        Ui, uvi, dUi = np.interp(Y, y, U), np.interp(Y, y, uv), np.interp(Y, y, dU)
        ki = None if k is None else np.interp(Y, y, k)
    return Y, Ui, uvi, dUi, ki


def cumw(Y, a, wgt):
    """cumulative integral of a*wgt from Y[0]."""
    f = a * wgt
    return np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(Y))])


def data_shape(p):
    """outward branches of nu_t/nu_max with the candidate q_hat and positions."""
    Y, U, uv, dU, k = smooth(p)
    tau = np.abs(uv)
    cls = p["cls"]
    tR0 = tau.max()
    # fronts
    a, b = Y[0], Y[-1]
    fr = {}
    for side in (0, 1):
        if p["ends"][side] != "free":
            continue
        ypk = Y[int(np.argmax(tau))]
        fr[side] = "data end"
        for lev in (FRONT, INV.EDGE_FRAC):
            cr = [z for z in INV._crossings(Y, tau, lev * tR0) if (z < ypk if side == 0 else z > ypk)]
            if cr:
                fr[side] = lev
                if side == 0:
                    a = max(cr)
                else:
                    b = min(cr)
                break
    ins = (Y >= a) & (Y <= b)
    ax = p["axis"]
    wgt = np.abs(Y - ax) if ax is not None else np.ones_like(Y)
    nut = tau / np.maximum(np.abs(dU), 1e-30)
    # region and branches
    branches = []
    if cls in ("plane_jet", "round_jet"):
        # the loaders mirror the half profile about its last point: take the centre-to-end half
        h = Y <= Y[0] + 0.5 * (Y[-1] - Y[0]) + 1e-12
        s, Uh, th, kh = Y[h] - Y[0], U[h], tau[h], k[h]
        jpk = int(np.argmax(th))
        cr = [i for i in range(jpk, len(s)) if th[i] < FRONT * th[jpk]]
        meas = np.ones(len(s), bool)
        if cr:
            n_ = cr[0] + 1
            s, Uh, th, kh, meas = s[:n_], Uh[:n_], th[:n_], kh[:n_], meas[:n_]
            fr[1] = FRONT
        else:
            # data end before the front (plane jet: |uv| still 31% of its peak at 1.8 y_1/2):
            # Gaussian tails fitted on the last quarter, extended to the 1% front (flagged)
            q = slice(int(0.75 * len(s)), None)
            ds = s[1] - s[0]
            ext = np.arange(s[-1] + ds, 4.0 * s[-1], ds)
            tails = []
            for v in (th, Uh, kh):
                cf = np.polyfit(s[q] ** 2, np.log(v[q]), 1)
                tails.append(np.exp(np.polyval(cf, ext**2)))
            s = np.concatenate([s, ext]); th = np.concatenate([th, tails[0]])
            Uh = np.concatenate([Uh, tails[1]]); kh = np.concatenate([kh, tails[2]])
            meas = np.concatenate([meas, np.zeros(len(ext), bool)])
            n_ = int(np.argmax((s > s[jpk]) & (th < FRONT * th[jpk]))) + 1
            s, Uh, th, kh, meas = s[:n_], Uh[:n_], th[:n_], kh[:n_], meas[:n_]
            fr[1] = "extrapolated"
        dUh = np.gradient(Uh, s)
        wgt_h = s if ax is not None else np.ones_like(s)
        tR = th.max()
        W = 2 * np.trapezoid(th, s) / tR if ax is None else np.sqrt(2 * np.trapezoid(th * s, s) / tR)
        Ib = cumw(s, th, wgt_h)
        beyond = Ib[-1] - Ib
        yh = float(np.interp(0.5, Uh[::-1], s[::-1]))
        nut_h = th / np.maximum(np.abs(dUh), 1e-30)
        kR = kh.max()
        ii = np.where(meas & (s >= 0.3 * yh))[0]      # centre excluded: nu_t = 0/0 there
        rows = [dict(y=s[ii], nut=nut_h[ii], tau=th[ii] / tR, k=kh[ii] / kR, defect=Uh[ii],
                     sfrac=beyond[ii] / beyond[0], gam=np.minimum(1.0, beyond[ii] / beyond[jpk]),
                     dfront=(s[-1] - s[ii]) / W, yref=yh, center=0.0)]
        numax = rows[0]["nut"][rows[0]["tau"] >= 0.3].max()
        rows[0]["f"] = rows[0]["nut"] / numax
        return dict(rows=rows, W=W, tR=tR, kR=kR, front_level=fr, numax=numax, yh=yh,
                    s=s, nut=nut_h / numax, meas=meas)
    elif cls == "mixing_layer":
        U1, U2 = U.max(), U.min()        # high-speed side at z < 0 (U decreases with z)
        g = (U - U2) / (U1 - U2)
        tR = tau[ins].max(); W = np.trapezoid(tau[ins], Y[ins]) / tR
        Ib = cumw(Y, tau, wgt)
        ia, ib_ = np.where(ins)[0][[0, -1]]
        left, right = Ib - Ib[ia], Ib[ib_] - Ib
        jp = np.where(ins)[0][np.argmax(tau[ins])]
        y09 = INV._crossings(Y, g, 0.9)[0]; y01 = INV._crossings(Y, g, 0.1)[0]
        for sgn in (1, -1):
            m = ins & (sgn * (Y - Y[jp]) >= 0)
            ii = np.where(m)[0]; ii = ii[np.argsort(sgn * Y[ii])]
            beyond = right[ii] if sgn > 0 else left[ii]
            branches.append(dict(idx=ii, beyond=beyond, front=b if sgn > 0 else a,
                                 defect=2 * np.minimum(g[ii], 1 - g[ii]), center=Y[jp],
                                 yref=abs(y01 - y09), excl=0.0, Itot=Ib[ib_] - Ib[ia]))
        kR = k[ins].max()
    elif cls in ("bl_zpg", "bl_apg"):
        Ue = U[ins].max()
        tR = tau[ins].max(); W = np.trapezoid(tau[ins], Y[ins]) / tR
        Ib = cumw(Y, tau, wgt)
        ii = np.where(ins)[0]
        d99 = Y[np.argmax(U >= 0.99 * Ue)]
        jmax = ii[np.argmax(np.where(Y[ii] > 0.05 * d99, nut[ii], 0))]
        ii = ii[ii >= jmax]
        branches.append(dict(idx=ii, beyond=Ib[ins.nonzero()[0][-1]] - Ib[ii], front=b,
                             defect=(Ue - U[ii]) / Ue, center=Y[0], yref=d99, excl=0.0))
        kR = k[ins].max()
    elif cls == "wall_jet":
        im = int(np.argmax(U))
        Um = U[im]
        yh = max(INV._crossings(Y, U, 0.5 * Um))
        tR = tau[ins].max(); W = np.trapezoid(tau[ins], Y[ins]) / tR
        Ib = cumw(Y, tau, wgt)
        # outer layer: above 0.5 y_1/2 (clear of the shifted zero-stress height, where nu_t is singular)
        ii = np.where(ins & (Y >= 0.5 * yh))[0]
        jmax = ii[np.argmax(nut[ii])]
        ii = ii[ii >= jmax]
        y0 = Y[im]
        branches.append(dict(idx=ii, beyond=Ib[ins.nonzero()[0][-1]] - Ib[ii], front=b,
                             defect=U[ii] / Um, center=y0, yref=yh, excl=0.0))
        kR = k[ins].max()
    else:
        return None
    rows = []
    for br in branches:
        ii = br["idx"]
        # exclude the centre (jets) and points where dU/dy is near zero (nu_t singular: free-stream tails)
        keep = (np.abs(Y[ii] - br["center"]) >= br["excl"]) & (np.abs(dU[ii]) >= 0.05 * np.abs(dU[ii]).max())
        ii2 = ii[keep]
        if len(ii2) < 5:
            continue
        sel = keep
        be = br["beyond"][sel]
        bmax = br["beyond"].max() if cls != "mixing_layer" else 0.5 * br["Itot"]
        jpk = np.argmax(tau[ii2])
        sf = be / bmax
        gm = np.minimum(1.0, be / be[jpk])
        rows.append(dict(y=Y[ii2], nut=nut[ii2], tau=tau[ii2] / tR, k=(k[ii2] / kR) if k is not None else None,
                         defect=br["defect"][sel], sfrac=np.minimum(sf, 1.0), gam=gm,
                         dfront=np.abs(br["front"] - Y[ii2]) / W, yref=br["yref"], center=br["center"]))
    # nu_max over the region's core (|tau| >= 0.3 tau_R), where nu_t is well defined
    core = [r["nut"][r["tau"] >= 0.3] for r in rows]
    numax = max(c.max() for c in core) if any(len(c) for c in core) else max(r["nut"].max() for r in rows)
    for r in rows:
        r["f"] = r["nut"] / numax
    return dict(rows=rows, W=W, tR=tR, kR=kR, front_level=fr, numax=numax)


def fit_exp(qs, fs):
    """least squares in log for f = q^a on points with q in (0.02, 1], f > 0; returns a, rms (log)."""
    q = np.concatenate(qs); f = np.concatenate(fs)
    m = (q > 0.02) & (f > 1e-3) & np.isfinite(f) & (q <= 1.0 + 1e-9)
    lq, lf = np.log(np.minimum(q[m], 1.0)), np.log(f[m])
    if np.sum(lq**2) < 1e-12:
        return np.nan, np.nan
    a = float(np.sum(lq * lf) / np.sum(lq**2))
    return a, float(np.sqrt(np.mean((lf - a * lq) ** 2)))


# ----------------------------------------------------------------------------------------- similarity
def _F(q, a, floor):
    """shape law F(q_hat) = floor + (1 - floor) q_hat^a."""
    return floor + (1.0 - floor) * np.clip(q, 0.0, 1.0) ** a


def _split(cand):
    """'sfrac+0.3' -> ('sfrac', 0.3)."""
    if cand and "+" in cand:
        c, fl = cand.split("+")
        return c, float(fl)
    return cand, 0.0


def _laws(kind, xi, f, w, S, a, cand, kprof=None):
    """F(q_hat) on the similarity grid."""
    cand, floor = _split(cand)
    tau = S * w
    wt = xi if kind == "round_jet" else np.ones_like(xi)
    if cand == "uniform":
        return np.ones_like(xi)
    if cand == "tau":
        q = np.abs(tau) / np.abs(tau).max()
    elif cand == "defect":
        q = f.copy()
    elif cand in ("sfrac", "gam"):
        I = cumw(xi, np.abs(tau), wt)
        be = I[-1] - I
        q = be / be[0] if cand == "sfrac" else np.minimum(1.0, be / be[np.argmax(np.abs(tau))])
    elif cand == "k":
        q = kprof(xi)
    return _F(q, a, floor)


def sim_jetwake(kind, cand, a, lam=0.1, L=6.0, n=3001, iters=20000, kprof=None, shape=None, tol=1e-10, rx=0.3):
    """S of the plane jet / round jet / plane wake with nu_t = lam W sqrt(tau_R) F(q_hat).
    The similarity equations of sigma.similarity (f' = -S w/N, f(0) = 1, f(1) = 1/2 fixes S), solved by a
    relaxed Picard iteration on f and N together (vectorised quadrature instead of shooting)."""
    xi = np.linspace(0.0, L, n)
    j = kind == "round_jet"
    one = np.ones(n)
    f = np.exp(-np.log(2) * xi**2)
    N = np.full(n, 0.02)
    S_old = None
    for it in range(iters):
        I = cumw(xi, f, xi if j else one)
        if kind == "plane_jet":
            w = 0.5 * I * f
        elif kind == "round_jet":
            w = I * f / np.maximum(xi, 1e-12)
        else:
            w = xi * f
        G = cumw(xi, w / N, one)
        S = 0.5 / np.interp(1.0, xi, G)
        fn = np.maximum(1.0 - S * G, 0.0)
        Wr, tR = SG.region_scale(xi, S * w, mirror=not j, r=(xi if j else None))
        F = shape(xi) if shape is not None else _laws(kind, xi, f, w, S, a, cand, kprof)
        Nn = np.maximum(lam * Wr * np.sqrt(tR) * F, 1e-6 * lam * Wr * np.sqrt(tR))
        f = (1 - rx) * f + rx * fn
        N = np.exp((1 - rx) * np.log(N) + rx * np.log(Nn))
        if S_old is not None and abs(S / S_old - 1) < tol and np.max(np.abs(fn - f)) < 1e-9:
            break
        S_old = S
    xf = float(xi[np.argmax(f <= 1e-8)]) if (f <= 1e-8).any() else L     # finite front (f = 0)
    return S / lam**2, dict(conv=it < iters - 1, W=Wr, tR=tR, N0=float(N[0]), iters=it, xfront=xf,
                            S_drift=0.0 if S_old is None else abs(S / S_old - 1))


def sim_mixing(cand, a, lam=0.1, L=1.0, n=4001, iters=20000, kprof=None, shape=None):
    """Linearised (r-independent) mixing layer: (N g')' = -eta g', S = eta_.9 - eta_.1."""
    eta = np.linspace(-L, L, n); h = eta[1] - eta[0]
    N = np.full(n, 0.01)
    S_old = None
    for it in range(iters):
        E = cumw(eta, eta / N, np.ones(n)); E -= E[n // 2]
        tauh = np.exp(-E)                              # N g' up to a constant
        gp = tauh / N
        C = 1.0 / np.trapezoid(gp, eta)
        gp *= C; tauh *= C
        g = cumw(eta, gp, np.ones(n))
        S = np.interp(0.9, g, eta) - np.interp(0.1, g, eta)
        tR = tauh.max(); Wr = np.trapezoid(tauh, eta) / tR
        if shape is not None:
            F = shape((eta - np.interp(0.5, g, eta)) / S)
        elif cand == "uniform":
            F = np.ones(n)
        else:
            cb, floor = _split(cand)
            if cb == "tau":
                q = tauh / tR
            elif cb == "defect":
                q = 2 * np.minimum(g, 1 - g)
            elif cb in ("sfrac", "gam"):
                I = cumw(eta, tauh, np.ones(n)); left, right = I, I[-1] - I
                be = np.minimum(left, right)
                q = be / (0.5 * I[-1]) if cb == "sfrac" else np.minimum(1.0, be / be[np.argmax(tauh)])
            elif cb == "k":
                q = kprof((eta - np.interp(0.5, g, eta)) / S)
            F = _F(q, a, floor)
        Nn = np.maximum(lam * Wr * np.sqrt(tR) * F, 1e-9 * lam * Wr * np.sqrt(tR))
        N = np.exp(0.5 * np.log(N) + 0.5 * np.log(Nn))
        if S_old is not None and abs(S / S_old - 1) < 1e-10 and it > 20:
            break
        S_old = S
    return S / lam**2, dict(conv=it < iters - 1, W=Wr, tR=tR)


# ------------------------------------------------------------------------------------------------- main
def main():
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    loaders = [INV.load_plane_jet, INV.load_round_jet, INV.load_mixing_layer, INV.load_wall_jet, INV.load_bl,
               INV.load_apg]
    profs = [p for L_ in loaders for p in L_()]
    emit("RESULT 58, STAGE A (data only).  Part 1: shape of nu_t/nu_max on the outward branch of each region")
    emit(f"front = outermost |uv| = {FRONT:g} tau_R where reached, else {INV.EDGE_FRAC:g} (marked *)")
    emit()
    by = {}
    DS = {}
    for p in profs:
        d = data_shape(p)
        if d is None:
            continue
        key = (p["cls"], p["case"])
        DS[key] = d
        by.setdefault(p["cls"], []).append(d)
    # positions table
    emit("1a. nu_t/nu_max against distance from the front in units of W (stress-weighted size)")
    pos = (0.05, 0.1, 0.2, 0.3, 0.5, 0.75)
    emit(f"  {'flow':46s} " + " ".join(f"{'d/W=' + str(v):>9s}" for v in pos) + "   kR/tauR")
    for (c, case), d in DS.items():
        vals = []
        for v in pos:
            xs = [np.interp(v, r["dfront"][::-1], r["f"][::-1], left=np.nan, right=np.nan) for r in d["rows"]]
            xs = [x for x in xs if np.isfinite(x)]
            vals.append(np.mean(xs) if xs else np.nan)
        star = "*" if any(lv != FRONT for lv in d["front_level"].values()) else " "
        emit(f"  {c + ' ' + case[:34]:46s}{star}" + " ".join(f"{x:9.2f}" for x in vals) +
             f"   {d['kR'] / d['tR']:.2f}")
    emit()
    # candidate tables
    emit("1b. nu_t/nu_max at q_hat = 0.75 / 0.5 / 0.25 / 0.1 (outward branch), and the exponent a of q_hat^a"
         " (rms of log f)")
    fits = {}
    for cand in CANDS:
        emit(f"  candidate {cand}:")
        for (c, case), d in DS.items():
            if cand == "k" and d["rows"][0]["k"] is None:
                continue
            vals = []
            for qv in (0.75, 0.5, 0.25, 0.1):
                xs = []
                for r in d["rows"]:
                    q = r[cand]; o = np.argsort(q)
                    if q.min() <= qv <= q.max():
                        xs.append(np.interp(qv, q[o], r["f"][o]))
                vals.append(np.mean(xs) if xs else np.nan)
            a, rms = fit_exp([r[cand] for r in d["rows"]], [r["f"] for r in d["rows"]])
            fits[(cand, c, case)] = (a, rms)
            emit(f"    {c + ' ' + case[:34]:46s} " + " ".join(f"{x:6.2f}" for x in vals) +
                 f"   a {a:5.2f} rms {rms:5.2f}")
        # class-mean exponents
        line = "    class mean a:"
        for c in ("plane_jet", "round_jet", "mixing_layer", "wall_jet", "bl_zpg", "bl_apg"):
            aa = [v[0] for k_, v in fits.items() if k_[0] == cand and k_[1] == c]
            if aa:
                line += f"  {c} {np.mean(aa):.2f}"
        emit(line)
        free = [v for k_, v in fits.items() if k_[0] == cand and k_[1] in ("plane_jet", "round_jet", "mixing_layer")]
        allc = [v for k_, v in fits.items() if k_[0] == cand]
        cm = {}
        for k_, v in fits.items():
            if k_[0] == cand:
                cm.setdefault(k_[1], []).append(v[0])
        cms = [np.mean(v) for v in cm.values() if np.isfinite(np.mean(v))]
        emit(f"    spread of class-mean a: max-min = {max(cms) - min(cms):.2f}; mean rms (all) = "
             f"{np.nanmean([v[1] for v in allc]):.2f}; free-shear pooled a = {np.nanmean([v[0] for v in free]):.2f}")
        OUT[f"fit_{cand}"] = {f"{k_[1]}|{k_[2]}": v for k_, v in fits.items() if k_[0] == cand}
    emit()

    # ---------------------------------------------------------------------------------------- Part 2
    emit("Part 2: similarity shooting with nu_t = Lambda W sqrt(tau_R) q_hat^a;  C = S/Lambda^2;"
         " ratios Lambda-independent")
    emit("  check (uniform nu_t, R56 closed form 18.3 / 8.09 / 7.77 / 6.42):")
    base = {}
    for kind in ("plane_jet", "round_jet", "plane_wake"):
        base[kind] = sim_jetwake(kind, "uniform", 0.0, L=(12.0 if kind == "round_jet" else 8.0), n=4001)[0]
    base["mixing"] = sim_mixing("uniform", 0.0)[0]
    emit("    " + "  ".join(f"{k_} {v:.2f}" for k_, v in base.items()))
    # measured k profiles in the similarity coordinate
    pj = DS[("plane_jet", "Gutmark & Wygnanski 1976")]; rj = [d for k_, d in DS.items() if k_[0] == "round_jet"][0]
    ml = [d for k_, d in DS.items() if k_[0] == "mixing_layer"][0]

    def prof_fn(d, field, sym=True, plateau=False):
        """field (k or f) against distance from the centre in units of yref (jets: y_1/2; ML: y.1-y.9)."""
        xs, vs = [], []
        for r in d["rows"]:
            xs.append((r["y"] - r["center"]) / r["yref"] * (1 if sym else 1)); vs.append(r[field])
        if sym:
            x = np.abs(np.concatenate(xs)); v = np.concatenate(vs)
            o = np.argsort(x)
            xg = np.linspace(0, x.max(), 300)
            vg = np.interp(xg, x[o], v[o])
            vg = savgol_filter(vg, 31, 2)
            v0 = vg[0]
            vn = vg / (np.median(vg[(xg >= 0.5) & (xg <= 1.5)]) if plateau else max(vg.max(), 1e-12))
            return lambda s: np.clip(np.interp(np.abs(s), xg, vn, right=vn[-1]), 0, 1.5)   # held beyond the data
        x = np.concatenate(xs); v = np.concatenate(vs); o = np.argsort(x)
        return lambda s: np.clip(np.interp(s, x[o], v[o] / v.max(), left=0.0, right=0.0), 0, 1)

    kfun = {"plane_jet": prof_fn(pj, "k"), "round_jet": prof_fn(rj, "k")}
    kml = prof_fn(ml, "k", sym=False)
    # the mixing-layer data centre is the stress peak; shift to g = 0.5 is small (shape in units of y.1-y.9)
    ratios = {}
    beta = {"plane_jet": pj["kR"] / pj["tR"], "round_jet": rj["kR"] / rj["tR"], "mixing": ml["kR"] / ml["tR"]}
    wkR = INV.load_wake(0.085)[0]["kR"]
    beta["plane_wake"] = wkR / (0.515 * 0.085)          # W&M peak k / momentum-balance peak stress (R51)
    bw, br = beta["plane_wake"] / beta["plane_jet"], beta["round_jet"] / beta["plane_jet"]
    emit()
    emit("  F(q_hat) = floor + (1 - floor) q_hat^a; '+0.3' = floor 0.3 (the boundary layers' measured nu_t/nu_max"
         " at the front)")
    emit("  xf = finite front of the solution (f = 0) in y_1/2 for plane jet / wake ('-' = none inside 8 y_1/2);"
         " data fronts (1% stress) at 2.2-2.5 y_1/2.")
    emit("  admissible = no front inside 1.8 y_1/2.  ratios_k = with velocity scale sqrt(k_R) (data k_R/tau_R)")
    emit(f"  {'law':12s} {'a':>5s} {'C_pj':>7s} {'C_rj':>7s} {'C_wk':>7s} {'C_ml':>7s} {'wake/jet':>9s} "
         f"{'round/pl':>9s} {'xf_pj':>6s} {'xf_wk':>6s} adm  {'wj_k':>5s} {'rp_k':>5s}  [S with plane jet 0.105: rj wk ml]")
    fmt_x = lambda v: "     -" if v >= 7.9 else f"{v:6.2f}"
    scan = [("uniform", 0.0)] + [(c, a) for c in ("tau", "defect", "sfrac", "gam") for a in (0.25, 0.5, 0.75, 1.0)] + \
        [(c, a) for c in ("sfrac+0.3", "gam+0.3") for a in (0.5, 1.0, 2.0)] + [("k", a) for a in (0.5, 1.0, 2.0)]
    for cand, a in scan:
        C, X = {}, {}
        for kind in ("plane_jet", "round_jet", "plane_wake"):
            if cand == "k" and kind == "plane_wake":
                C[kind], X[kind] = np.nan, np.nan
                continue
            c_, info = sim_jetwake(kind, cand, a, kprof=kfun.get(kind), L=(12.0 if kind == "round_jet" else 8.0),
                                   n=4001, iters=8000)
            C[kind], X[kind] = c_, info["xfront"]
        C["mixing"] = sim_mixing(cand, a, kprof=kml)[0]
        wj, rp = C["plane_wake"] / C["plane_jet"], C["round_jet"] / C["plane_jet"]
        lam2 = 0.105 / C["plane_jet"]
        adm = (X["plane_jet"] >= 1.8) and (not np.isfinite(X["plane_wake"]) or X["plane_wake"] >= 1.8) and \
            X["round_jet"] >= 1.8
        ratios[(cand, a)] = dict(C=C, wake_jet=wj, round_plane=rp, xfront=X, admissible=bool(adm),
                                 wake_jet_k=wj * bw, round_plane_k=rp * br)
        ok = ("W" if RANGES["wake_jet"][0] <= wj <= RANGES["wake_jet"][1] else "-") + \
             ("R" if RANGES["round_plane"][0] <= rp <= RANGES["round_plane"][1] else "-")
        emit(f"  {cand:12s} {a:5.2f} {C['plane_jet']:7.2f} {C['round_jet']:7.2f} {C['plane_wake']:7.2f} "
             f"{C['mixing']:7.2f} {wj:9.2f} {rp:9.2f} {fmt_x(X['plane_jet'])} {fmt_x(X['plane_wake']) if np.isfinite(X['plane_wake']) else '   n/a'}"
             f" {'yes' if adm else 'NO '} {ok} {wj * bw:5.2f} {rp * br:5.2f}  [{lam2 * C['round_jet']:.3f} "
             f"{lam2 * C['plane_wake']:.3f} {lam2 * C['mixing']:.3f}]")
    emit("  (W / R after adm: wake/jet in 0.55-1.05 / round/plane in 0.82-1.0, velocity scale sqrt(tau_R))")
    emit(f"  data k_R/tau_R: " + "  ".join(f"{k_} {v:.2f}" for k_, v in beta.items()) +
         f"  -> sqrt(k_R) multiplies wake/jet by {bw:.2f} and round/plane by {br:.2f}")
    adm = [v for v in ratios.values() if v["admissible"]]
    emit(f"  over the ADMISSIBLE laws: wake/jet {min(v['wake_jet'] for v in adm):.2f}-{max(v['wake_jet'] for v in adm if np.isfinite(v['wake_jet'])):.2f}"
         f" (sqrt(k_R): {min(v['wake_jet_k'] for v in adm):.2f}-{max(v['wake_jet_k'] for v in adm if np.isfinite(v['wake_jet_k'])):.2f}),"
         f" round/plane {min(v['round_plane'] for v in adm):.2f}-{max(v['round_plane'] for v in adm):.2f}"
         f" (sqrt(k_R): {min(v['round_plane_k'] for v in adm):.2f}-{max(v['round_plane_k'] for v in adm):.2f})")
    both = [k_ for k_, v in ratios.items() if v["admissible"] and RANGES["wake_jet"][0] <= v["wake_jet"] and
            RANGES["round_plane"][0] <= v["round_plane"] <= RANGES["round_plane"][1]]
    emit(f"  admissible laws meeting BOTH ratios: {both if both else 'none'}")
    OUT["ratios"] = {f"{k_[0]}|{k_[1]}": v for k_, v in ratios.items()}

    # measured nu_t shapes inserted directly (wake: uniform, as its Gaussian data imply)
    emit()
    emit("  measured nu_t/nu_max(y/y_1/2) inserted directly (amplitude Lambda W sqrt(tau_R)); wake uniform:")
    shp = {"plane_jet": prof_fn(pj, "f"), "round_jet": prof_fn(rj, "f")}
    Cd = {k_: sim_jetwake(k_, None, None, shape=shp[k_], L=(12.0 if k_ == "round_jet" else 8.0), n=4001)[0]
          for k_ in ("plane_jet", "round_jet")}
    Cd["plane_wake"] = base["plane_wake"]
    Cd["mixing"] = sim_mixing(None, None, shape=prof_fn(ml, "f", sym=False))[0]
    emit("    C: " + "  ".join(f"{k_} {v:.2f}" for k_, v in Cd.items()) +
         f"   wake/jet {Cd['plane_wake'] / Cd['plane_jet']:.2f}  round/plane {Cd['round_jet'] / Cd['plane_jet']:.2f}")
    shp2 = {"plane_jet": prof_fn(pj, "f", plateau=True), "round_jet": prof_fn(rj, "f", plateau=True)}
    Cp = {k_: sim_jetwake(k_, None, None, shape=shp2[k_], L=(12.0 if k_ == "round_jet" else 8.0), n=4001)[0]
          for k_ in ("plane_jet", "round_jet")}
    emit("    the same with nu_max = the median over 0.5-1.5 y_1/2 (the plateau; the jets' nu_t inside 0.5 y_1/2 is"
         " 0/0 and uncertain):")
    emit(f"    C: plane_jet {Cp['plane_jet']:.2f}  round_jet {Cp['round_jet']:.2f}   wake/jet "
         f"{Cd['plane_wake'] / Cp['plane_jet']:.2f}  round/plane {Cp['round_jet'] / Cp['plane_jet']:.2f}")
    OUT["measured_shape_plateau"] = Cp

    # grid and domain check of the similarity numbers
    emit()
    emit("  grid/domain check (n 4001 -> 8001, L x 1.5): C_pj / C_rj / C_wk / C_ml and the two ratios")
    for cand, a in (("uniform", 0.0), ("sfrac", 0.25), ("gam", 0.25), ("sfrac+0.3", 1.0), ("tau", 0.5)):
        line = f"    {cand:10s} {a:4.2f}:"
        for n_, sc in ((4001, 1.0), (8001, 1.5)):
            C = {k_: sim_jetwake(k_, cand, a, L=(12.0 if k_ == "round_jet" else 8.0) * sc, n=n_, iters=8000)[0]
                 for k_ in ("plane_jet", "round_jet", "plane_wake")}
            C["mixing"] = sim_mixing(cand, a, L=1.0 * sc, n=n_)[0]
            line += (f"   [{C['plane_jet']:.3f} {C['round_jet']:.3f} {C['plane_wake']:.3f} {C['mixing']:.3f}"
                     f" | {C['plane_wake'] / C['plane_jet']:.3f} {C['round_jet'] / C['plane_jet']:.3f}]")
        emit(line)

    # why the wake/jet ratio does not move: the local quantities are nearly the same functions of y/y_1/2
    emit()
    emit("  plane jet vs plane wake, uniform-nu_t solutions: candidate q_hat at y/y_1/2 = 0.5 / 1.0 / 1.5 / 2.0")
    sols = {}
    for kind in ("plane_jet", "plane_wake"):
        xi = np.linspace(0, 8.0, 4001)
        f = 1 / np.cosh(0.8814 * xi) ** 2 if kind == "plane_jet" else np.exp(-np.log(2) * xi**2)
        I = cumw(xi, f, np.ones_like(xi))
        w = 0.5 * I * f if kind == "plane_jet" else xi * f
        sols[kind] = (xi, f, w)
    for cand in ("tau", "defect", "sfrac", "gam"):
        line = f"    {cand:7s}"
        for kind in ("plane_jet", "plane_wake"):
            xi, f, w = sols[kind]
            q = _laws(kind, xi, f, w, 1.0, 1.0, cand)
            line += f"  {kind} " + " ".join(f"{np.interp(v, xi, q):.2f}" for v in (0.5, 1.0, 1.5, 2.0))
        emit(line)
    OUT["measured_shape"] = Cd
    OUT["kR_tauR"] = beta
    Path(__file__).with_suffix(".log").write_text("\n".join(LOG) + "\n")
    Path(__file__).with_suffix(".json").write_text(json.dumps(OUT, indent=1, default=float))


if __name__ == "__main__":
    main()
