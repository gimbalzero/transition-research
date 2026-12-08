"""Result 41: turbulence history as the missing free-shear input (src/turbmom/freeshear.py:
symmetric_history, mixing_layer_history; src/turbmom/walljet.py: march(history=...)).

HYPOTHESIS (Result 36): a jet half and a wake half have the same stress-region layout, so every
local rule gives S_wake/S_plane_jet = 0.37-0.40 against 0.71-0.98 measured. The missing input may
be the history of the turbulence (wake turbulence made upstream and carried; jet turbulence
self-produced while nu_t grows downstream).

RULES, fixed before any free-shear history case was solved. Equilibrium = the principle's
free-shear reading (Result 18): l = kappa H(edges), edges at c x the 1% point, nu_eq = l^2|dU/dy|
(round jet: pipe axis factor q = 0.352, also shown with q = 0). A carried quantity relaxes toward
its equilibrium ALONG THE MEAN FLOW ONLY (no transverse diffusion), so every parallel wall flow
(channel, pipe, Couette, open channel, CP) is the local principle exactly:
    U dq/dx + V dq/dy = (q_eq - q)/T,   T = lam l / u_T
  H-nu     q = nu_t,  u_T = sqrt(nu_t |dU/dy|)      Result 14's lag, lam = 9.61 (one BL station)
  H-sigma  q = sigma (stress-like intensity), D sigma/Dt = nu_t S^2 - sigma^(3/2)/(lam l),
           nu_t = l sqrt(sigma), lam = 1: production from the principle's own nu_t S^2, dissipation
           fixed so that the equilibrium is the principle (no new constant)
  Wall jet: the same equation over the whole layer, equilibrium = the principle unchanged
           (src/turbmom/walljet.py, as Results 18/36), marched at dx = 0.01 and 0.005 y_1/2.
ZERO NEW CONSTANTS: H-nu with lam = 9.61, H-sigma with lam = 1.
ONE CONSTANT: lam refitted for each reading on ONE designated case, the PLANE JET, S = 0.105
(midpoint of 0.10-0.11), designated before any other case was solved with history; then frozen
for round jet, wake, mixing layer and wall jet.
AMENDMENT (made on the designated plane jet only, before any other case was solved): with u_T
taken from the carried quantity alone, non-turbulent entrained fluid (q = 0) is an absorbing state,
the front is non-unique and the fixed-point iteration cycles. Result 14's literal form has
tau = (nu + nu_t)|dU/dy|, i.e. a molecular seed; it is kept here, u_T^2 = (nu + nu_t)|dU/dy| ('nu')
or sigma + nu|dU/dy| ('sigma'), with Re = U_s y_1/2/nu = 1e4 (sensitivity 1e3 and 1e5 reported).
The wall-jet march uses its own nu (Re_m = 5000 at the start).
POST-HOC VARIANT (added after the calibration scan on the plane jet, before any held-out solve):
  H-sigma 9.61: the sigma reading with Result 14's lam = 9.61 (zero new constants; selected by
  looking at the designated case only, so it is equivalent to a one-constant fit there).
Also tried (no solve needed, verified numerically): Result 35's imported stress (C = 2.578) as the
transport ingredient. In a jet or wake the two halves are mirror images and a mixing layer is one
region, so sigma - sigma_self = 0 identically and Result 18 is recovered unchanged.

Measured S: plane jet 0.10-0.11, round jet 0.086-0.102, plane wake 0.075-0.103 (body dependent),
mixing layer 0.06-0.11 (0.069 at r = 0.6), wall jet 0.073-0.081 with y_m/y_1/2 = 0.13-0.17.
    python validation/turbmom_freeshear_history.py -> .log  (about an hour on 4 cores)
"""
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.freeshear import (symmetric_history, mixing_layer_history, LAM_LAG_BL, lam_edges,  # noqa: E402
                               KAPPA, C_EDGE)
from turbmom import walljet  # noqa: E402
from turbmom import nonlocal_stress as NL  # noqa: E402

FLOWS = [("plane_jet", 0.0, "plane jet"), ("round_jet", 0.352, "round jet (q=0.352)"),
         ("round_jet", 0.0, "round jet (q=0)"), ("plane_wake", 0.0, "plane wake")]
