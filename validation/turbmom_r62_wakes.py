"""Result 62: the axisymmetric wake as a blind discriminator (rule, predictions and criteria committed in
reports/turbmom_results/R62.md before any round-wake solve).

Closures exactly as published, no constant retuned: Result 41's H-sigma (lam 7.36, also 1 and 9.61), Results 50, 53,
54 (scorecard models), k-omega 2006 and free-shear Spalart-Allmaras; the principle (R18, local) as a reference.
Round and plane wake, in similarity form (n 1001 / 2001; H-sigma h 1e-3 / 5e-4) and marched in physical
coordinates (scorecard wake cross-check; plane dx 0.01 / 0.005, round dx 0.02 / 0.01).

    .venv/bin/python -I validation/turbmom_r62_wakes.py -> .log and .json alongside
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r62_jobs as J  # noqa: E402

NAMES = ("principle", "r50", "r53", "r54", "komega", "sa")
NS = (1001, 2001)
HS = (1e-3, 5e-4)
WDX = {False: (0.01, 0.005), True: (0.02, 0.01)}
BRACKET = 49.0                      # similarity S at the solver's bracket (50): no bounded solution


def fmt(r):
    if r is None or not np.isfinite(r.get("S", np.nan)):
        return "  failed"
    if r["S"] > BRACKET:
        return " unbound"
    return f"{r['S']:8.4f}"


def sim_ok(a, b):
    """declared: both grids meet the stop test or drift < 1% over the last 200 iterations, and agree within 2%"""
    good = lambda r: np.isfinite(r["S"]) and r["S"] < BRACKET and (r["conv"] or r["drift"] < 0.01)
    return good(a) and good(b) and abs(b["S"] / a["S"] - 1) <= 0.02


if __name__ == "__main__":
    lines = []

    def emit(s=""):
        lines.append(s); print(s, flush=True)

    jobs = [("sim", nm, k, n) for nm in NAMES for k in ("plane_wake", "round_wake") for n in NS]
    jobs += [("hsig", k, J.HSIG_LAM, h) for k in ("plane_wake", "round_wake") for h in HS]
    jobs += [("hsig", k, lam, HS[0]) for k in ("plane_wake", "round_wake") for lam in (1.0, 9.61)]
    jobs += [("wm", nm, ax, d) for nm in NAMES for ax in (False, True) for d in WDX[ax]]
    cost = {"wm": 0, "sim": 1, "hsig": 2}
    with Pool(4) as pool:
        R = dict(pool.imap_unordered(J.run, sorted(jobs, key=lambda j: (cost[j[0]], -(j[3] if j[0] == "sim" else 0)))))

    emit("AXISYMMETRIC WAKE DISCRIMINATOR (Johansson, George & Gourlay 2003: S = (U_inf/u0) dr_1/2/dx 0.27-0.68;"
         " round/plane wake 2.6-9.4; u'max/u0 0.5-1.2 with round/plane intensity > 1.5)")
    emit("'unbound' = no bounded similarity solution (S runs to the solver's bracket, 50); * = stop test not met and drift >= 1%")
    emit()
    emit("SIMILARITY FORM")
    emit(f"{'closure':24s} {'plane n1001':>11s} {'n2001':>8s} {'round n1001':>11s} {'n2001':>8s} {'round/plane':>11s}"
         f"  ok(pw,rw)  iters/drift(rw n2001)")
    out = {"sim": {}, "wm": {}, "hsig": {}}
    for nm in NAMES:
        p1, p2 = R[("sim", nm, "plane_wake", 1001)], R[("sim", nm, "plane_wake", 2001)]
        r1, r2 = R[("sim", nm, "round_wake", 1001)], R[("sim", nm, "round_wake", 2001)]
        okp, okr = sim_ok(p1, p2), sim_ok(r1, r2)
        rat = r2["S"] / p2["S"] if (okp and okr) else float("nan")
        st = lambda r: "" if (r["conv"] or r["drift"] < 0.01 or r["S"] > BRACKET) else "*"
        emit(f"{J.LABEL[nm]:24s} {fmt(p1):>10s}{st(p1)} {fmt(p2)}{st(p2)} {fmt(r1):>10s}{st(r1)} {fmt(r2)}{st(r2)} "
             f"{rat:11.3f}  {okp!s:5s},{okr!s:5s}  {r2.get('iters', 0)}/{r2.get('drift', np.nan):.1e}")
        out["sim"][nm] = dict(pw=[p1, p2], rw=[r1, r2], ok=[okp, okr], ratio=rat)
    for lam in (J.HSIG_LAM, 1.0, 9.61):
        hh = HS if lam == J.HSIG_LAM else HS[:1]
        p = [R[("hsig", "plane_wake", lam, h)] for h in hh]; r = [R[("hsig", "round_wake", lam, h)] for h in hh]
        ok = len(hh) == 2 and all(q["conv"] for q in p + r) and abs(p[1]["S"] / p[0]["S"] - 1) <= 0.02 and \
            abs(r[1]["S"] / r[0]["S"] - 1) <= 0.02
        emit(f"{'H-sigma lam ' + format(lam, 'g'):24s} " + " ".join(fmt(q) for q in p) + ("" if len(hh) == 2 else " " * 9) +
             "    " + " ".join(fmt(q) for q in r) + ("" if len(hh) == 2 else " " * 9) +
             f" {r[-1]['S'] / p[-1]['S']:11.3f}  converged on both h: {ok}   (h {', '.join(format(x, 'g') for x in hh)})")
        out["hsig"][str(lam)] = dict(pw=p, rw=r, ok=ok, ratio=r[-1]["S"] / p[-1]["S"])

    emit()
    emit("PHYSICAL MARCH (scorecard wake cross-check; deficit 0.1 f0 at y_1/2 = 1). Plane: S over y_1/2 15-30 at dx 0.01 / 0.005."
         " Round: S over r_1/2 4-8 (declared) at dx 0.02 / 0.01, and per doubling 2-4 / 4-8 / 8-16 / 16-32 (finest dx)")
    emit(f"{'closure':24s} {'plane dx.01':>11s} {'dx.005':>8s} {'round dx.02':>11s} {'dx.01':>8s} {'spread 4-8':>15s}"
         f" {'round/plane':>11s}   S per doubling of r_1/2")
    for nm in NAMES:
        p1, p2 = R[("wm", nm, False, 0.01)], R[("wm", nm, False, 0.005)]
        r1, r2 = R[("wm", nm, True, 0.02)], R[("wm", nm, True, 0.01)]
        rat = r2["S"] / p2["S"]
        sw = r2.get("Swin", [np.nan] * 4)
        emit(f"{J.LABEL[nm]:24s} {fmt(p1):>11s} {fmt(p2)} {fmt(r1):>11s} {fmt(r2)} "
             f"{r2.get('Smin', np.nan):7.4f}-{r2.get('Smax', np.nan):.4f} {rat:11.3f}   " + " / ".join(f"{v:.4f}" for v in sw))
        out["wm"][nm] = dict(pw=[p1, p2], rw=[r1, r2], ratio=rat)

    emit()
    emit("INTENSITY u'/u0 = 0.9 sqrt(k), k = sigma/0.3 (sigma closures, H-sigma) or k (k-omega): axis / max"
         " (data: round wake 1.0-1.2 disk, ~0.5-0.6 DNS; plane wake 0.3-0.4)")
    for nm in ("r50", "r53", "r54", "komega"):
        a, b = out["sim"][nm]["pw"][1], out["sim"][nm]["rw"][1]
        c, d = out["wm"][nm]["pw"][1], out["wm"][nm]["rw"][1]
        g = lambda r, key="I": ("n/a" if r.get(key) is None or r["S"] > BRACKET else f"{r[key][0]:.3f}/{r[key][1]:.3f}")
        emit(f"  {J.LABEL[nm]:24s} similarity plane {g(a):>13s} round {g(b):>13s}   march plane {g(c):>13s} round (r_1/2 32) {g(d):>13s}")
    q = out["hsig"][str(J.HSIG_LAM)]
    emit(f"  {'H-sigma lam 7.36':24s} similarity plane {q['pw'][-1]['I'][0]:.3f}/{q['pw'][-1]['I'][1]:.3f} "
         f"round {q['rw'][-1]['I'][0]:.3f}/{q['rw'][-1]['I'][1]:.3f}")

    emit()
    emit("DEFICIT SHAPE at matched half-width vs JGG eq. C7 (similarity, finest grid; f at xi 0.5/1/1.5/2/2.5)")
    emit("  data (C7)                " + " ".join(f"{v:.3f}" for v in J.profiles("round_wake", np.linspace(0, 3, 301),
                                                                                   np.zeros(301), 0.1)["fdata"]))
    for nm in NAMES:
        r = out["sim"][nm]["rw"][1]
        if np.isfinite(r["S"]) and r["S"] < BRACKET:
            emit(f"  {J.LABEL[nm]:24s} " + " ".join(f"{v:.3f}" for v in r["prof"]["f"]) + f"   max |df| {r['prof']['dfmax']:.3f}")
    r = out["hsig"][str(J.HSIG_LAM)]["rw"][-1]
    emit(f"  {'H-sigma lam 7.36':24s} " + " ".join(f"{v:.3f}" for v in r["prof"]["f"]) + f"   max |df| {r['prof']['dfmax']:.3f}")

    emit()
    emit("VERDICT PER CLOSURE (primary method by the declared rule: similarity if converged on both grids, else march)")
    for nm in NAMES:
        s = out["sim"][nm]
        if s["ok"][0] and s["ok"][1]:
            meth, Srw, rat = "similarity", s["rw"][1]["S"], s["ratio"]
        else:
            meth, Srw, rat = "march", out["wm"][nm]["rw"][1]["S"], out["wm"][nm]["ratio"]
        d1, d2, dr = 0.27 <= Srw <= 0.68, 2.6 <= rat <= 9.4, rat > 1
        emit(f"  {J.LABEL[nm]:24s} {meth:10s} S_rw {Srw:.4f}  round/plane {rat:.3f}   d1 {d1}  d2 {d2}  direction {dr}")
        out[nm] = dict(method=meth, S=Srw, ratio=rat, d1=d1, d2=d2, direction=dr)
    q = out["hsig"][str(J.HSIG_LAM)]
    Srw, rat = q["rw"][-1]["S"], q["ratio"]
    emit(f"  {'H-sigma lam 7.36':24s} {'similarity':10s} S_rw {Srw:.4f}  round/plane {rat:.3f}   d1 {0.27 <= Srw <= 0.68}"
         f"  d2 {2.6 <= rat <= 9.4}  direction {rat > 1}")
    Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1, default=float))
