"""F-omega: published models on the lines of P2 (../f_omega_plan.md).  Everything that defines a line is P2's own code: p2_lines.report, passes, friction,
starts, GRID and data are used as they are; only the function `solve` they call is replaced, one model at a time.
  dry    mechanics at Re_tau 7000 (channel, pipe) and Couette 400 and 3000: changes only, no data, no line
  lines  the one run
Solvers of src/turbmom with published constants, unchanged.  Needs the two local Kasagi files named in p2_lines.py."""
import json
import math
import sys
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path[:0] = [str(ROOT / "src"), str(HERE)]
import p2_lines as L  # noqa: E402
from turbmom import b1d, b1d_ke, b1d_ke_second, b1d_second, b1d_ssglrr, b1d_v1  # noqa: E402
from turbmom import b1d_ssglrr_second as R2  # noqa: E402

MODELS = ("ssglrr", "sa", "kw", "sst", "ke", "v1")
NO_K = ("sa", "v1")                       # carry neither k nor eps: line 10 is kappa alone
ROWS = json.loads((ROOT / "reports/turbmom_ops/b1d/frozen_inputs.json").read_text())["wall"]
SOLVED = []                               # (kind, Re_tau, bulk or centre Reynolds number of the row convention)


def profile(Rt, y, U, uv, k, eps, Ub):
    """wall units in, the dict of p2_lines.solve out; y from the wall, increasing, without the wall point.  The outer 40% are cut from what
    the lines read (they stop at y/h 0.37): near the centre stress and gradient vanish, and the stress model's gradient changes sign where its blending switches."""
    S = CubicSpline(np.r_[0, y], np.r_[0, U])(y, 1)
    uv, m = uv(S) if callable(uv) else uv, y < 0.6 * Rt
    return dict(Rt=Rt, y=y[m], U=U[m], S=S[m], uv=uv[m], k=None if k is None else k[m], eps=None if eps is None else eps[m], Ub=Ub, centre=float(U[-1]))


def to_target(run, Rt, first):
    """run(Re) -> (solution, Re_tau reached): the Reynolds number that gives Rt, by a secant in logarithms."""
    a, (s, got) = first, run(first)
    b, e0 = a * (Rt / got) ** 1.1, math.log(got / Rt)
    for _ in range(30):
        s, got = run(b)
        e = math.log(got / Rt)
        if abs(e) < 1e-7:
            return s, b
        a, b, e0 = b, b * math.exp(-e * math.log(b / a) / (e - e0)), e
    raise RuntimeError(f"no Couette speed found for Re_tau {Rt}")


def solve_b1d(model, kind, Rt, n, start):
    if kind == "channel":
        su, scale = b1d.setup(dict(flow="channel", Re_tau=Rt)), 1.0
        sol = b1d.refine(su, model, n, mult=start)
    elif kind == "pipe":                  # driven by the wall stress: G = 2 gives u_tau = 1
        su = b1d.setup(dict(flow="pipe", Re_b=2 * Rt), utau=(1.0, 1.0), G=2.0, constraint=None)
        sol, scale = b1d.refine(su, model, n, mult=start), 1.0
    else:
        last = []                         # the search over the plate speed goes on from the solution before

        def run(Re):
            su = b1d.setup(dict(flow="couette", Re_c=Re, utau=Rt / Re))
            q = b1d.solve(su, model, n, start, guess=last[-1]) if last else b1d.refine(su, model, n, mult=start)
            last.append(q)
            return q, math.sqrt(abs(q.wall_tau("u")[0])) * Re
        sol, Re = to_target(run, Rt, Rt * (2.5 * math.log(Rt) + 5))
        scale = Rt / Re                   # u_tau in units of the plate speed
    if not sol.converged:
        raise RuntimeError(f"{model} {kind} {Rt} {n} did not converge")
    P, F = sol.prob, sol.F
    _, mu, mut = sol.fields()
    nu = P.su.nu
    d = 1 - P.x if kind == "pipe" else P.x
    o = np.argsort(d)[1:]
    ratio = (mut / mu)[o]
    if model == "sa":
        k = eps = None
    else:
        k = F["k"][o] / scale**2
        if model == "ke":                 # the true dissipation: the source's unknown plus 2 nu (d sqrt(k)/dy)^2
            eps = (F["p"] + 2 * nu * P.grad(np.sqrt(np.maximum(F["k"], 0)), P.symflag(("sym", "fixed")))**2)[o] * nu / scale**4
        else:
            eps = 0.09 * F["k"][o] * F["p"][o]**-2.0 * nu / scale**4
    w = P.vol / P.vol.sum()
    return profile(Rt, d[o] * Rt, F["u"][o] / scale, lambda S: ratio * S, k, eps, float(np.sum(w * F["u"])) / scale)


