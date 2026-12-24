"""P2 test lines (reports/turbmom_ops/ideas/v2_p2_frame.md, sections 3 and 4), one run.  NOT TO BE RUN before the judge's ruling.
  dry    mechanics only, at Re_tau 7000 (channel, pipe) and Couette 400 and 3000, where only changes are printed: no fit, no data, no line
  fit    sigma_eps, C_L, A1 on U_b+ of five off-row flows; writes p2_constants.json
  lines  every line, fitted and published constants side by side
"fit" needs committed data only.  "lines" also needs two local files of the Kasagi laboratory (Iwamoto et al. 2002; only ratios are printed):
https://thtlab.jp/DNS/CH12__PG.WL6 and .WL7 in data/sources/kasagi/, checked against the sums below.  "lines" stops unless the constants file is
committed.  The damped march behind a stalled Newton iteration was added after a first "fit" had stopped at such a stall, before
it had given any number.  Changed after the judge's ruling (judge/v2_p2_frame.md, changes 8 to 10) and before the fit; no band moved."""
import hashlib
import json
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, least_squares

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "src")]
from turbmom import b1d_rsm as M  # noqa: E402
from turbmom.b1d_rsm_screen import converge, couette_case  # noqa: E402

FROZEN = Path(__file__).with_name("p2_constants.json")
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
        q, info = s.solve(s.start(start), tol=1e-9, max_iter=150)
        ok = info["converged"]
        if not ok:                              # the iteration can stall from the cold start: the damped march, same convergence test
            q, ok = converge(s, s.start(start))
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


KASAGI = {"channel 109": ("CH12__PG.WL6", "7ed64ce0df4e52d4c0e52793a67b90fadb0b5a2eaa5ab1f482a2cf88aa54c535"), "channel 150": ("CH12__PG.WL7", "9e021ab153d0d646a054ff70c639cb72150a5077f26e9fff996e85e18969c626")}
PIPES = {"pipe 180": 2650.0, "pipe 360": 5850.0, "pipe 550": 9500.0, "pipe 1000": 18850.0}        # Re_b/2 of the source


