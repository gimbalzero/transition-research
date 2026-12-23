"""principle-c1r on the 1-D benchmark: version 1 (src/turbmom/b1d_v1.py, frozen) plus the fully rough wall of D90 revision 2
(src/turbmom/b1d_rough.py, form "origin").

A smooth case is handed to b1d_v1 itself, functions and inputs unchanged, so it is version 1 bit for bit.  A rough case
(row class rough_wall only) is solved here by SPEC section 4: two starts, grid pairs, the tighter tolerance, finer grids and
the Newton correction.  For Delta U+ the smooth and the rough solve and their difference move on together.
Nothing here compares a solution with a row's centre or band.
"""
from __future__ import annotations

import math

import numpy as np

from . import b1d_rough as R
from . import b1d_v1 as V

ROUGH = ("rough_pipe", "rough_channel")
MEASURE = "Uband_plus"                                 # the two rough_wall channel rows: mean over 0.2 <= y/h <= 0.3 (SPEC 4)


def solve(case, n, start=1, tol=1e-8, **kw):
    """({quantity: value}, largest nu_t/nu): version 1's own function for every case that is not a rough one."""
    if case["flow"] not in ROUGH:
        return V.solve(case, n, start, tol, **kw)
    return R.solve(case, n, start, tol)


def _state(case, n, ks, source=None):
    """(grid, nodes(z) -> (d, total stress, l^2, span, wall stress), nu) of the rough or the smooth solve of a rough case.
    z: the wall stress solved for (pipe), nothing in the channel."""
    pipe = case["flow"] == "rough_pipe"
    nu = 2.0 / case["Re_b"] if pipe else 1.0 / case["Re_tau"]
    g = V._one_wall(n, nu, case.get("utau", 0.05) if pipe else 1.0)

    def nodes(z):
        tw = float(z[0]) if pipe else 1.0
        ut = math.sqrt(tw)
        delta = R.shift(ks * ut / nu) * nu / ut if ks else 0.0
        span = 1.0 - delta
        d = delta + g.s * span
        tau = tw * (1 - d)
        l = V.length(d, d * ut / nu, np.abs(tau) / tw, 1 - d if pipe else 1.0)
        return d, tau if source is None else tau + source(d), l * l, span
    return g, nodes, nu


def probe(case, n, ks, S, z, quantity):
    """version 1's Newton-correction test (b1d_v1.Probe) on one converged solve.  quantity(S, d, span, z, g): the output."""
    g, nodes, nu = _state(case, n, ks)
    m, pipe = len(S), case["flow"] == "rough_pipe"
    big = V.top(S)

    def res(x):
        d, tau, l2, span = nodes(x[m:])
        r = V.shear_equation(x[:m], tau, nu, l2) / big
        return np.r_[r, g.integral(x[:m] * (1 - d) ** 2, span) - 1.0] if pipe else r

    def out(x):
        d, _, _, span = nodes(x[m:])
        return {"q": quantity(x[:m], d, span, x[m:], g)}

    span = nodes(z)[3]
    return V.Probe(np.r_[S, z], res, np.r_[np.full(m, big), [abs(v) for v in z]], out,
                   [(slice(0, m), lambda S: g.cumulative(S, span))])


def _band(S, d, span, z, g):
    y = np.linspace(0.2, 0.3, 2001)                    # as b1d_rough.channel
    return float(np.trapezoid(np.interp(y, d, g.cumulative(S, span)), y) / 0.1)


def level(case, n, start, tol, measure=True):
    """one grid: dict(n, parts {solve: value}, nut {solve: ratio}, out (the row's number), why (None or the failure),
    newton {solve: (correction, change of that solve's value)})."""
    pipe = case["flow"] == "rough_pipe"
    got = dict(n=n, parts={}, nut={}, out=None, why=None, newton={})
    try:
        for name, ks in ((("main", case["ks"]),) if pipe else (("smooth", 0.0), ("rough", case["ks"]))):
            values, nut = R.solve(dict(case, ks=ks), n, start, tol)
            value = values["lambda" if pipe else MEASURE]
            got["parts"][name], got["nut"][name] = value, nut
            if measure:
                z = [value / 8] if pipe else []
                _, nodes, nu = _state(case, n, ks)
                _, tau, l2, _ = nodes(z)
                q = (lambda S, d, span, z, g: 8 * z[0]) if pipe else _band
                worst, shift, _ = probe(case, n, ks, V.shear(tau, nu, l2), z, q).measure()
                got["newton"][name] = (worst, shift.get("q", math.inf))
    except (V.NoSolution, np.linalg.LinAlgError) as e:
        got.update(parts={}, nut={}, newton={}, why=f"{type(e).__name__}: {e}")
        return got
    p = got["parts"]
    got["out"] = p["main"] if pipe else p["smooth"] - p["rough"]
    return got