def solve_ssglrr(kind, Rt, n, start):
    M = b1d_ssglrr

    last = []

    def go(case, factor=start):
        if last:                          # the search over the plate speed goes on from the solution before
            s = M.Solver(case, n)
            q, info = s.solve(last[-1], tol=1e-9, max_iter=200)
            if info["converged"]:
                last.append(q)
                return s, q
        levels = [100 * 2**i for i in range(int(round(math.log2(n / 100))) + 1)]
        _, s, q, info, _ = M.grid_sequence(case, factor, levels)[-1]
        if not info["converged"]:
            raise RuntimeError(f"ssglrr {kind} {Rt} {n} did not converge")
        last.append(q)
        return s, q
    if kind == "couette":
        def run(Re):
            s, q = go(M.couette(Re, Rt / Re))
            return (s, q), math.sqrt(abs(s.wall_stress(q)[0][0])) * Re
        (s, q), Re = to_target(run, Rt, Rt * (2.5 * math.log(Rt) + 5))
        scale = Rt / Re
    else:
        case = M.channel(Rt) if kind == "channel" else M.Case("cyl", 0.0, 1.0, "axis", "wall", nu=1 / Rt, f=2.0, utau=1.0, stretch=M.stretch_for(Rt))
        (s, q), scale = go(case), 1.0
    comp, stress = (1, 6) if kind == "pipe" else (0, 5)
    d = 1 - s.yc if kind == "pipe" else s.yc
    o = np.argsort(d)
    k = q[o, 2:5].sum(axis=1) / 2
    return profile(Rt, d[o] * Rt, q[o, comp] / scale, np.abs(q[o, stress]) / scale**2, k / scale**2, 0.09 * k * q[o, M.S]**-2.0 * s.case.nu / scale**4, s.bulk(q, comp) / scale)


def solve_v1(kind, Rt, n):
    """version 1: nu_t = l^2 S with its own length and shear functions, stress from the momentum balance.  Points crowd at the wall as sinh."""
    b = math.asinh(Rt / 2)
    y = 2 * np.sinh(b * np.arange(1, 8 * n + 1) / (8 * n))
    x = np.minimum(y / Rt, 1.0)
    t = np.ones_like(y) if kind == "couette" else np.maximum(1 - x, 1e-14)
    ell = b1d_v1.length(y, y, t, np.maximum(1 - x, 1e-14) if kind == "pipe" else 1.0)
    S = b1d_v1.shear(t, 1.0, ell**2)
    U = CubicSpline(np.r_[0, y], np.r_[1.0, S]).antiderivative()(y)
    weight = np.maximum(1 - x, 0) if kind == "pipe" else np.ones_like(y)
    f = CubicSpline(np.r_[0, y], np.r_[0, U * weight]).antiderivative()(y[-1])
    return profile(Rt, y, U, t - S, None, None, float(f / (Rt / 2 if kind == "pipe" else Rt)))


@lru_cache(maxsize=None)
def solve(model, kind, Rt, n, start=1.0):
    r = solve_v1(kind, Rt, n) if model == "v1" else solve_ssglrr(kind, Rt, n, start) if model == "ssglrr" else solve_b1d(model, kind, Rt, n, start)
    t = np.ones_like(r["y"]) if kind == "couette" else 1 - r["y"] / Rt
    r["balance"] = float(np.max(np.abs(r["S"] + r["uv"] - t)))
    if model in NO_K:                     # placeholders with zero spread: line 10 is kappa alone for these
        r["k"], r["eps"] = r["uv"], 1 / r["y"]
    SOLVED.append((kind, Rt, 2 * Rt * r["Ub"] if kind == "pipe" else Rt * r["Ub"] if kind == "channel" else Rt * r["centre"]))
    return r


def use(model):
    """from here on P2's functions solve this model."""
    L.solve = lambda kind, Rt, const=None, n=200, start=1.0: solve(model, kind, float(Rt), n, start)


