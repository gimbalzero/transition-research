"""Baseline verification (reports/turbmom_ops/baseline_verification.md, items V1-V12, frozen at 80038e7).

Runs the scorecard's own S-A and k-omega 2006 code paths (src/turbmom/scorecard.py recipes, options only, no default
changed) on the setups for which published values exist, at two resolutions (R1 = scorecard primary, R2 = grids
doubled / steps halved; R4 = x4, only where R1 and R2 differ by more than 2%), and compares with
  [B97] Bardina, Huang & Coakley 1997, NASA TM-110446 (S-A self-similar spreading rates),
  [W08] Wilcox 2008, AIAA J. 46, 2823, Table A1 (k-omega 2006 spreading rates, omega_inf -> 0; Amendment 2),
  [TMR] NASA TMR flat-plate validation C_f(Re_theta) and 2DFDC channel (data/tmr_sa_kw06_verification).

    python validation/turbmom_baseline_verification.py [--jobs 4] [--only V1,V5]  > validation/turbmom_baseline_verification.log
"""
import argparse
import json
import os
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import scorecard as SC, sigma as SG, bl, sa, komega, rans1d  # noqa: E402

DATA = ROOT / "data/tmr_sa_kw06_verification"
TOL = 0.02

PUB = {  # item: (published value or (lo, hi) code range, source)
    "V1": (0.143, "B97 sec. 8c2 p. 29"), "V2": (0.253, "B97 sec. 9c2 p. 33"), "V3": (0.339, "B97 sec. 10c2 p. 37"),
    "V3m": (0.339, "B97 sec. 10c2 (far wake)"), "V4": ((0.107, 0.109), "B97 sec. 7, fig. 7.4 (three codes)"),
    "V5": (0.10740, "W08 Table A1"), "V6": (0.09388, "W08 Table A1"), "V7": (0.32600, "W08 Table A1"),
    "V7m": (0.32600, "W08 Table A1 (far wake)"), "V8": (0.09643, "W08 Table A1"),
    "V7md": (0.32600, "W08 Table A1 (far wake); diagnostic kinf 1e-12, nutinf_rel 1"),
    "V8d": (0.09643, "W08 Table A1; diagnostic kinf 1e-12, nutinf_rel 1"),
}
RT_STATIONS = (3969.0, 4061.0, 6000.0, 10000.0, 14000.0)
YP_STATIONS = (1e2, 1e3, 1e4, 1e5)


# ------------------------------------------------------------------------------------------------ free shear
def sim(closure, case, n):
    if closure == "sa":
        kw = dict(SC._SIM_CARRIED)
    else:
        kw = dict(closure="komega", iters=3000)
    r = SG.similarity(case, closure=closure if closure == "sa" else "komega", n=n,
                      **{k: v for k, v in kw.items() if k != "closure"})
    out = dict(S=float(r["S"]), converged=bool(r["converged"]), iters=int(r["iters"]), drift=float(r["S_drift"]))
    if case == "plane_wake":
        f, xi = np.asarray(r["f"]), np.asarray(r["xi"])
        I = 2.0 * float(np.trapezoid(f, xi))                  # integral of f over the full width, xi = y/y_1/2
        out.update(I=I, eta_half=float(np.sqrt(2.0 * r["S"] / I)))
    return out


def wakemarch(path, wm_dx, diag=False):
    if not diag:
        m = dict(path="sigma", closure="sa") if path == "sa" else dict(path="komega")
        r = SC._job(m, "wakemarch", None, dict(wm_dx=wm_dx))
        return dict(S=float(r["S"]))
    # Amendment 2 diagnostic: the scorecard 'wakemarch' recipe (scorecard._job) with kinf 1e-12, nutinf_rel 1
    yin, yout = SC._wm_grid({})
    y = np.concatenate([yin, yout]); f0 = np.clip(1 - (y / 2.27) ** 1.5, 0, None) ** 2
    h, _ = SG.march(y, 1 - 0.1 * f0, 1e12, "symmetry", 1.0, nu=1e-7, dx_frac=wm_dx, umin_rel=1e-2, closure="komega",
                    kinf=1e-12, nutinf_rel=1.0, stop=lambda r: r is not None and r["yh"] > 30)
    x = np.array([r["x"] for r in h]); yh = np.array([r["yh"] for r in h]); U0 = np.abs([r["Us"] for r in h])
    Sloc = np.gradient(yh, x) / U0; k = (yh >= 15) & (yh <= 30)
    return dict(S=float(np.mean(Sloc[k])))


