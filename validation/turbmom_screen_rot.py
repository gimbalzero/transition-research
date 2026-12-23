"""Screen S-ROT, runs 2 (constant swaps) and 1 (rotation sweep). Screen-grade: off the benchmark rows, no rule of ours.

Run:  OMP_NUM_THREADS=1 python validation/turbmom_screen_rot.py        (4 processes; SCREEN_ROT_PROCS changes it)
Plan (committed first): reports/turbmom_ops/b1d/screen_rotation_response_plan.md, sections 5 to 7.
Finished jobs are saved in reports/turbmom_ops/b1d/screen_rot_runs.jsonl and reused; UNIFY_FRESH=1 solves all again.
The variants are made here by setting both columns of the published constants equal inside `variant`; src/ is unchanged.
"""
import json
import multiprocessing as mp
import os
import signal
import sys
from contextlib import contextmanager
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402
from turbmom import b1d_ssglrr_rows as rows  # noqa: E402
from turbmom import b1d_ssglrr_tmr as tmr  # noqa: E402
from turbmom import b1d_rsm_screen as eb  # noqa: E402

SAVE = ROOT / "reports" / "turbmom_ops" / "b1d" / "screen_rot_runs.jsonl"
CAP = 20 * 60
RAPID, SLOW = ("c3", "c3s", "c4", "c5"), ("c1", "c1s", "c2")
# name: (keys, column): 0 = the omega (LRR, near wall) column, 1 = the epsilon (SSG, outer) column
VARIANTS = {"published": ((), 0), "P-SSG": (SLOW + RAPID, 1), "P-LRR": (SLOW + RAPID, 0), "RAP-SSG": (RAPID, 1),
            "SLOW-SSG": (SLOW, 1), "SCALE-eps": (("al", "be"), 1)}
SECOND_KEY = dict(al="al", be="be", c1="C1", c1s="C1s", c2="C2", c3="C3", c3s="C3s", c4="C4", c5="C5")
CH_RO = (0.0, 0.45, 0.9, 1.2)
PIPE_N = (0.5, 1.0)                                     # N = 0 is a benchmark row (plan section 2)
SWEEP_RO = (0.0, 0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.9, 1.05, 1.2, 1.35, 1.5)
SWEEP_REB = (20000, 10000, 5000)
PIPE_REB = 44001


@contextmanager
def variant(name):
    """Both columns of the named constants equal to one of them, in both codes; restored on exit."""
    keys, col = VARIANTS[name]
    saved = dict(m.COEF), dict(tmr.IN), dict(tmr.OUT)
    try:
        for k in keys:
            value = saved[0][k][col]
            m.COEF[k] = (value, value)
            s = SECOND_KEY[k]
            tmr.IN[s] = tmr.OUT[s] = (saved[1] if col == 0 else saved[2])[s]
        yield
    finally:
        for d, old in zip((m.COEF, tmr.IN, tmr.OUT), saved):
            d.clear()
            d.update(old)


# ----- simulation values ---------------------------------------------------------------------------------------------
def channel_table():
    t = eb.numeric(ROOT / "data" / "rotating_channel_dns" / "brethouwer2017_table1.dat")
    return {reb: t[t[:, 0] == reb][:, 1:] for reb in SWEEP_REB}          # Ro, Re_tau, Re_tau_u, Re_tau_s


def guess(reb, ro):
    t = channel_table()[reb]
    return float(np.interp(ro, t[:, 0], t[:, 1])) / reb


def pipe_dns():
    return {p["N"]: p for p in eb.rotating_pipe_points()}


def guard(flow, **inputs):
    """No case on a benchmark row, the plain flows included when the rotation is zero."""
    m.check_not_a_row(flow, **inputs)
    if flow == "rotating_channel" and inputs["Ro"] == 0:
        t = channel_table()[inputs["Re_b"]]
        m.check_not_a_row("channel", Re_tau=float(t[t[:, 0] == 0][0, 1]))
    if flow == "rotating_pipe" and inputs["N"] == 0:
        m.check_not_a_row("pipe", Re_b=inputs["Re_b"])


