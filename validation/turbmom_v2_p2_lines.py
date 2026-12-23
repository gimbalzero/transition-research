"""P2 test lines (reports/turbmom_ops/ideas/v2_p2_frame.md, sections 3 and 4), one run.  NOT TO BE RUN before the judge's ruling.
  dry    mechanics only, at Re_tau 7000 (channel, pipe) and Couette 400 and 3000, where only changes are printed: no fit, no data, no line
  fit    sigma_eps, C_L, A1 on U_b+ of five off-row flows; writes turbmom_v2_p2_constants.json
  lines  every line, fitted and published constants side by side
Simulations are read as in b1d/screens (Iwamoto and Avsarkisov files are local: only ratios are printed)."""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, least_squares

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src")]
from turbmom import b1d_rsm as M  # noqa: E402
from turbmom.b1d_rsm_screen import converge, couette_case  # noqa: E402

FROZEN = Path(__file__).with_name("turbmom_v2_p2_constants.json")
FIXED = dict(ce1=1.53, ce2=1.83)
NAMES, START = ("se", "cl", "a1"), np.array([1.15, 0.133, 0.065])
KAPPA, P_EXP = 0.401, 0.639
NEAR, WIDE = np.linspace(5, 15, 41), np.linspace(5, 40, 71)
AT = np.array([5.0, 10, 20, 30, 40])


def solve(kind, Rt, const=None, n=200, start=1.0):
    """wall units: y+, U+, S+, uv+, k+, eps+, U_b+, largest error of the total stress; first cell face at y+ 0.4 on n cells."""
    case, cells = (couette_case(dict(Re_tau=Rt)), 2 * n) if kind == "couette" else (getattr(M, kind)(Rt), n)
    case.stretch = M.stretch_for(Rt, n=n, y1p=0.4)
    case.constants = {**M.C, **(const or {})}
    s = M.Solver(case, cells)
    if kind == "couette":
        q, ok = converge(s, s.start(start))
    else:
        q, info = s.solve(s.start(start), tol=1e-9, max_iter=500)
        ok = info["converged"]
    if not ok:
        raise RuntimeError(f"{kind} {Rt} {cells} did not converge")
    comp, stress = (1, 6) if kind == "pipe" else (0, 5)
    d = 1 - s.yc if kind == "pipe" else s.yc
    o = np.argsort(d)
    o = o[d[o] <= 1.0]
    y, U, uv = d[o] * Rt, q[o, comp], np.abs(q[o, stress])
    S = CubicSpline(np.r_[0, y], np.r_[0, U])(y, 1)
    # the code's own balance: what the discrete momentum equation leaves, summed from one end, and the wall stress against 1
    left = np.cumsum(s.residual(q)[:, comp] * s.dy * (s.rbar if kind == "pipe" else 1.0))
    walls = [abs(abs(w[comp]) - 1) for w in s.wall_stress(q) if w is not None]
    return dict(Rt=Rt, y=y, U=U, S=S, uv=uv, k=q[o, 2:5].sum(axis=1) / 2, eps=q[o, 8] / Rt, Ub=s.bulk(q, comp),
                balance=float(max(np.max(np.abs(left)), *walls, 0.0)), nut=s.max_nut_ratio(q))


def lnl(r, at):
    keep = r["y"] > 0.5
    return CubicSpline(np.log(r["y"][keep]), np.log(np.sqrt(r["uv"]) / r["S"])[keep])(np.log(at))


def friction(kind, half, Rt, const, n=200):
    """wall stress over the simulation's at equal bulk Reynolds number, %."""
    x = brentq(lambda x: x * solve(kind, x, const, n)["Ub"] - half, 0.85 * Rt, 1.18 * Rt, xtol=1e-4 * Rt)
    return 100 * ((x / Rt) ** 2 - 1)