def mixing(path, n, dx, nutinf_rel=None, kinf=None):
    """The scorecard 'mix' recipe at r = 0 (scorecard._job), returning the final profile's width ratio too."""
    r = 0.0
    y = np.linspace(-1, 1, n) * 0.6; u0 = r + (1 - r) * 0.5 * (1 + np.tanh(y / 0.05))
    kw = dict(closure="sa") if path == "sa" else dict(closure="komega")
    if nutinf_rel is not None:
        kw["nutinf_rel"] = nutinf_rel
    if kinf is not None:
        kw["kinf"] = kinf
    h, fin = SG.march(y, u0, 1e12, "stream", 1.0, U_lo=r, nu=1e-7, dx_frac=dx, remesh=True, umin_rel=1e-2,
                      stop=lambda q: q is not None and (q["y09"] - q["y01"]) > 40 * 0.0659, **kw)
    x = np.array([q["x"] for q in h]); dd = np.array([q["y09"] - q["y01"] for q in h])
    k = (dd >= 0.5 * dd[-1]) & (dd <= dd[-1])
    slope = float(np.polyfit(x[k], dd[k], 1)[0])
    S_sc = 0.5 * (1 + r) / (1 - r) * slope
    yy, uu = np.asarray(fin["y"]), np.asarray(fin["u"])
    o = np.argsort(yy); yy, g = yy[o], (uu[o] - r) / (1 - r)
    # monotone part for interpolation
    gm = np.maximum.accumulate(g)
    d_sc = float(np.interp(0.9, gm, yy) - np.interp(0.1, gm, yy))
    d_B = float(np.interp(np.sqrt(0.9), gm, yy) - np.interp(np.sqrt(0.1), gm, yy))
    return dict(S_sc=S_sc, slope=slope, ratio=d_B / d_sc, S_B=slope * d_B / d_sc)


# ------------------------------------------------------------------------------------------------ ZPG boundary layer
def zpg(path, n, dx):
    if path == "sa":
        B, y, u0, nut0 = SC._sa_bl_inflow(n)
        r = bl.march(u0, nut0, y, 14100.0, closure="sa", dx_frac=dx)
        Rt, cf = np.array(r["Re_theta"]), np.array(r["cf"])
    else:
        B, y, u0, s0, l0, nut0 = SC._zpg_inflow(n)
        h, _ = SG.march(y, u0, 1e12, "wall", 1.0, dx_frac=dx, closure="komega",
                        stop=lambda q: q is not None and q["theta"] > 14400.0)
        Rt = np.array([q["theta"] for q in h]); cf = np.array([2 * q["tw"] for q in h])
    return dict(Rt_end=float(Rt[-1]), cf={f"{t:g}": float(np.interp(t, Rt, cf)) for t in RT_STATIONS})


def tmr_cf(model):
    d = np.loadtxt(DATA / ("sa-cf_cfl3d.dat" if model == "sa" else "w06-cf_cfl3d.dat"), comments=("#", "V", "Z"))
    cf, Rt = d[:, 0], d[:, 1]
    k = Rt > 3000                                                # turbulent part (W06 file starts at the leading edge)
    o = np.argsort(Rt[k])
    return {f"{t:g}": float(np.interp(t, Rt[k][o], cf[k][o])) for t in RT_STATIONS}, float(Rt[k].min()), float(Rt[k].max())


# ------------------------------------------------------------------------------------------------ channel
def tmr_channel(model):
    p = "sa" if model == "sa" else "w06"
    u = np.loadtxt(DATA / f"{p}_u_cfl3d.dat", skiprows=2)
    pl = np.loadtxt(DATA / f"{p}_plus_cfl3d.dat", skiprows=2)
    col = 5 if p == "sa" else 4
    ratio = float(np.median(10 ** pl[1:, col] / pl[1:, 0]))    # y+ / y
    ut = np.loadtxt(DATA / f"{p}_utau_vs_x_cfl3d.dat", skiprows=2)
    utau = float(np.interp(500.0, ut[:, 0], ut[:, 1]))
    Y, U = u[:, 0], u[:, 1]
    h = Y <= 0.5                                                 # lower half (wall at Y = 0, centre at 0.5)
    yp, Up = Y[h] * ratio, U[h] / utau
    Ub = float(np.trapezoid(U, Y) / (Y.max() - Y.min()))
    out = dict(Re_tau=0.5 * ratio, utau=utau, Uc_Ub=float(U.max() / Ub), Ucp=float(U.max() / utau), Ubp=Ub / utau)
    out.update({f"U+({t:g})": float(np.interp(np.log(t), np.log(np.maximum(yp[1:], 1e-30)), Up[1:])) for t in YP_STATIONS})
    return out