# ----- first code ------------------------------------------------------------------------------------------------------
def build(flow, p, stretch=None):
    kw = {} if stretch is None else dict(stretch=stretch)
    if flow == "rotating_channel":
        return m.rotating_channel(p["Re_b"], p["Ro"], guess(p["Re_b"], p["Ro"]), **kw)
    return m.rotating_pipe(p["Re_b"], p["N"], float(np.sqrt(pipe_dns()[p["N"]]["lam_dns"] / 8)), **kw)


def read(flow, sol, q):
    """Friction velocity over the bulk velocity on each wall (channel) or lambda (pipe), and k/(omega nu)."""
    tau = sol.wall_stress(q)
    out = (dict(u=float(np.sqrt(abs(tau[0][0]))), s=float(np.sqrt(abs(tau[1][0])))) if flow == "rotating_channel"
           else dict(lam=float(8 * abs(tau[1][1]))))
    out["kw"] = float(sol.k_omega_ratio(q))
    return out


def moved(a, b):
    return max(abs(a[k] / b[k] - 1) for k in b if k != "kw")


def ladder(flow, p, factor):
    """One start: 100, 200, 400, 800 cells, on to 3200 while the last two differ by more than 0.1 %."""
    out, q, n_from, grids = {}, None, None, [100, 200, 400, 800, 1600, 3200]
    for n in grids:
        sol, qn, ok = rows.solve_on(build(flow, p), n, factor, q, n_from)
        out[str(n)] = read(flow, sol, qn) if ok else None
        if ok:
            q, n_from = qn, n
        if n >= 800:
            a, b = out.get(str(n // 2)), out[str(n)]
            if a and b and moved(a, b) <= 1e-3:
                return dict(converged=True, n=n, value=b, grids=out)
    return dict(converged=False, grids=out)


def sweep_ros(reb):
    """At Re_b 10000, Ro = 0 is the plain channel row Re_tau 547 and at Ro = 0.05 the two-wall mean friction is within
    1 % of it (found after the first runs; coordinator's ruling: a proxy for a row's value is the row)."""
    return [r for r in SWEEP_RO if not (reb == 10000 and r < 0.1)]


def sweep(reb, direction, n):
    """Continuation in Ro on n cells with one grid for all Ro (low Ro left out at Re_b 10000: see `sweep_ros`)."""
    ros = sweep_ros(reb)
    ros = ros if direction == "up" else ros[::-1]
    stretch = m.stretch_for(guess(reb, 0.0) * reb, n=200)
    out, q, drive = {}, None, None
    for ro in ros:
        p = dict(Re_b=reb, Ro=ro)
        guard("rotating_channel", **p)
        case = build("rotating_channel", p, stretch)
        if drive is not None:
            case.f = drive
        sol, qn, ok = rows.solve_on(case, n, 1, q, n if q is not None else None)
        if ok:
            out["%g" % ro] = read("rotating_channel", sol, qn)
            q, drive = qn, sol.case.f
        else:
            out["%g" % ro] = None
    return dict(points=out)


def second(flow, p):
    out, q = {}, None
    for n in (400, 800):
        kw = dict(Re_b=p["Re_b"])
        if flow == "rotating_channel":
            kw.update(Ro=p["Ro"], utau=guess(p["Re_b"], p["Ro"]))
            beta = 3.8
        else:
            kw.update(N=p["N"], utau=float(np.sqrt(pipe_dns()[p["N"]]["lam_dns"] / 8)))
            beta = 4.0
        c = tmr.Case(flow, n, beta=beta, **kw)
        try:
            q = c.solve(maxit=3000)
        except Exception as e:                              # reported as no value, never patched
            out[str(n)] = None
            out["error %d" % n] = type(e).__name__
            continue
        v = c.outputs(q)
        if flow == "rotating_channel":
            out[str(n)] = dict(u=float(v["Retau_unstable"]) / p["Re_b"], s=float(v["Retau_stable"]) / p["Re_b"])
        else:
            out[str(n)] = dict(lam=float(v["lambda"]))
    return out


def ebrsm(ro):
    """EB-RSM (b1d_rsm, unchanged) with the S-RSM screen's own run_point."""
    t = channel_table()[20000]
    _, ret, ru, rs = t[t[:, 0] == ro][0]
    p = dict(name="Ro %g" % ro, Re_b=20000.0, Ro=ro, dns=dict(unstable=(ru / 20000)**2, stable=(rs / 20000)**2),
             Retau=(ru, rs))
    guard("rotating_channel", Re_b=20000, Ro=ro)
    status, fine, two = eb.run_point("rotch", eb.rotating_channel_case, p, log=lambda *a: None)
    get = lambda r: dict(u=float(np.sqrt(r["fr"]["unstable"])), s=float(np.sqrt(r["fr"]["stable"])))  # noqa: E731
    return dict(status=status, n=fine["n"] if fine["ok"] else None, value=get(fine) if fine["ok"] else None,
                second=get(two) if status != "ok" and two["ok"] else None)


# ----- jobs -------------------------------------------------------------------------------------------------------------
def jobs():
    out = []
    cases = [("rotating_channel", dict(Re_b=20000, Ro=r)) for r in CH_RO] + \
            [("rotating_pipe", dict(Re_b=PIPE_REB, N=n)) for n in PIPE_N]
    for v in VARIANTS:
        for flow, p in cases:
            for factor in (1, 10):
                out.append(dict(kind="ladder", variant=v, flow=flow, p=p, factor=factor))
            out.append(dict(kind="second", variant=v, flow=flow, p=p))
    for reb in SWEEP_REB:
        for direction in ("up", "down"):
            for n in (400, 800):
                out.append(dict(kind="sweep", reb=reb, direction=direction, n=n))
        for ro in (sweep_ros(reb)[0], 1.5):                                  # the two starts at both ends
            for factor in (1, 10):
                out.append(dict(kind="ladder", variant="published", flow="rotating_channel",
                                p=dict(Re_b=reb, Ro=ro), factor=factor))
    for ro in (0.0, 1.2):
        out.append(dict(kind="ebrsm", ro=ro))
    seen, uniq = set(), []
    for j in out:
        k = key(j)
        if k not in seen:
            seen.add(k)
            uniq.append(j)
    return uniq


def key(job):
    return json.dumps(job, sort_keys=True)


class Capped(Exception):
    pass


def _alarm(*_):
    raise Capped()


def run(job):
    np.seterr(all="ignore")
    signal.signal(signal.SIGALRM, _alarm)
    signal.alarm(CAP)
    try:
        if job["kind"] == "sweep":
            res = sweep(job["reb"], job["direction"], job["n"])
        elif job["kind"] == "ebrsm":
            res = ebrsm(job["ro"])
        else:
            guard(job["flow"], **job["p"])
            with variant(job["variant"]):
                res = (ladder(job["flow"], job["p"], job["factor"]) if job["kind"] == "ladder"
                       else second(job["flow"], job["p"]))
    except Capped:
        res = dict(converged=False, capped="20 min")
    except Exception as e:
        res = dict(converged=False, error="%s: %s" % (type(e).__name__, e))
    finally:
        signal.alarm(0)
    return job, res


def results():
    done = {}
    if SAVE.exists() and not os.environ.get("UNIFY_FRESH"):
        for line in SAVE.read_text().splitlines():
            r = json.loads(line)
            done[key(r["job"])] = r["result"]
    todo = [j for j in jobs() if key(j) not in done]
    if todo:
        with mp.Pool(int(os.environ.get("SCREEN_ROT_PROCS", "4")), maxtasksperchild=1) as pool, \
                open(os.devnull if os.environ.get("UNIFY_FRESH") else SAVE, "a") as fh:
            for job, res in pool.imap_unordered(run, todo, chunksize=1):
                done[key(job)] = res
                fh.write(json.dumps(dict(job=job, result=res), sort_keys=True) + "\n")
                fh.flush()
                print("done %d/%d %s" % (len(done), len(jobs()), key(job)), file=sys.stderr, flush=True)
    return done


if __name__ == "__main__":
    np.seterr(all="ignore")
    import turbmom_screen_rot_report_common  # noqa: E402  (it calls results())
    turbmom_screen_rot_report_common.report()
