"""Result 74: transported k with the solution's own stress-weighted width as the length (rule, constants and pass
criteria committed in reports/turbmom_results/R74.md before any held-out solve).

    nu_t = C sqrt(k) W,  eps = C_D k^1.5 / W,  sigma_k = 1;  C, C_D fixed on the plane wake (S 0.085, sqrt(k)/u_s 0.38)
    round wake: sqrt(max k)/u0 = q imposed (disk 1.263, DNS 0.671)

Wakes and jets: sigma.similarity(closure="kl"), n 1001 / 2001. Mixing layer: sigma.mixing_layer_kl, n 2401 / 4801 +
Richardson. Per-class residual factor on c_L (nu_t x f, eps / f) to reach each measured central value.

    python3 -I validation/turbmom_r74_kwidth.py -> .log and .json alongside
"""
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, fsolve
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402

C0, CD0, SK = 0.1374, 0.8371, 1.0            # committed (R74.md)
S_PW, Q_PW = 0.085, 0.38                       # plane-wake calibration targets (R64)
Q_RW = {"disk": 1.13 * np.sqrt(1.25), "dns": 0.60 * np.sqrt(1.25)}
S_RW = {"disk": 0.679, "dns": 0.267}
DOM = {"plane_jet": 8.0, "round_jet": 20.0, "plane_wake": 8.0, "round_wake": 8.0}
NS = (1001, 2001)
MLN = (2401, 4801)
TARGET = {"plane_jet": (0.100, 0.110, 0.105), "round_jet": (0.086, 0.102, 0.094), "ml_rm": (0.014, 0.022, 0.018)}
SIM = dict(iters=3000, inner=100, tol=1e-10)


def kl(f=1.0, q=None):
    d = dict(C=C0 * f, CD=CD0 / f, sk=SK)
    if q is not None:
        d["q"] = q
    return d


def sim(kind, n, f=1.0, q=None, C=None, CD=None):
    k = kl(f, q)
    if C is not None:
        k.update(C=C, CD=CD)
    r = SG.similarity(kind, closure="kl", kl=k, L=DOM[kind], n=n, **SIM)
    xi = r["xi"]; m = xi if kind in ("round_jet", "round_wake") else np.ones_like(xi)
    K, N, fp, W = r["K"], r["N"], r["fp"], r["W"]
    P = float(np.trapezoid(m * N * fp**2, xi)); E = float(np.trapezoid(m * k["CD"] * K**1.5 / W, xi))
    last = np.array([r["S"]])
    return dict(S=float(r["S"]), conv=bool(r["converged"]), iters=int(r["iters"]), drift=float(r["S_drift"]),
                qmax=float(np.sqrt(K.max())), qaxis=float(np.sqrt(K[0])), W=float(W), Peps=P / E,
                x01=float(r["x01"]))


def ml(r, n, f=1.0):
    o = SG.mixing_layer_kl(kl(f), r=r, n=n)
    return dict(S=float(o["S"]), rm=float(o["rm"]), conv=bool(o["converged"]), iters=int(o["iters"]),
                Smin=float(o["S_last_min"]), Smax=float(o["S_last_max"]), res=float(o["res"]), W=float(o["W"]),
                qmax=float(np.sqrt(o["K"].max()) / (1 - r)))


def rich(a, b):
    """Richardson (first-order upwind advection dominates: p = 1)."""
    return 2 * b - a


def calib(_=None):
    def F(z):
        C, CD = np.exp(z)
        r = sim("plane_wake", 2001, C=C, CD=CD)
        return [np.log(r["S"] / S_PW), np.log(r["qmax"] / Q_PW)]
    z = fsolve(F, np.log([0.135, 1.08]), xtol=1e-10)
    return [float(v) for v in np.exp(z)]


def factor(kind, n, target, q=None):
    g = lambda lf: np.log(sim(kind, n, np.exp(lf), q)["S"] / target)
    lo, hi = np.log(0.2), np.log(5.0)
    try:
        return float(np.exp(brentq(g, lo, hi, xtol=1e-6)))
    except ValueError:
        return float("nan")


def factor_ml(n, target, r=0.9):
    g = lambda lf: np.log(ml(r, n, np.exp(lf))["rm"] / target)
    try:
        return float(np.exp(brentq(g, np.log(0.2), np.log(5.0), xtol=1e-5)))
    except ValueError:
        return float("nan")