MEAS = {"plane jet": (0.10, 0.11), "round jet (q=0.352)": (0.086, 0.102), "round jet (q=0)": (0.086, 0.102),
        "plane wake": (0.075, 0.103), "mixing layer r=0": (0.06, 0.11), "mixing layer r=0.6": (0.06, 0.11),
        "mixing layer r=0.9": (0.06, 0.11), "wall jet": (0.073, 0.081)}
S_DESIGNATED = 0.105                 # plane jet, the one calibration case
ZERO = {"nu": LAM_LAG_BL, "sigma": 1.0}
RE = 1e4                             # molecular seed of u_T (Result 14's (nu + nu_t)|dU/dy|); 1e3 / 1e5 as sensitivity


def err(name, S):
    lo, hi = MEAS[name]
    return 0.0 if lo <= S <= hi else 100 * (S / hi - 1 if S > hi else S / lo - 1)


import os, pickle, hashlib  # noqa: E402
_CACHE = os.environ.get("TURBMOM_CACHE")            # optional: directory to keep finished solves


def cached(fn):
    def w(a):
        if not _CACHE:
            return fn(a)
        k = Path(_CACHE) / (fn.__name__ + hashlib.md5(repr(a).encode()).hexdigest() + ".pkl")
        if k.exists():
            return pickle.loads(k.read_bytes())
        out = fn(a); k.parent.mkdir(parents=True, exist_ok=True); k.write_bytes(pickle.dumps(out))
        return out
    w.__name__ = w.__qualname__ = fn.__name__
    return w


def job_sym(a):
    hist, lam, kind, q, Re = a
    r = symmetric_history(kind, hist, lam, q=q, Re=Re)
    i = lambda x: float(np.interp(x, r["xi"], r["R"]))
    return a, dict(S=r["S"], conv=r["converged"], it=r["iters"], R0=i(0.1), R1=i(1.0), R15=i(1.5),
                   spread=r["S_spread"])


job_sym = cached(job_sym)


def job_ml(a):
    hist, lam, rr, Re = a
    m = mixing_layer_history(hist, lam, rr, Re=Re)
    Rm = np.nanmedian(m["R"][np.abs(m["eta"]) < 0.25 * m["eta"].max() * (1 - rr) / (1 + rr) / 0.43])
    return a, dict(S=m["S"], conv=m["converged"], Rmid=float(Rm))


job_ml = cached(job_ml)


def job_wj(a):
    history, dxf = a
    y = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
    yh0, ym0 = 5e3, 800.0
    u0 = np.where(y < ym0, (y / ym0) ** (1 / 7), np.exp(-np.log(2) * ((y - ym0) / (yh0 - ym0)) ** 2))
    try:
        h, _ = walljet.march(y, u0, 6e5, dx_frac=dxf, nrec=80, history=history)
    except Exception as e:                                       # report, do not hide
        return a, dict(S=np.nan, ym=np.nan, ok=False, cf=np.nan, msg=str(e)[:60])
    x = np.array([b["x"] for b in h]); yh = np.array([b["yh"] for b in h]); k = x > x[-1] / 2
    M = np.array([b["M"] for b in h])
    ok = bool(np.all(np.diff(M[5:]) < 1e-3 * M[5:-1]))
    return a, dict(S=float(np.polyfit(x[k], yh[k], 1)[0]), ym=h[-1]["ym"] / h[-1]["yh"], ok=ok,
                   cf=h[-1]["cf"], msg="")


job_wj = cached(job_wj)


def calibrate(hist):
    """lam such that the plane jet has S = 0.105 (designated case), at Re = RE."""
    scan = []
    def g(L):
        Sv = symmetric_history("plane_jet", hist, L, Re=RE)["S"]; scan.append((L, Sv)); return Sv - S_DESIGNATED
    grid = [0.1, 0.3, 1.0, 3.0, 9.61, 30.0, 100.0]
    vals = []
    for L in grid:
        vals.append(g(L))
        if len(vals) > 1 and vals[-1] * vals[-2] < 0:
            break
    k = [i for i in range(1, len(vals)) if vals[i] * vals[i - 1] < 0]
    lf = brentq(g, grid[k[0] - 1], grid[k[0]], xtol=2e-3, rtol=1e-3) if k else None
    return sorted(scan), lf


