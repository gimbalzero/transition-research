"""The direct search for a steady state (src/turbmom/v2_bench_newton.py) on the bench's small case, Re_tau 20: the checks of reports/turbmom_ops/push/bench/direct_search.md.
Every solve is announced to the row guard before it and given both numbers after it; nothing is handed back unless the guard is clear.  No bulk velocity is printed."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
import turbmom_v2_bench_form1c as form  # noqa: E402
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom import v2_bench as B  # noqa: E402
from turbmom import v2_bench_cap  # noqa: E402
from turbmom import v2_bench_newton as N  # noqa: E402
from turbmom import v2_bench_run as Go  # noqa: E402
from turbmom_v2_bench_checks import line, stirring  # noqa: E402

v2_bench_cap.one = Go.cap_tight


def guarded(ch, solve):
    """solve() -> U, R, rest"""
    guard = RowGuard("bench, direct search", log=lambda *a: None)
    with guard.solve("plane", Re_tau=20) as c:
        U, R, rest = solve()
        c.result(Re_tau=20, Re_b=20 * float((ch.phi.T @ ch.w) @ U / 2))
    guard.close()
    return U, R, rest


def known(whole):
    """the steady state by rounds and mixing, as in C7"""
    ch = form.channel()
    memory = N.Memory(whole=whole)

    def solve():
        find = B.Search(ch, memory, B.ages(*form.AGES), stirring(ch, 2.5))
        U, R, look, _ = find.settle(*Go.start(ch, 60.0), 0.01, 200, 1.0, 0.1, still=1e-3, top=0.05)
        U, R, look, ok = find.mix(U, R, 0.05, 80, still=1e-6)
        return U, R, ok
    return guarded(ch, solve)


def late(whole):
    """real time, stirred, energy 60 without a past, nothing dropped, to t = 3: the kind of start the search is meant for"""
    ch, out = form.channel(), {}

    def solve():
        r = Go.RealTime(ch, *Go.start(ch, 60.0), 0.04, 4.0, Q=stirring(ch, 2.5), whole=whole)
        for _ in range(75):
            r.step()
        m = r.m
        ev = B.evaluate(ch, N.Memory(whole=whole), m.U, m.R, B.ages(5e-3, 1.2, 12))
        out["apart"] = N.apart(ch, B.exchange(ev, m.R), m.exchange(m.R, m.G, m.old))
        out.update(N.drift(ch, m.R, m.old, 0.04, 1.0))
        return m.U, m.R, out
    return guarded(ch, solve)


def search(job):
    name, whole, U, R, stir = job
    ch, told = form.channel(), []
    Q = stirring(ch, 2.5) * stir
    newton = N.Newton(ch, N.Memory(whole=whole), B.ages(*form.AGES), Q, tell=told.append)
    out = {}

    def solve():
        if name == "10% off":                                            # the derivative along the guide's direction, at four sizes of the difference
            newton.scale(U, R)
            F, ev = newton.balance(U, R)
            newton.memory.count = newton.memory.seen.copy()
            z = newton.prepare(U, R, ev)(F)
            sl = {e: newton.slope((U, R), F, z, e) for e in (1e-5, 1e-6, 1e-7, 1e-8)}
            out["slopes"] = [newton.norm(tuple(a - b for a, b in zip(sl[e], sl[1e-7]))) / newton.norm(sl[1e-7]) for e in (1e-5, 1e-6, 1e-8)]
            newton.evaluations = 0
        saved = []
        U1, R1, word, notes = newton.solve(U, R, keep=saved.append)
        n = newton.evaluations
        if name == "late real-time state":                               # stopped after the third step and gone on
            U2, R2, *_ = newton.solve(None, None, st=saved[2])
            out["resume"] = np.array_equal(U1, U2) and np.array_equal(R1, R2)
        m = N.lines(ch, newton.memory, newton.s, U1, R1, Q)
        out.update(word=word, notes=notes, lines=m, path=[float(t.split("-> ")[1].split()[0]) for t in told], n=n)
        return U1, R1, out
    return guarded(ch, solve)


if __name__ == "__main__":
    ch = form.channel()
    off = lambda A, B_: (abs(ch.total(A[1]) / ch.total(B_[1]) - 1), abs(np.abs(ch.stress(A[1])).max() / np.abs(ch.stress(B_[1])).max() - 1), np.linalg.norm(A[0] - B_[0]) / np.linalg.norm(B_[0]))
    say = lambda w: "births whole" if w else "births as projector"
    with ProcessPoolExecutor(4) as ex:
        old, near = ex.map(known, (False, True)), ex.map(late, (False, True))
        old, near = list(old), list(near)
        rng = np.random.default_rng(1)
        shake = np.where(np.arange(ch.nw) > 0, np.exp(rng.uniform(-0.4, 0.4, ch.nw)), 1)[:, None, None]
        jobs = []
        for w in (False, True):
            U, R, _ = old[w]
            jobs += [("10% off", w, 0.9 * U, 1.1 * R, 1.0), ("each wave off by up to half", w, 0.9 * U, shake * R, 1.0), ("late real-time state", w, near[w][0], near[w][1], 1.0), ("stirring taken away", w, U, R, 0.0)]
        jobs.append(("made-up start", False, *Go.start(ch, 60.0), 1.0))
        got = list(ex.map(search, jobs))
    print("row guard: clear for all solves")
    print("the point-by-point momentum line of the plan can't be met here by any state: its floor with 12 modes is %.1e" % got[0][2]["lines"]["floor"])
    d = near[1][2]
    for w in (False, True):
        d = near[w][2]
        print("late real-time state, %s: exchange with a constant past against the run's own: %.1f%% apart; change in the last unit %.1f%% of R, over the one before p = %.2f, cosine %.2f; distance from the steady state: energy %.1f%%" % (
            say(w), 100 * d["apart"], 100 * d["change"], d["p"], d["cosine"], 100 * off(near[w], old[w])[0]))
    for (name, w, *_), (U, R, o) in zip(jobs, got):
        print("\n%s, %s: %s after %d steps, %d directions, %d evaluations; rate, budget and the mean flow's own momentum within the tenfold lines: %s; averages possible: %s" % (
            name, say(w), o["word"], o["notes"]["steps"], o["notes"]["directions"], o["n"], o["lines"]["rate"] < 1e-3 and o["lines"]["budget"] < 5e-4 and o["lines"]["own_momentum"] < 5e-4, o["lines"]["possible"]))
        if name != "stirring taken away":
            print("  against the state found by rounds: energy %s, largest <uv> %s, mean flow %s" % tuple("%.0e" % x if x > 1e-3 else "below 1e-3" for x in off((U, R), old[w])))
        print("  powers of ten of the balance, step by step:", " ".join("%.0f" % np.log10(b) if b > 1e-6 else "under -6" for b in o["path"]))
    print()
    line("D1", "derivative at difference sizes 1e-5, 1e-6, 1e-8 against 1e-7", [x for _, _, o in got if "slopes" in o for x in o["slopes"]], 1e-3)
    line("D2", "steady state found again from 10% off, both ways of births: energy, largest <uv>, mean flow", [x for j, g in zip(jobs, got) if j[0] == "10% off" for x in off(g, old[j[1]])], 1e-3)
    line("D3", "the same from each wave off by up to half", [x for j, g in zip(jobs, got) if j[0].startswith("each") for x in off(g, old[j[1]])], 1e-3)
    line("D4", "the same from a late real-time state", [x for j, g in zip(jobs, got) if j[0].startswith("late") for x in off(g, old[j[1]])], 1e-3)
    words = [g[2]["word"] for j, g in zip(jobs, got) if j[0] == "stirring taken away"]
    print("D5  stirring taken away: must be called laminar; it is called:", "; ".join(words))
    line("D6", "births whole against births as projector, steady states: energy, largest <uv>, mean flow", off(old[1], old[0]), 1e-3)
    print("stop and resume bit-identical:", all(o["resume"] for _, _, o in got if "resume" in o))