def data():
    """simulations: name -> kind, Re_tau, half bulk Reynolds number, ln l as a function of y+."""
    import contextlib
    import io
    screens = ROOT / "reports/turbmom_ops/b1d/screens"
    sys.path.insert(0, str(screens))
    argv, sys.argv = sys.argv, ["", str(ROOT / "data/sources/kasagi")]
    with contextlib.redirect_stdout(io.StringIO()), np.errstate(all="ignore"):
        import couette_low_re_length as couette
        import low_re_refit as refit
    sys.argv = argv
    out = {}

    def add(name, kind, Rt, half, y, S, uv):
        keep = (y > 1) & (y < 0.9 * Rt)
        out[name] = dict(kind=kind, Rt=Rt, half=half, lnl=CubicSpline(np.log(y[keep]), np.log(np.sqrt(np.abs(uv[keep])) / np.abs(S[keep]))))

    LM = ROOT / "data/wall_budget_dns/channel_lee_moser"
    for n in (1000, 5200):
        m, v = (np.loadtxt(LM / f"LM_Channel_{n}_{t}.dat", comments="%") for t in ("mean_prof", "vel_fluc_prof"))
        add(f"channel {n}", "channel", m[-1, 1] / m[-1, 0], np.trapezoid(m[:, 2], m[:, 1]), m[:, 1], m[:, 3], v[:, 5])
    m = np.loadtxt(ROOT / "data/channel_dns_lm2015/LM_Channel_0180_mean_prof.txt", comments="%")
    add("channel 182", "channel", m[-1, 1] / m[-1, 0], float("nan"), m[1:, 1], m[1:, 3], 1 - m[1:, 0] - m[1:, 3])
    for n, half in ((180, 2650.0), (360, 5850.0), (550, 9500.0), (1000, 18850.0)):
        t = np.loadtxt(ROOT / f"data/wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
        add(f"pipe {n}", "pipe", t[:, 1].max() / t[:, 0].max(), half, t[:, 1], t[:, 6], t[:, 5])
    for name, file in (("channel 109", "CH12__PG.WL6"), ("channel 150", "CH12__PG.WL7")):
        k = refit.first.kasagi(file)
        add(name, "channel", k["Rt"], k["half"], k["yf"], k["S"], k["uv"])
    return out, couette


FIT = ("channel 1000", "channel 5200", "pipe 360", "pipe 550", "pipe 1000")


def ub_error(job):
    kind, Rt, half, const, n = job
    return solve(kind, Rt, const, n)["Ub"] / (half / Rt) - 1


def fit():
    sims, _ = data()
    with Pool(4) as pool:
        def errors(x):
            const = {**FIXED, **dict(zip(NAMES, x * START))}
            return 100 * np.array(pool.map(ub_error, [(sims[f]["kind"], sims[f]["Rt"], sims[f]["half"], const, 200) for f in FIT]))

        r = least_squares(errors, np.ones(3), diff_step=1e-3, xtol=1e-6, bounds=([0.3, 0.3, 0.0], [3, 3, 6]))
        sv = np.linalg.svd(r.jac, compute_uv=False)
        x, held = r.x, False
        if sv[-1] < 0.01 * sv[0]:
            r = least_squares(lambda z: errors(np.r_[z, 1.0]), np.ones(2), diff_step=1e-3, xtol=1e-6, bounds=([0.3, 0.3], [3, 3]))
            x, held = np.r_[r.x, 1.0], True
    const = {k: float(f"{v:.4g}") for k, v in zip(NAMES, x * START)}
    FROZEN.write_text(json.dumps({**FIXED, **const}) + "\n")
    print("singular values", *(f"{v:.3g}" for v in sv), "| A1 held at 0.065" if held else "| three fitted")
    print("frozen:", {**FIXED, **const})
    print("U_b+ errors, %:", ", ".join(f"{f} {e:+.2f}" for f, e in zip(FIT, r.fun)))


def verdict(ok):
    return "held" if ok else "MISSED"


def report(label, const, sims, couette, n):
    """all numbers of the lines on one grid."""
    get = lambda kind, Rt: solve(kind, Rt, const, n)  # noqa: E731
    ref = get("channel", sims["channel 5200"]["Rt"])
    v = {}
    for name in FIT + ("channel 109", "channel 150", "pipe 180"):
        s = sims[name]
        v[f"friction {name}"] = friction(s["kind"], s["half"], s["Rt"], const, n)
    low = get("pipe", sims["pipe 180"]["Rt"]), get("channel", sims["pipe 180"]["Rt"])
    v["9 balance"] = low[0]["balance"]
    d = 100 * (1 - np.exp(lnl(low[0], WIDE) - lnl(low[1], WIDE)))
    v["14a"] = d.mean()
    for a in AT:
        v[f"14b y+ {a:.0f}"] = np.interp(a, WIDE, d)
    band = np.linspace(60, 100, 41)
    for name in ("channel 1000", "channel 5200"):
        r = get("channel", sims[name]["Rt"])
        base = np.exp(lnl(r, band)) / (band * (1 - band / r["Rt"]) ** P_EXP)
        for kappa in (KAPPA, 0.384, 0.41):
            v[f"15a {name} kappa {kappa}"] = 100 * (np.mean(base) / kappa - 1)
        for a in (60, 80, 100):
            v[f"15b {name} y+ {a}"] = 100 * (np.exp(lnl(r, a) - sims[name]["lnl"](np.log(a))) - 1)
    for Rt in (131.6, 250.0):
        v[f"16a Couette {Rt}"] = float(np.mean(lnl(ref, NEAR) - lnl(get("couette", Rt), NEAR)))
    for name in ("channel 109", "channel 150"):
        v[f"16b {name}"] = float(np.mean(lnl(ref, WIDE) - lnl(get("channel", sims[name]["Rt"]), WIDE)))
    m = (ref["y"] > 200) & (ref["y"] < 0.1 * ref["Rt"])
    v["10 kappa"] = 1 / np.polyfit(np.log(ref["y"][m]), ref["U"][m], 1)[0]
    for key, q in (("10 uv/k", ref["uv"] / ref["k"]), ("10 eps y", ref["eps"] * ref["y"])):
        v[key + " spread %"] = 100 * np.ptp(q[m]) / np.mean(q[m])
    return v


def passes(v):
    f = lambda k: v[f"friction {k}"]  # noqa: E731
    return {"F": all(abs(f(k)) <= 1.5 for k in FIT), "9": v["9 balance"] <= 1e-6,
            "10": 0.37 <= v["10 kappa"] <= 0.42 and v["10 uv/k spread %"] <= 20 and v["10 eps y spread %"] <= 20,
            "14a": 3 <= v["14a"] <= 9, "14b": all(v[f"14b y+ {a:.0f}"] > 0 for a in AT),
            "15a": all(4 <= v[f"15a {c} kappa {KAPPA}"] <= 8 for c in ("channel 1000", "channel 5200")),
            "15b": all(abs(x) <= 3 for k, x in v.items() if k.startswith("15b")),
            "16a": all(abs(x) <= 0.05 for k, x in v.items() if k.startswith("16a")),
            "16b": abs(v["16b channel 109"] - 0.336) <= 0.08 and abs(v["16b channel 150"] - 0.199) <= 0.05,
            "L": abs(f("channel 109")) <= 3 and abs(f("channel 150")) <= 2 and abs(f("pipe 180")) <= 2}


def starts(const):
    """largest change of ln l over y+ 5 to 100 (5 to 40 at low Re_tau) and of U_b+ from a tenfold start, over the lines' flows."""
    sims, _ = data()
    flows = [(s["kind"], s["Rt"]) for s in sims.values()] + [("couette", 131.6), ("couette", 250.0)]
    worst = 0.0
    for kind, Rt in flows:
        a, b = (solve(kind, Rt, const, 200, start=x) for x in (1.0, 10.0))
        at = np.linspace(5, 100 if Rt > 300 else 40, 30)
        worst = max(worst, float(np.max(np.abs(lnl(a, at) - lnl(b, at)))), abs(a["Ub"] / b["Ub"] - 1))
    return worst


def one(job):
    label, const, n = job
    sims, couette = data()
    return report(label, const, sims, couette, n)


if __name__ == "__main__":
    if step := (sys.argv[1] if len(sys.argv) > 1 else "") == "dry":
        for kind, Rt in (("channel", 7000.0), ("pipe", 7000.0), ("couette", 3000.0), ("couette", 400.0)):
            for n in (100, 200):
                r = solve(kind, Rt, FIXED, n)
                print(f"{kind} {Rt:.0f}, {n}: turbulent {r['nut'] > 1}, stress balance {r['balance']:.1e}")
                coarse, fine = (fine, r) if n > 100 else (None, r)
            print(f"   100 to 200 cells: U_b+ {fine['Ub'] / coarse['Ub'] - 1:+.1e}, ln l at y+ 5, 20, 80 " +
                  " ".join(f"{float(lnl(fine, a) - lnl(coarse, a)):+.1e}" for a in (5.0, 20.0, 80.0)))
            two = solve(kind, Rt, FIXED, 200, start=10.0)
            print(f"   second start changes U_b+ by {two['Ub'] / r['Ub'] - 1:.1e}, l at y+ 20 by {float(lnl(two, 20.0) - lnl(r, 20.0)):.1e}")
    elif sys.argv[1:] == ["fit"]:
        fit()
    elif sys.argv[1:] == ["lines"]:
        const = json.loads(FROZEN.read_text())
        jobs = [(label, c, n) for label, c in (("fitted", const), ("published", None)) for n in (200, 400)]
        with Pool(4) as pool:
            res = pool.map(one, jobs, chunksize=1)
        print(f"{'':34s} fitted 200    400 | published 200    400")
        for key in res[0]:
            print(f"{key:34s} {res[0][key]:9.4g} {res[1][key]:9.4g} | {res[2][key]:9.4g} {res[3][key]:9.4g}")
        print(f"tenfold start changes ln l or U_b+ by at most {starts(const):.1e}")
        for label, v in (("fitted", res[1]), ("published", res[3])):
            print(label, "|", ", ".join(f"{k} {verdict(ok)}" for k, ok in passes(v).items()))
    else:
        sys.exit(__doc__)