def import_check():
    """Result 35's excess on a symmetric plane-jet layer (two mirror halves): max |sigma - sigma_self|."""
    r = symmetric_history("plane_jet", "nu", 0.0)
    xi, f = r["xi"], r["f"]
    F = np.concatenate([[0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(xi))])
    tau = 0.5 * r["S"] * F * f
    y = np.concatenate([-xi[:0:-1], xi]); t = np.concatenate([tau[:0:-1], tau])
    lg = lam_edges(y, r["xe"], KAPPA, "edges")
    j0 = len(xi) - 1
    ex, sig = NL.excess(y, np.abs(t), lg, 2.578, [(0, j0), (j0, len(y) - 1)])
    return float(np.max(np.abs(ex))), float(np.max(sig))


if __name__ == "__main__":
    lines = []

    def emit(s=""):
        lines.append(s); print(s, flush=True)

    emit("Result 41: turbulence history (advection-only memory) on the Result 18 edge length")
    exm, sgm = import_check()
    emit(f"Check: Result 35 imported stress on a plane jet (C = 2.578): max|sigma - sigma_self| = {exm:.1e} "
         f"(max sigma {sgm:.3f}) -> identical to Result 18 in jets/wakes; a mixing layer is one region (exactly 0).")

    # ---- one-constant calibration on the plane jet (designated), for each reading
    lam_fit = {}
    with Pool(2) as pool:
        cal = pool.map(calibrate, ["nu", "sigma"])
    for hist, (scan, lf) in zip(("nu", "sigma"), cal):
        for L, Sv in scan:
            emit(f"  calibration scan {hist:5s} lam = {L:7.3f}: S_plane_jet = {Sv:.4f}")
        lam_fit[hist] = lf
        emit(f"  -> {hist}: lam fitted on the plane jet = "
             + (f"{lf:.3f}" if lf else "none (S = 0.105 not reachable for lam in 0.1-100)"))

    variants = [("H-nu", "nu", ZERO["nu"]), ("H-sigma", "sigma", ZERO["sigma"])]
    variants += [(f"H-{h} fit", h, lam_fit[h]) for h in ("nu", "sigma") if lam_fit[h]]
    # POST HOC (added after the plane-jet calibration scan showed sigma at lam = 9.61 gives S = 0.097,
    # before any other case was solved with history): the sigma reading with Result 14's memory,
    # zero new constants
    variants += [("H-sigma 9.61", "sigma", LAM_LAG_BL)]
    zero = [(h, L) for vn, h, L in variants if "fit" not in vn]
    with Pool(4) as pool:
        sym = dict(pool.map(job_sym, [(h, L, k, q, RE) for _, h, L in variants for k, q, _ in FLOWS]
                            + [(h, L, k, q, re) for h, L in zero for k, q, _ in FLOWS for re in (1e3, 1e5)]))
        ml = dict(pool.map(job_ml, [(h, L, rr, RE) for _, h, L in variants for rr in (0.0, 0.6, 0.9)]
                           + [(h, L, 0.6, re) for h, L in zero for re in (1e3, 1e5)]))
        wj = dict(pool.map(job_wj, [(None, d) for d in (0.01, 0.005)]
                           + [((h, L), d) for _, h, L in variants for d in (0.01, 0.005)]))

    base = {"plane jet": 0.1814, "round jet (q=0.352)": 0.1240, "round jet (q=0)": 0.2160, "plane wake": 0.0695,
            "mixing layer r=0": 0.0713, "mixing layer r=0.6": 0.0655, "mixing layer r=0.9": 0.0657}
    names = [lab for _, _, lab in FLOWS] + ["mixing layer r=0", "mixing layer r=0.6", "mixing layer r=0.9", "wall jet"]
    table = {}
    for vn, h, L in variants:
        col = {}
        for k, q, lab in FLOWS:
            col[lab] = sym[(h, L, k, q, RE)]
        for rr in (0.0, 0.6, 0.9):
            col[f"mixing layer r={rr:g}"] = ml[(h, L, rr, RE)]
        col["wall jet"] = wj[((h, L), 0.005)]
        table[vn] = col
    w0 = wj[(None, 0.005)]
    emit()
    emit("Predicted S (error outside the measured range); 'R18' = Result 18 (no history); lam per column")
    hdr = f"{'flow':22s}{'measured':>12s}{'R18':>16s}" + "".join(f"{vn:>18s}" for vn, _, _ in variants)
    emit(hdr)
    emit(f"{'lam':22s}{'':12s}{'-':>16s}" + "".join(f"{L:18.3f}" for _, _, L in variants))
    for n in names:
        b = w0["S"] if n == "wall jet" else base[n]
        row = f"{n:22s}{MEAS[n][0]:.3f}-{MEAS[n][1]:.3f}{b:9.4f} ({err(n, b):+4.0f}%)"
        for vn, _, _ in variants:
            d = table[vn][n]; s = d["S"]
            flag = "" if d.get("conv", d.get("ok", True)) else "*"
            row += (f"{'fails':>18s}" if not np.isfinite(s) else f"{s:10.4f}{flag:1s}({err(n, s):+4.0f}%)")
        emit(row)
    emit("(* = not converged / momentum not conserved in the march; see detail)")
    emit()
    emit("Ratios (measured: wake/plane jet 0.71-0.98; round/plane jet 0.82-1.0):")
    emit(f"  R18          wake/plane jet {base['plane wake'] / base['plane jet']:.2f}   round/plane jet "
         f"{base['round jet (q=0.352)'] / base['plane jet']:.2f} (q=0.352), {base['round jet (q=0)'] / base['plane jet']:.2f} (q=0)")
    for vn, _, _ in variants:
        c = table[vn]; pj = c["plane jet"]["S"]
        emit(f"  {vn:12s} wake/plane jet {c['plane wake']['S'] / pj:.2f}   round/plane jet "
             f"{c['round jet (q=0.352)']['S'] / pj:.2f} (q=0.352), {c['round jet (q=0)']['S'] / pj:.2f} (q=0)")
    emit()
    emit("Sensitivity to the molecular seed (zero-constant variants), S at Re = 1e3 / 1e4 / 1e5:")
    for vn, h, L in variants:
        if "fit" in vn or "9.61" in vn:
            continue
        for k, q, lab in FLOWS:
            emit(f"  {vn:8s} {lab:20s} " + " / ".join(f"{sym[(h, L, k, q, re)]['S']:.4f}" for re in (1e3, 1e4, 1e5)))
        emit(f"  {vn:8s} {'mixing layer r=0.6':20s} " + " / ".join(f"{ml[(h, L, 0.6, re)]['S']:.4f}" for re in (1e3, 1e4, 1e5)))
    emit()
    emit("History factor R = nu_t/nu_eq (xi = y/y_1/2 at 0.1 / 1.0 / 1.5; mixing layer: median over the core)")
    for vn, _, _ in variants:
        c = table[vn]
        emit(f"  {vn:12s} " + "  ".join(f"{lab}: {c[lab]['R0']:.2f}/{c[lab]['R1']:.2f}/{c[lab]['R15']:.2f}"
                                       for _, _, lab in FLOWS)
             + f"  ML r=0.6: {c['mixing layer r=0.6']['Rmid']:.2f}")
    emit()
    emit("Convergence (symmetric flows: outer fixed-point iterations; mixing layer: pseudo-time)")
    for vn, _, _ in variants:
        c = table[vn]
        emit(f"  {vn:12s} " + ", ".join(f"{lab} {c[lab]['it']} it, S spread {100 * c[lab]['spread']:.2f}%"
                                       f"{'' if c[lab]['conv'] else ' (stop test not met)'}"
                                       for _, _, lab in FLOWS)
             + ", ML " + "/".join("ok" if c[f"mixing layer r={rr:g}"]["conv"] else "NOT CONVERGED" for rr in (0, 0.6, 0.9)))
    emit()
    emit("Wall jet march detail (S = dy_1/2/dx over the last half; y_m/y_1/2 measured 0.13-0.17; ok = momentum not growing)")
    emit(f"{'history':18s}  dx=0.01: S    y_m/y_1/2 ok  Cf        dx=0.005: S   y_m/y_1/2 ok  Cf")
    for key, lab in [(None, "none (principle)")] + [((h, L), f"{vn} {L:.2f}") for vn, h, L in variants]:
        a, b = wj[(key, 0.01)], wj[(key, 0.005)]
        emit(f"{lab:18s}  {a['S']:8.4f}   {a['ym']:.3f}   {str(a['ok'])[0]}  {a['cf']:.2e}   "
             f"{b['S']:8.4f}   {b['ym']:.3f}   {str(b['ok'])[0]}  {b['cf']:.2e} {a['msg']}{b['msg']}")
    Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