def run(job):
    t0 = time.time()
    k = job[0]
    try:
        if k == "cal":
            out = calib()
        elif k == "sim":
            out = sim(job[1], job[2], q=job[3])
        elif k == "ml":
            out = ml(job[1], job[2])
        elif k == "fac":
            out = factor(job[1], job[2], job[3], job[4])
        elif k == "facml":
            out = factor_ml(job[2], TARGET["ml_rm"][2], job[1])
        else:
            raise ValueError(k)
    except Exception as e:  # noqa: BLE001  (a failed solve is a result: reported)
        out = dict(error=repr(e)[:200])
    return job, out, time.time() - t0


if __name__ == "__main__":
    T0 = time.time()
    lines = []

    def emit(s=""):
        lines.append(s); print(s, flush=True)

    jobs = [("cal",)]
    jobs += [("ml", r, n) for r in (0.9, 0.6) for n in MLN]
    jobs += [("sim", kd, n, None) for kd in ("plane_wake", "plane_jet", "round_jet", "round_wake") for n in NS]
    jobs += [("sim", "round_wake", n, Q_RW[c]) for c in ("disk", "dns") for n in NS]
    jobs += [("fac", kd, n, TARGET[kd][2], None) for kd in ("plane_jet", "round_jet") for n in NS]
    jobs += [("fac", "round_wake", n, S_RW[c], Q_RW[c]) for c in ("disk", "dns") for n in NS]
    jobs += [("facml", 0.9, n) for n in MLN]
    R = {}; TT = {}
    with Pool(4) as pool:
        for job, out, dt in pool.imap_unordered(run, jobs):
            R[job] = out; TT[job] = dt
            print("done", job, f"{dt:.0f}s", flush=True)

    emit("RESULT 74: nu_t = C sqrt(k) W, eps = C_D k^1.5/W, W = int|tau|dy/max|tau| (one-sided; ML half), sigma_k 1")
    cal = R[("cal",)]
    emit(f"CALIBRATION (plane wake S {S_PW}, sqrt(k_max)/u_s {Q_PW}, n 2001): C {cal[0]:.6f}, C_D {cal[1]:.6f}"
         f" -> committed C {C0}, C_D {CD0}")
    emit()
    emit("SIMILARITY SOLVES (committed constants)")
    emit(f"{'case':22s} {'S n1001':>9s} {'S n2001':>9s} {'change':>7s} {'conv':>5s} {'sqrt(k)max/u_s':>14s} "
         f"{'axis':>6s} {'W/y_1/2':>8s} {'P/eps':>6s}")
    rows = [("plane_wake", None, "plane wake (cal.)"), ("plane_jet", None, "plane jet"), ("round_jet", None, "round jet"),
            ("round_wake", None, "round wake, no input"), ("round_wake", Q_RW["disk"], "round wake, disk q"),
            ("round_wake", Q_RW["dns"], "round wake, DNS q")]
    S2 = {}; OK = {}
    for kd, q, lab in rows:
        a, b = R[("sim", kd, NS[0], q)], R[("sim", kd, NS[1], q)]
        if "error" in a or "error" in b:
            emit(f"{lab:22s} error {a.get('error', '')} {b.get('error', '')}"); S2[lab] = float("nan"); OK[lab] = False
            continue
        ch = b["S"] / a["S"] - 1
        S2[lab] = b["S"]; OK[lab] = abs(ch) <= 0.02 and a["conv"] and b["conv"]
        emit(f"{lab:22s} {a['S']:9.4f} {b['S']:9.4f} {100 * ch:6.2f}% {str(a['conv'] and b['conv']):>5s} "
             f"{b['qmax']:14.3f} {b['qaxis']:6.3f} {b['W']:8.3f} {b['Peps']:6.3f}")
    emit()
    emit("MIXING LAYER (similarity in eta = y/x; r_m = (Uc/dU) d delta_m/dx; S = (Uc/dU) d(y09 - y01)/dx)")
    ML = {}
    for r in (0.9, 0.6):
        a, b = R[("ml", r, MLN[0])], R[("ml", r, MLN[1])]
        if "error" in a or "error" in b:
            emit(f"  r {r}: error {a.get('error', '')} {b.get('error', '')}"); ML[r] = None; continue
        rr = rich(a["rm"], b["rm"]); Sr = rich(a["S"], b["S"])
        ML[r] = dict(rm=rr, S=Sr, ch=b["rm"] / a["rm"] - 1, conv=a["conv"] and b["conv"])
        for n, o in zip(MLN, (a, b)):
            emit(f"  r {r} n {n}: S {o['S']:.5f}  r_m {o['rm']:.5f}  conv {o['conv']} iters {o['iters']} res {o['res']:.1e}"
                 f"  last S min/max {o['Smin']:.5f}/{o['Smax']:.5f}  W {o['W']:.4f}  sqrt(k)max/dU {o['qmax']:.3f}")
        emit(f"  r {r} Richardson: S {Sr:.5f}  r_m {rr:.5f}  (n2401 -> n4801 change {100 * ML[r]['ch']:.2f}%)")
    emit()
    emit("PASS CRITERIA (finest grid / Richardson; two grids within 2%)")
    c1 = OK["plane jet"] and 0.100 <= S2["plane jet"] <= 0.110
    c2 = OK["round jet"] and 0.086 <= S2["round jet"] <= 0.102
    c3 = ML[0.9] is not None and abs(ML[0.9]["ch"]) <= 0.02 and 0.014 <= ML[0.9]["rm"] <= 0.022
    rd, rn = S2["round wake, disk q"], S2["round wake, DNS q"]
    c4 = (OK["round wake, disk q"] and OK["round wake, DNS q"] and all(0.27 <= s <= 0.68 for s in (rd, rn))
          and all(2.6 <= s / S_PW <= 9.4 for s in (rd, rn)))
    emit(f"  1 plane jet S {S2['plane jet']:.4f} in 0.100-0.110: {c1}  (error vs 0.105: {100 * (S2['plane jet'] / 0.105 - 1):+.1f}%)")
    emit(f"  2 round jet S {S2['round jet']:.4f} in 0.086-0.102: {c2}  (error vs 0.094: {100 * (S2['round jet'] / 0.094 - 1):+.1f}%)")
    if ML[0.9] is not None:
        emit(f"  3 mixing layer r = 0.9 r_m {ML[0.9]['rm']:.4f} in 0.014-0.022: {c3}  (r = 0.6 S {ML[0.6]['S'] if ML[0.6] else float('nan'):.4f},"
             f" scorecard 0.06-0.11, reported)")
    emit(f"  4 round wake with q: disk S {rd:.4f} (own 0.679: {100 * (rd / 0.679 - 1):+.1f}%), DNS S {rn:.4f}"
         f" (own 0.267: {100 * (rn / 0.267 - 1):+.1f}%); round/plane {rd / S_PW:.2f} / {rn / S_PW:.2f}: {c4}")
    emit(f"     round wake without input: S {S2['round wake, no input']:.4f}, round/plane {S2['round wake, no input'] / S_PW:.2f}"
         f", sqrt(k)max/u0 {R[('sim', 'round_wake', NS[1], None)].get('qmax', float('nan')):.3f}")
    emit(f"  DECISIVE (1-4 all): {'PASS' if (c1 and c2 and c3 and c4) else 'FAIL'}")
    emit()
    emit("PER-CLASS RESIDUAL FACTOR on c_L (nu_t x f, eps / f; C, C_D fixed) to reach the measured central value")
    FAC = {}
    for lab, key in (("plane jet (0.105)", ("plane_jet", TARGET["plane_jet"][2], None)),
                     ("round jet (0.094)", ("round_jet", TARGET["round_jet"][2], None)),
                     ("round wake disk q (0.679)", ("round_wake", S_RW["disk"], Q_RW["disk"])),
                     ("round wake DNS q (0.267)", ("round_wake", S_RW["dns"], Q_RW["dns"]))):
        a = R[("fac", key[0], NS[0], key[1], key[2])]; b = R[("fac", key[0], NS[1], key[1], key[2])]
        FAC[lab] = (a, b)
        emit(f"  {lab:28s} n1001 {a:.4f}  n2001 {b:.4f}  ({100 * (b / a - 1):+.2f}%)")
    a, b = R[("facml", 0.9, MLN[0])], R[("facml", 0.9, MLN[1])]
    FAC["mixing layer r_m (0.018)"] = (a, b)
    emit(f"  {'mixing layer r_m (0.018)':28s} n2401 {a:.4f}  n4801 {b:.4f}  ({100 * (b / a - 1):+.2f}%)"
         f"  Richardson {rich(a, b):.4f}")
    emit("  (plane wake: 1 by construction)")
    emit()
    emit("TIMINGS (seconds per job)")
    for job in jobs:
        emit(f"  {str(job):60s} {TT[job]:7.1f} seconds")
    json.dump(dict(cal=cal, S=S2, ML={str(k): v for k, v in ML.items()}, FAC=FAC,
                   pass_=dict(c1=c1, c2=c2, c3=c3, c4=c4),
                   raw={str(k): v for k, v in R.items()}),
              open(Path(__file__).with_suffix(".json"), "w"), indent=1, default=float)
    Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