def data(names):
    """simulations: name -> kind, Re_tau, half bulk Reynolds number, ln l as a function of ln y+."""
    out = {}
    for name in names:
        n = name.split()[1]
        if name in KASAGI:
            file, sha = KASAGI[name]
            path = ROOT / "data/sources/kasagi" / file
            if hashlib.sha256(path.read_bytes()).hexdigest() != sha:
                raise SystemExit(f"{file} is not the file the lines were written for")
            k = kasagi(path)
            kind, Rt, half, y, S, uv = "channel", *k
        elif name in PIPES:
            t = np.loadtxt(ROOT / f"data/wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
            kind, Rt, half, y, S, uv = "pipe", t[:, 1].max() / t[:, 0].max(), PIPES[name], t[:, 1], t[:, 6], t[:, 5]
        else:
            m, v = (np.loadtxt(ROOT / f"data/wall_budget_dns/channel_lee_moser/LM_Channel_{n}_{t}.dat", comments="%")
                    for t in ("mean_prof", "vel_fluc_prof"))
            kind, Rt, half, y, S, uv = "channel", m[-1, 1] / m[-1, 0], np.trapezoid(m[:, 2], m[:, 1]), m[:, 1], m[:, 3], v[:, 5]
        keep = (y > 1) & (y < 0.9 * Rt)
        out[name] = dict(kind=kind, Rt=Rt, half=half,
                         lnl=CubicSpline(np.log(y[keep]), np.log(np.sqrt(np.abs(uv[keep])) / np.abs(S[keep]))))
    return out


def kasagi(path):
    """Re_tau, Re_m/2, y+, dU+/dy+, -uv+ as read by low_re_eddy_damping.py, without running that screen."""
    import re
    text = path.read_text(errors="replace")
    Rt, Rm = (float(re.search(rf"{k} = 2?\*?delta\*\w+/nu = ([\d.]+)", text).group(1)) for k in ("Re_tau", "Re_m"))
    lines = text.splitlines()
    i = next(q for q, line in enumerate(lines) if re.search(r"# j +y/delta +y\+ +-uv +d\(u_mean\)/dy", line))
    rows = []
    for line in lines[i + 1:]:
        try:
            row = [float(v) for v in line.split()]
        except ValueError:
            row = []
        if row:
            rows.append(row)
        elif rows:
            break
    t = np.array(rows)
    t = t[np.argsort(t[:, 2])]
    return Rt, Rm / 2, t[:, 2], t[:, 4], t[:, 3]


FIT = ("channel 1000", "channel 5200", "pipe 360", "pipe 550", "pipe 1000")
ALL = FIT + ("channel 109", "channel 150", "pipe 180")
LOW, HIGH = np.array([0.3, 0.3, 0.0]), np.array([3.0, 3.0, 6.0])        # bounds, in units of START


def ub_error(job):
    kind, Rt, half, const, n = job
    return solve(kind, Rt, const, n)["Ub"] / (half / Rt) - 1


def fit():
    sims = data(FIT)
    with Pool(4) as pool:
        def errors(x):
            const = {**FIXED, **dict(zip(NAMES, x * START))}
            return 100 * np.array(pool.map(ub_error, [(sims[f]["kind"], sims[f]["Rt"], sims[f]["half"], const, 200) for f in FIT]))

        r = least_squares(errors, np.ones(3), diff_step=1e-3, xtol=1e-6, bounds=(LOW, HIGH))
        sv = np.linalg.svd(r.jac, compute_uv=False)
        x, held = r.x, False
        if sv[-1] < 0.01 * sv[0]:
            r = least_squares(lambda z: errors(np.r_[z, 1.0]), np.ones(2), diff_step=1e-3, xtol=1e-6, bounds=(LOW[:2], HIGH[:2]))
            x, held = np.r_[r.x, 1.0], True
    free = slice(0, 2 if held else 3)
    if np.any(np.isclose(x[free], LOW[free], rtol=1e-3)) or np.any(np.isclose(x[free], HIGH[free], rtol=1e-3)):
        raise SystemExit(f"FAILED FIT: a constant ended on a bound: {x * START}")
    sv2 = np.linalg.svd(r.jac, compute_uv=False)
    const = {k: float(f"{v:.4g}") for k, v in zip(NAMES, x * START)}
    FROZEN.write_text(json.dumps({**FIXED, **const}) + "\n")
    print("singular values", *(f"{v:.3g}" for v in sv), f"| A1 held at 0.065, then {sv2[0]:.3g} {sv2[-1]:.3g}" if held else "| three fitted")
    print("frozen:", {**FIXED, **const})
    print("U_b+ errors, %:", ", ".join(f"{f} {e:+.2f}" for f, e in zip(FIT, r.fun)))


def verdict(ok):
    return "held" if ok else "MISSED"


def report(const, sims, n):
    """all numbers of the lines on one grid."""
    get = lambda kind, Rt: solve(kind, Rt, const, n)  # noqa: E731
    ref = get("channel", sims["channel 5200"]["Rt"])
    v = {}
    for name in ALL:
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
    own = np.linspace(200, 0.1 * ref["Rt"], 60)                     # the model's own log layer, same power of the stress
    over = lambda f, at, Rt: np.exp(f(at)) / (at * (1 - at / Rt) ** P_EXP)  # noqa: E731
    v["15c excess over own log layer, 5200"] = 100 * (np.mean(over(lambda a: lnl(ref, a), band, ref["Rt"]))
                                                      / np.mean(over(lambda a: lnl(ref, a), own, ref["Rt"])) - 1)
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
            "15c": v["15c excess over own log layer, 5200"] > 0,
            "15b": all(abs(x) <= 3 for k, x in v.items() if k.startswith("15b")),
            "16a": all(abs(x) <= 0.05 for k, x in v.items() if k.startswith("16a")),
            "16b": abs(v["16b channel 109"] - 0.336) <= 0.08 and abs(v["16b channel 150"] - 0.199) <= 0.05,
            "L": abs(f("channel 109")) <= 3 and abs(f("channel 150")) <= 2 and abs(f("pipe 180")) <= 2}