def near_rows():
    """solves within 2% of a row in viscosity, across flow names that are the same problem to these models."""
    names = {"channel": (("channel", "Re_tau", 1), ("open_channel", "Re_b", 2)), "pipe": (("pipe", "Re_b", 2), ("pipe", "Re_D", 2)), "couette": (("couette", "Re_c", 2),)}
    out = {}
    for s in SOLVED:
        for flow, key, i in names[s[0]]:
            for row in ROWS:
                if row["flow"] == flow and key in row["inputs"]:
                    off = s[i] / row["inputs"][key] - 1
                    if abs(off) <= 0.02:
                        old = out.get((s[0], flow, row["inputs"][key]))
                        out[(s[0], flow, row["inputs"][key])] = off if old is None or abs(off) < abs(old) else old
    return out


# ------------------------------------------------------------------------------------ second codes, on 15a only
def second(model, Rt, fine):
    """y+, S+ of the channel from the independent code (spectral elements)."""
    if model == "ssglrr":
        case = R2.make_case("channel", dict(Re_tau=Rt, utau=1.0))
        width = max(5.0, math.log(Rt))    # elements clustered so that the first stays near y+ 0.5 to 1 (the validation runs, up to Re_tau 1000, use 5)
        P = R2.Problem(case, R2.Mesh(case, 20, 4, b=width))
        x, ok, _, _ = R2.solve(P, R2.start_state(P, 1.0))
        for ne in (40, 60) if fine else (40,):
            Q = R2.Problem(case, R2.Mesh(case, ne, 4, b=width))
            x, ok, _, _ = R2.solve(Q, R2.transfer(P, x, Q), dt0=1.0)
            P = Q
        y, U = P.mesh.nodes, x[:P.N][P.names.index("U")::P.nf]
    else:
        lev = [20, 40, 80] if fine else [20, 40]
        case = dict(flow="channel", Re_tau=Rt, utau=1.0)
        if model == "ke":
            q = b1d_ke_second.refine(case, lev, 5, 0.0, False, {})
            ok, S, U = q["ok"], q["S"], q["U"]
        else:
            q = b1d_second.refine(case, model, lev, 5, 0.0, False, {})
            ok, S, U = q[2], q[4], q[5]
        y = np.r_[0, np.geomspace(0.1 / Rt, 0.999, 4000)]
        U = np.r_[0, S.mesh.eval(U[:S.mesh.nn], y[1:])]
    if not ok:
        raise RuntimeError(f"second code {model} {Rt} did not converge")
    yp = y * Rt
    return yp, CubicSpline(yp, U)(yp, 1)


def second_15a(job):
    model, Rt, fine = job
    try:
        y, S = second(model, Rt, fine)
    except Exception as e:  # noqa: BLE001  reported, not hidden
        return job, f"{type(e).__name__}: {e}"
    b = np.linspace(60, 100, 41)
    s = CubicSpline(y, S)(b)
    return job, 100 * (np.mean(np.sqrt(1 - b / Rt - s) / s / (b * (1 - b / Rt) ** L.P_EXP)) / L.KAPPA - 1)


# ------------------------------------------------------------------------------------ the split (plan, section 7)
BAND = np.linspace(60, 100, 41)


def simulation_split(n):
    d = ROOT / "data/wall_budget_dns/channel_lee_moser"
    m, v, b = (np.loadtxt(d / f"LM_Channel_{n}_{t}.dat", comments="%") for t in ("mean_prof", "vel_fluc_prof", "RSTE_k_prof"))
    at = lambda y, f: CubicSpline(y, f)(BAND)  # noqa: E731
    uv, S, k, P = at(v[:, 1], np.abs(v[:, 5])), at(m[:, 1], m[:, 3]), at(v[:, 1], v[:, 2:5].sum(1) / 2), at(b[:, 1], b[:, 2])
    e = at(b[:, 1], np.abs(b[:, 7]))
    return {"-uv": uv, "k": k, "eps": e, "P/eps": P / e, "S": S}


def model_split(r):
    at = lambda f: CubicSpline(r["y"], f)(BAND)  # noqa: E731
    uv, S, e = at(r["uv"]), at(r["S"]), at(r["eps"])
    return {"-uv": uv, "k": at(r["k"]), "eps": e, "P/eps": uv * S / e, "S": S}


mean_ln = lambda a, b: 100 * float(np.mean(np.log(a / b)))  # noqa: E731


def one(job):
    """all of one model on one grid."""
    model, n = job
    SOLVED.clear()
    use(model)
    v = L.report(None, L.data(L.ALL), n)
    sims = L.data(("channel 1000", "channel 5200"))
    r = {c: solve(model, "channel", float(sims[c]["Rt"]), n) for c in sims}
    v["gap of the total stress"] = max(solve(model, k, float(s["Rt"]), n)["balance"] for k, s in ((q["kind"], q) for q in L.data(L.ALL).values()))
    split = None if model in NO_K else {c: model_split(q) for c, q in r.items()}
    return model, n, v, split, near_rows()