def channel(model, Re_tau, n):
    if model == "sa":
        s = sa.solve("channel", Re_tau, yp=rans1d.grid(Re_tau, n=n), iters=400000)
    else:
        s = komega.solve("channel", Re_tau, model="2006", yp=rans1d.grid(Re_tau, n=n, yp_first=0.05))
    yp, U = s["yp"], s["U"]
    out = dict(Uc_Ub=float(s["Uc"] / s["Ub"]), Ucp=float(s["Uc"]), Ubp=float(s["Ub"]), iters=int(s["iters"]))
    out.update({f"U+({t:g})": float(np.interp(np.log(t), np.log(yp[1:]), U[1:])) for t in YP_STATIONS})
    return out


# ------------------------------------------------------------------------------------------------ jobs
def jobs():
    J = []
    for item, cl, case in (("V1", "sa", "plane_jet"), ("V2", "sa", "round_jet"), ("V3", "sa", "plane_wake"),
                           ("V5", "komega", "plane_jet"), ("V6", "komega", "round_jet"), ("V7", "komega", "plane_wake")):
        for lev, n in (("R1", 1001), ("R2", 2001), ("R4", 4001)):
            J.append((item, lev, "sim", (cl, case, n)))
    for item, p in (("V3m", "sa"), ("V7m", "komega")):
        # V7m R4 not run: R1/R2 agree (frozen rule: R4 only when they differ) and the k-omega march at dx 0.0025
        # needs millions of steps (stopped after > 60 min on 2026-12-15)
        for lev, dx in (("R1", 0.01), ("R2", 0.005)) + ((("R4", 0.0025),) if item == "V3m" else ()):
            J.append((item, lev, "wakemarch", (p, dx)))
    for item, p in (("V4", "sa"), ("V8", "komega")):
        for lev, n, dx in (("R1", 801, 0.01), ("R2", 1601, 0.005), ("R4", 3201, 0.0025)):
            J.append((item, lev, "mixing", (p, n, dx)))
    # Amendment 2 diagnostics (setup, never the row value): omega_inf -> small
    for lev, dx in (("R1", 0.01), ("R2", 0.005)):
        J.append(("V7md", lev, "wakemarch", ("komega", dx, True)))
    for lev, n, dx in (("R1", 801, 0.01), ("R2", 1601, 0.005)):
        J.append(("V8d", lev, "mixing", ("komega", n, dx, 1.0, 1e-12)))
    for item, p in (("V9", "sa"), ("V10", "komega")):
        for lev, n, dx in (("R1", 320, 0.02), ("R2", 640, 0.01), ("R4", 1280, 0.005)):
            J.append((item, lev, "zpg", (p, n, dx)))
    for item, p in (("V11", "sa"), ("V12", "komega")):
        Rt = tmr_channel(p)["Re_tau"]
        for lev, n in (("R1", 400), ("R2", 800), ("R4", 1600)):
            J.append((item, lev, "channel", (p, Rt, n)))
    return J


FN = dict(sim=sim, wakemarch=wakemarch, mixing=mixing, zpg=zpg, channel=channel)


def run(job):
    item, lev, kind, args = job
    try:
        return item, lev, FN[kind](*args)
    except Exception as e:                                       # reported, never hidden
        return item, lev, dict(error=f"{type(e).__name__}: {e}")


# ------------------------------------------------------------------------------------------------ verdicts
def rel(a, b):
    return a / b - 1.0


def band_err(v, pub):
    if isinstance(pub, tuple):
        lo, hi = pub
        return 0.0 if lo <= v <= hi else (rel(v, lo) if v < lo else rel(v, hi))
    return rel(v, pub)


def pick(levels, key):
    """Finest agreeing pair: (value used, pair label, converged?)."""
    for a, b in (("R1", "R2"), ("R2", "R4")):
        va, vb = levels.get(a, {}).get(key), levels.get(b, {}).get(key)
        if va is None or vb is None:
            continue
        if abs(rel(va, vb)) <= TOL:
            return vb, f"{a}/{b}", True
    v = levels.get("R4", levels.get("R2", levels.get("R1", {}))).get(key)
    return v, "none", False