def start_record(case, start, limit, tol=1e-8, n0=V.N0, nmax=V.N_MAX, fine=V.FINE_N):
    """SPEC section 4 steps 2 and 3 from one start: ({solve: start record}, {solve or "dU": finer grids}, [levels used],
    [failed check solves]).  limit(value): the largest change allowed; for Delta U+ an absolute limit, met by each solve and by
    the difference."""
    names = ("main",) if case["flow"] == "rough_pipe" else ("smooth", "rough")
    levels, failed, pair, tight, n = [], [], None, None, n0
    while n <= nmax:
        levels.append(level(case, n, start, tol))
        if len(levels) > 1 and not levels[-1]["why"] and not levels[-2]["why"]:
            a, b = levels[-2:]
            if abs(b["out"] - a["out"]) <= limit(b["out"]) and all(
                    abs(b["parts"][s] - a["parts"][s]) <= limit(b["parts"][s]) for s in names):
                tight = level(case, n, start, tol / 10)
                if tight["why"] is None:
                    pair = (a, b)
                    break
                failed.append(f"start {start}, {n} intervals, tighter tolerance (step 3): {tight['why']}")
                tight = None
        n *= 2
    settled = len(levels)
    if pair:
        while levels[-1]["n"] < fine:
            levels.append(level(case, 2 * levels[-1]["n"], start, tol))
    out, finer = {}, {}
    failures = [f"{lv['n']} intervals: {lv['why']}" for lv in levels if lv["why"]]
    for s in names:
        r = dict(start=start, iteration_converged=True, tol=tol, tol_tight=tol / 10)
        last = pair or (tuple(levels[-2:]) if settled > 1 and not failed and not levels[-1]["why"] and not levels[-2]["why"]
                        else None)
        if last is None:
            r = dict(start=start, iteration_converged=False, grid=levels[-1]["n"],
                     attempts=(failures + failed) or ["no two successive grids solved"])
        else:
            a, b = last
            r.update(grids=[a["n"], b["n"]], values=[a["parts"][s], b["parts"][s]], nut_max=b["nut"][s])
        if pair:
            r["value_tight"] = tight["parts"][s]
        out[s] = r
    for s in names if len(names) == 1 else (*names, "dU"):
        values = [None if lv["why"] else lv["out"] if s == "dU" else lv["parts"][s] for lv in levels]
        labels = []
        if pair:
            base = pair[1]["out"] if s == "dU" else pair[1]["parts"][s]
            later = values[settled:]
            if any(v is None for v in later):
                labels.append(V.FAILED)
            if any(v is not None and abs(v - base) > limit(v) for v in later):
                labels.append(V.MOVED)
        finer[s] = dict(start=start, grids=[lv["n"] for lv in levels], values=values, labels=labels)
        if failures or failed:
            finer[s]["failures"] = failures + failed
    first = pair[0]["n"] if pair else 0
    return out, finer, [lv for lv in levels if lv["n"] >= first] + ([tight] if tight else []), failed


def records(case, limit, **kw):
    """the row record of a rough case: solves, finer_grids, failed_checks, newton_correction, newton_shift (in step-2 limits),
    in the format of tools/b1d_run_rows.py."""
    if case["flow"] not in ROUGH:
        raise ValueError("a smooth case is version 1's: b1d_v1.records")
    both = [start_record(case, k, limit, **kw) for k in (1, 2)]
    rec = dict(solves={s: dict(starts=[b[0][s] for b in both]) for s in both[0][0]},
               finer_grids={s: [b[1][s] for b in both] for s in both[0][1]}, failed_checks=both[0][3] + both[1][3],
               newton_correction={}, newton_shift={})
    for s in rec["solves"]:
        found = [(w, d / limit(lv["parts"][s])) for b in both for lv in b[2] if s in lv["newton"] for w, d in [lv["newton"][s]]]
        rec.update({k: dict(rec[k], **{s: v}) for k, v in V._held_fields(found).items()})
    return rec