# largest change from 200 to 400 cells: a fifth of the line's width; 14b, 15b: 0.5 points, chosen; 15c: 0.5 points, chosen
GRID = {"friction channel 109": 1.2, "friction channel 150": 0.8, "friction pipe 180": 0.8, "friction": 0.6, "9": 1e-6, "14a": 1.2, "14b": 0.5,
        "15a": 0.8, "15b": 0.5, "15c": 0.5, "16a": 0.02, "16b channel 109": 0.032, "16b channel 150": 0.02, "10 kappa": 0.01, "10": 4.0}


def grid_ok(key, a, b):
    return abs(a - b) <= next(w for k, w in GRID.items() if key.startswith(k))


def starts(const):
    """largest change of ln l over y+ 5 to 100 (5 to 40 at low Re_tau) and of U_b+ from a tenfold start, over the lines' flows."""
    flows = [(s["kind"], s["Rt"]) for s in data(ALL).values()] + [("couette", 131.6), ("couette", 250.0)]
    worst = 0.0
    for kind, Rt in flows:
        a, b = (solve(kind, Rt, const, 200, start=x) for x in (1.0, 10.0))
        at = np.linspace(5, 100 if Rt > 300 else 40, 30)
        worst = max(worst, float(np.max(np.abs(lnl(a, at) - lnl(b, at)))), abs(a["Ub"] / b["Ub"] - 1))
    return worst


def simulated():
    """what the simulations themselves give for 15a and 15c, by the same formulas."""
    sims, band = data(("channel 1000", "channel 5200")), np.linspace(60, 100, 41)
    over = lambda s, at: np.exp(s["lnl"](np.log(at))) / (at * (1 - at / s["Rt"]) ** P_EXP)  # noqa: E731
    s = sims["channel 5200"]
    own = np.mean(over(s, np.linspace(200, 0.1 * s["Rt"], 60)))
    return [100 * (np.mean(over(q, band)) / KAPPA - 1) for q in sims.values()], 100 * (np.mean(over(s, band)) / own - 1)


def one(job):
    const, n = job
    return report(const, data(ALL), n)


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
        git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a, "--", str(FROZEN)], capture_output=True, text=True).stdout  # noqa: E731
        if not git("ls-files") or git("status", "--porcelain"):
            sys.exit("the constants file is not committed")
        const = json.loads(FROZEN.read_text())
        print("constants:", const)
        a, c = simulated()
        print(f"simulations: 15a {a[0]:+.1f} (1000), {a[1]:+.1f} (5200); 15c {c:+.1f}")
        jobs = [(c, n) for c in (const, None) for n in (200, 400)]
        with Pool(4) as pool:
            res = pool.map(one, jobs, chunksize=1)
        print(f"{'':34s} fitted 200    400 | published 200    400")
        for key in res[0]:
            print(f"{key:34s} {res[0][key]:9.4g} {res[1][key]:9.4g} | {res[2][key]:9.4g} {res[3][key]:9.4g}"
                  + ("" if grid_ok(key, res[0][key], res[1][key]) and grid_ok(key, res[2][key], res[3][key]) else "   GRID NOT SETTLED"))
        print(f"tenfold start changes ln l or U_b+ by at most {starts(const):.1e}")
        for label, v in (("fitted", res[1]), ("published", res[3])):
            print(label, "|", ", ".join(f"{k} {verdict(ok)}" for k, ok in passes(v).items()))
    else:
        sys.exit(__doc__)