def verdict(err, conv):
    if err is None:
        return "NO VALUE"
    if not conv:
        return "NOT CONVERGED"
    return "AGREES" if abs(err) <= TOL else f"DISAGREES ({err * 100:+.1f}%)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    only = set(a.only.split(",")) if a.only else None
    J = [j for j in jobs() if only is None or j[0] in only]
    # checkpoint (tools/run_resumable.sh: CKPT=1 writes one json per finished job, RESUME=1 reloads them; the
    # committed log is produced by a fresh run without either, so no checkpoint feeds a published number)
    ck = Path(__file__).with_suffix(".ckpt")
    done = {}
    if os.environ.get("RESUME") == "1" and ck.is_dir():
        for f in ck.glob("*.json"):
            item, lev = f.stem.split("__")
            done[(item, lev)] = json.loads(f.read_text())
        print(f"resumed from {ck.name}: {len(done)} jobs reloaded", file=sys.stderr)
    todo = [j for j in J if (j[0], j[1]) not in done]
    res = [(i, l, v) for (i, l), v in done.items()]
    with Pool(a.jobs) as P:
        for item, lev, v in P.imap_unordered(run, todo, chunksize=1):
            res.append((item, lev, v))
            if os.environ.get("CKPT") == "1":
                ck.mkdir(exist_ok=True)
                (ck / f"{item}__{lev}.json").write_text(json.dumps(v))
            print(f"done {item} {lev}", file=sys.stderr, flush=True)
    R = {}
    for item, lev, v in res:
        R.setdefault(item, {})[lev] = v
    (Path(__file__).with_suffix(".json")).write_text(json.dumps(R, indent=1, sort_keys=True))

    print("Baseline verification of the scorecard's S-A and k-omega 2006 code paths against published values")
    print("frozen inventory: reports/turbmom_ops/baseline_verification.md (80038e7); pass: within 2% and R1/R2 within 2%")
    print("R1 = scorecard primary resolution, R2 = x2, R4 = x4 (diagnostic; used when R1/R2 differ > 2%)")
    print()
    print("1. Free shear spreading rates (k-omega 2006 items restored by Amendment 2; 'diag' rows are setup diagnostics)")
    print("| Item | Model | Quantity | R1 | R2 | R4 | used (pair) | published | source | error | verdict |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    rows = []
    for item, model, q, key in (("V1", "S-A", "plane jet dy1/2/dx", "S"), ("V2", "S-A", "round jet dy1/2/dx", "S"),
                                ("V3", "S-A", "far wake eta_1/2", "eta_half"), ("V3m", "S-A", "marched wake S_sc", "S"),
                                ("V4", "S-A", "mixing layer r=0, S_B", "S_B"),
                                ("V5", "k-w 2006", "plane jet dy1/2/dx", "S"), ("V6", "k-w 2006", "round jet dy1/2/dx", "S"),
                                ("V7", "k-w 2006", "far wake eta_1/2", "eta_half"), ("V7m", "k-w 2006", "marched wake S_sc", "S"),
                                ("V8", "k-w 2006", "mixing layer r=0, S_B", "S_B"),
                                ("V7md", "k-w 2006", "diag: marched wake, small omega_inf", "S"),
                                ("V8d", "k-w 2006", "diag: mixing layer, small omega_inf", "S_B")):
        if item not in R:
            continue
        L = R[item]
        pub, src = PUB[item]
        if item in ("V3m", "V7m", "V7md"):                # published eta_1/2 -> S_sc with our own profile integral
            base = R.get(item[:2], {})
            Iv = (base.get("R2") or base.get("R1") or {}).get("I")
            pub = None if Iv is None else (pub**2 * Iv / 2.0)
            src = src + f", S_sc = eta^2 I/2, I = {Iv:.4f} (ours, {item[:2]})" if Iv else src
        vals = [L.get(l, {}).get(key) for l in ("R1", "R2", "R4")]
        v, pair, conv = pick(L, key)
        err = None if (v is None or pub is None) else band_err(v, pub)
        used = pair.split("/") if pair != "none" else ["R1", "R2", "R4"]
        flags = ",".join(l for l in used if L.get(l, {}).get("converged") is False)
        fm = lambda z: "-" if z is None else f"{z:.4f}"
        ps = f"{pub[0]}-{pub[1]}" if isinstance(pub, tuple) else fm(pub)
        vd = verdict(err, conv)
        print(f"| {item} | {model} | {q} | {fm(vals[0])} | {fm(vals[1])} | {fm(vals[2])} | {fm(v)} ({pair}) | {ps} | {src} | "
              f"{'-' if err is None else f'{err * 100:+.1f}%'} | {vd}{(' (stop test not met: ' + flags + ')') if flags else ''} |")
        rows.append((item, vd))
    print("   'stop test not met' names the levels of the used pair whose similarity solve ended at its iteration cap")
    for item in ("V1", "V2", "V3", "V5", "V6", "V7"):
        if item in R:
            print(f"   {item} similarity solves: " + "; ".join(
                f"{l} iters {R[item][l].get('iters')} converged {R[item][l].get('converged')} S_drift {R[item][l].get('drift', float('nan')):.2e}"
                + (f" S {R[item][l]['S']:.4f} I {R[item][l]['I']:.4f}" if 'I' in R[item][l] else "")
                for l in ("R1", "R2", "R4") if l in R[item]))
    for item in ("V4", "V8", "V8d"):
        if item in R:
            print(f"   {item} mixing layer: " + "; ".join(
                f"{l} scorecard S {R[item][l].get('S_sc', float('nan')):.4f} width ratio {R[item][l].get('ratio', float('nan')):.4f}"
                for l in ("R1", "R2", "R4") if l in R[item]))
    print()
    print("2. ZPG boundary layer C_f against TMR CFL3D (545x385) at Re_theta")
    print("| Item | Model | Re_theta | R1 | R2 | R4 | used (pair) | TMR | error | verdict |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for item, model, p in (("V9", "S-A", "sa"), ("V10", "k-w 2006", "komega")):
        if item not in R:
            continue
        T, lo, hi = tmr_cf(p)
        for t in RT_STATIONS:
            key = f"{t:g}"
            L = {l: dict(c=R[item][l]["cf"][key]) for l in R[item] if "cf" in R[item][l]}
            vals = [L.get(l, {}).get("c") for l in ("R1", "R2", "R4")]
            v, pair, conv = pick(L, "c")
            err = None if v is None else rel(v, T[key])
            fm = lambda z: "-" if z is None else f"{z * 1e3:.4f}e-3"
            vd = verdict(err, conv)
            print(f"| {item} | {model} | {key} | {fm(vals[0])} | {fm(vals[1])} | {fm(vals[2])} | {fm(v)} ({pair}) | {fm(T[key])} | "
                  f"{'-' if err is None else f'{err * 100:+.1f}%'} | {vd} |")
            rows.append((f"{item}:{key}", vd))
        errs = [R[item][l].get("error") for l in R[item] if "error" in R[item][l]]
        print(f"   {item}: TMR turbulent range Re_theta {lo:.0f}-{hi:.0f}; march ends " +
              ", ".join(f"{l} {R[item][l]['Rt_end']:.0f}" for l in ("R1", "R2", "R4") if "Rt_end" in R[item].get(l, {}))
              + (f"; errors {errs}" if errs else ""))
    print()
    print("3. Channel at the TMR 2DFDC Reynolds number (CFL3D 161x513, profile at x = 500)")
    print("| Item | Model | Quantity | R1 | R2 | R4 | used (pair) | TMR | error | verdict |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for item, model, p in (("V11", "S-A", "sa"), ("V12", "k-w 2006", "komega")):
        if item not in R:
            continue
        T = tmr_channel(p)
        for key in ["Uc_Ub", "Ucp", "Ubp"] + [f"U+({t:g})" for t in YP_STATIONS]:
            vals = [R[item].get(l, {}).get(key) for l in ("R1", "R2", "R4")]
            v, pair, conv = pick(R[item], key)
            err = None if v is None else rel(v, T[key])
            fm = lambda z: "-" if z is None else f"{z:.4f}"
            vd = verdict(err, conv)
            print(f"| {item} | {model} | {key} | {fm(vals[0])} | {fm(vals[1])} | {fm(vals[2])} | {fm(v)} ({pair}) | {fm(T[key])} | "
                  f"{'-' if err is None else f'{err * 100:+.1f}%'} | {vd} |")
            rows.append((f"{item}:{key}", vd))
        print(f"   {item}: TMR Re_tau {T['Re_tau']:.6g}, u_tau(x=500) {T['utau']:.6f}; solver " +
              ", ".join(f"{l} iters {R[item][l].get('iters')}" for l in ("R1", "R2", "R4") if l in R[item]))
    print()
    print("4. Verdict count")
    from collections import Counter
    c = Counter(v.split(" (")[0] for _, v in rows)
    print("   " + ", ".join(f"{k} {n}" for k, n in sorted(c.items())))


if __name__ == "__main__":
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    main()