def tenfold(model):
    use(model)
    return model, None if model == "v1" else L.starts(None)


def verdicts(model, v):
    ok = L.passes(v)
    if model in NO_K:
        ok["10"] = 0.37 <= v["10 kappa"] <= 0.42
    ok.pop("9")
    return ok


def lines():
    sim_a, sim_c = L.simulated()
    print(f"simulations: 15a {sim_a[0]:+.1f} (1000), {sim_a[1]:+.1f} (5200); 15c {sim_c:+.1f}\n")
    with Pool(4) as pool:
        out = pool.map(one, [(m, n) for m in MODELS for n in (200, 400)], chunksize=1)
        moved = {m for m in MODELS for x, y in [[o for o in out if o[0] == m]] if any(not L.grid_ok(k, x[2][k], y[2][k]) for k in x[2] if not k.startswith(("9", "gap")))}
        out += pool.map(one, [(m, 800) for m in moved], chunksize=1)
        ten = dict(pool.map(tenfold, MODELS, chunksize=1))
        two = dict(pool.map(second_15a, [(m, float(s["Rt"]), f) for m in MODELS if m != "v1" for s in L.data(("channel 1000", "channel 5200")).values() for f in (False, True)], chunksize=1))
    res = {(m, n): v for m, n, v, *_ in out}
    best = {m: max(n for q, n in res if q == m) for m in MODELS}
    print(f"{'finest grid':34s}" + "".join(f"{m + ' ' + str(best[m]):>13s}" for m in MODELS))
    unsettled = {}
    for k in res[MODELS[0], 200]:
        cells = []
        for m in MODELS:
            a, b = res[m, best[m] // 2][k], res[m, best[m]][k]
            bad = not k.startswith(("9", "gap")) and not L.grid_ok(k, a, b)
            if bad:
                unsettled.setdefault(m, []).append(k)
            cells.append(f"{b:12.4g}" + ("*" if bad else " "))
        if not k.startswith("9"):
            print(f"{k:34s}" + "".join(cells))
    print("* moves by more than the tolerance from the grid before: not settled\n")
    print("largest change between the two finest grids, 15a, points: " + ", ".join(f"{m} {max(abs(res[m, best[m]][k] - res[m, best[m] // 2][k]) for k in res[m, 200] if k.startswith('15a')):.3f}" for m in MODELS))
    print("tenfold start changes ln l or U_b+ by at most: " + ", ".join(f"{m} " + ("-" if t is None else f"{t:.1e}") for m, t in ten.items()))
    print("\n15a in the second code (coarse, fine) against the first, Re_tau 1000 and 5200")
    agree = {"v1": True}
    for m in MODELS[:-1]:
        txt, ok = [], True
        for c, s in L.data(("channel 1000", "channel 5200")).items():
            x, y = (two[m, float(s["Rt"]), f] for f in (False, True))
            v = res[m, best[m]][f"15a {c} kappa {L.KAPPA}"]
            if isinstance(x, str) or isinstance(y, str):
                ok = False
                txt.append(f"{x} | {y}")
            else:
                ok &= abs(y - v) <= 0.8 and abs(x - y) <= 0.8
                txt.append(f"{x:+.3f}, {y:+.3f} against {v:+.3f}")
        agree[m] = ok
        print(f"   {m}: " + "; ".join(txt) + ("" if ok else "   CODES DON'T AGREE or no result: no verdict on 15a"))
    print("\n15a taken apart: level of the model's own log layer at Re_tau 5186 over 0.401 (y+ 200 to 519), and the excess of y+ 60 to 100 over that layer")
    own = 100 * ((1 + sim_a[1] / 100) / (1 + sim_c / 100) - 1)
    print(f"   simulation: own layer {own:+.1f}; excess {sim_c:+.1f} (5186), {100 * ((1 + sim_a[0] / 100) / (1 + own / 100) - 1):+.1f} (1000)")
    for m in MODELS:
        v = res[m, best[m]]
        o = (1 + v[f"15a channel 5200 kappa {L.KAPPA}"] / 100) / (1 + v["15c excess over own log layer, 5200"] / 100)
        print(f"   {m}: own layer {100 * (o - 1):+.1f}; excess {v['15c excess over own log layer, 5200']:+.1f} (5186), {100 * ((1 + v[f'15a channel 1000 kappa {L.KAPPA}'] / 100) / o - 1):+.1f} (1000)")
    print("\nverdicts")
    pre = {"F": "friction", "14a": "14a", "14b": "14b", "15a": "15a", "15b": "15b", "15c": "15c", "16a": "16a", "16b": "16b", "10": "10", "L": "friction"}
    for m in MODELS:
        v = verdicts(m, res[m, best[m]])
        say = {k: "held" if ok else "MISSED" for k, ok in v.items()}
        for k in say:
            if any(q.startswith(pre[k]) for q in unsettled.get(m, [])) or (k == "15a" and not agree[m]):
                say[k] = "no verdict"
        print(f"   {m}: " + ", ".join(f"{k} {say[k]}" for k in ("15a", "14a", "14b", "15b", "15c", "16a", "16b", "10", "F", "L")) + ("   (10: kappa alone)" if m in NO_K else ""))
    print("\nthe split, mean over y+ 60 to 100, 100 ln: change from Re_tau 5186 to 1000")
    sim = {n: simulation_split(n) for n in (1000, 5200)}
    keys = list(sim[1000])
    print(f"   {'simulation':10s} " + "  ".join(f"{k} {mean_ln(sim[1000][k], sim[5200][k]):+6.1f}" for k in keys))
    sp = {m: s for m, n, _, s, _ in out if n == best[m] and s}
    for m, s in sp.items():
        print(f"   {m:10s} " + "  ".join(f"{k} {mean_ln(s['channel 1000'][k], s['channel 5200'][k]):+6.1f}" for k in keys))
    print("   level: model over simulation")
    for m, s in sp.items():
        for n in (1000, 5200):
            print(f"   {m:10s} Re_tau {n}: " + "  ".join(f"{k} {mean_ln(s[f'channel {n}'][k], sim[n][k]):+6.1f}" for k in keys))
    print("\nsolves within 2% of a benchmark row in viscosity (published or already scored models only)")
    rows = {}
    for m, _, _, _, near in out:
        for k, off in near.items():
            rows.setdefault(k, {})[m] = off
    for (kind, flow, val), who in sorted(rows.items()):
        print(f"   {kind} solves, row {flow} {val:.6g}: " + ", ".join(f"{m} {100 * o:+.1f}%" for m, o in who.items()))


def budget():
    """k budget of the stress model at y+ 60, 80, 100 over its production, beside the simulation's."""
    d = ROOT / "data/wall_budget_dns/channel_lee_moser"
    for c, s in L.data(("channel 1000", "channel 5200")).items():
        r = solve("ssglrr", "channel", float(s["Rt"]), 400)
        P = r["uv"] * r["S"]
        b = np.loadtxt(d / f"LM_Channel_{c.split()[1]}_RSTE_k_prof.dat", comments="%")
        for a in (60.0, 80.0, 100.0):
            p, e = (float(CubicSpline(r["y"], f)(a)) for f in (P, r["eps"]))
            t = [float(CubicSpline(b[:, 1], b[:, i])(a)) for i in range(2, 8)]
            print(f"   {c} y+ {a:.0f}: model production {p:.5f}, dissipation/production {e / p:.3f}, diffusion/production {e / p - 1:+.3f} | simulation {t[0]:.5f}, {abs(t[5]) / t[0]:.3f}, {(t[1] + t[2] + t[4]) / t[0]:+.3f}")


if __name__ == "__main__":
    step = sys.argv[1] if len(sys.argv) > 1 else ""
    if step == "dry":
        for m in sys.argv[2:] or MODELS:
            for kind, Rt in (("channel", 7000.0), ("pipe", 7000.0), ("couette", 3000.0), ("couette", 400.0)):
                try:
                    a, b = solve(m, kind, Rt, 200), solve(m, kind, Rt, 400)
                    print(f"{m} {kind} {Rt:.0f}: gap of the total stress {b['balance']:.0e}; 200 to 400 cells: U_b+ {b['Ub'] / a['Ub'] - 1:+.0e}, ln l at y+ 5, 20, 80 "
                          + " ".join(f"{float(L.lnl(b, q) - L.lnl(a, q)):+.0e}" for q in (5.0, 20.0, 80.0)), flush=True)
                except RuntimeError as e:
                    print(m, kind, Rt, "FAILED", e, flush=True)
    elif step == "lines":
        lines()
        print("\nk budget of the stress model")
        budget()
    else:
        sys.exit(__doc__)
