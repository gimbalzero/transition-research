"""The direct search for a steady state (src/turbmom/v2_bench_newton.py) on small cases: condition 7 of the ruling on reports/turbmom_ops/push/bench/direct_search.md.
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
AGES = (0.01, 1.15, 10)                                                  # those of the search itself


def guarded(ch, solve):
    """solve() -> U, R, rest"""
    Re = 1 / ch.nu
    guard = RowGuard("bench, direct search", log=lambda *a: None)
    with guard.solve("plane", Re_tau=Re) as c:
        U, R, rest = solve()
        c.result(Re_tau=Re, Re_b=Re * float((ch.phi.T @ ch.w) @ U / 2))
    guard.close()
    return U, R, rest


def hard():
    """3 x 3 waves, 18 modes, Re_tau 60"""
    return B.Channel(B.Even(2, 2, np.pi, np.pi / 2), 18, 1 / 60, threads=1)


def known(whole):
    """the steady state of the stirred case by rounds and mixing, as in C7, on the ages of the search"""
    ch = form.channel()

    def solve():
        find = B.Search(ch, N.Memory(whole=whole), B.ages(*AGES), stirring(ch, 2.5))
        U, R, look, _ = find.settle(*Go.start(ch, 60.0), 0.01, 200, 1.0, 0.1, still=1e-3, top=0.05)
        U, R, look, ok = find.mix(U, R, 0.05, 80, still=1e-6)
        return U, R, ok
    return guarded(ch, solve)


def late(_):
    """real time, stirred, energy 60 without a past, nothing dropped, births whole, to t = 3: the kind of start the search is meant for"""
    ch = form.channel()

    def solve():
        r = Go.RealTime(ch, *Go.start(ch, 60.0), 0.04, 4.0, Q=stirring(ch, 2.5), whole=True)
        for _ in range(75):
            r.step()
        m = r.m
        ev = B.evaluate(ch, N.Memory(whole=True), m.U, m.R, B.ages(*AGES))
        return m.U, m.R, dict(N.drift(ch, m.R, m.old, 0.04, 1.0), apart=N.apart(ch, B.exchange(ev, m.R), m.exchange(m.R, m.G, m.old)))
    return guarded(ch, solve)


def made(_):
    """check (i): a made-up state, made steady by a made-up stirring and a made-up force on the mean flow.  The numbers are no flow's"""
    ch = hard()

    def solve():
        U, R = Go.start(ch, 1.0)
        ev = B.evaluate(ch, N.Memory(whole=True), U, R, B.ages(*AGES))
        dR, dU = B.residual(ch, ev, U, R)
        dR[:, 0] = 0
        return U, R, dict(Q=-dR, force=-dU, cuts=max(ev["info"]["cuts"]), kept=ev["info"]["kept"], n=ch.n)
    return guarded(ch, solve)


def failing(job):
    """a cap solver that says of every map that it has no certificate"""
    M, _, c = Go.cap_tight(job)
    return M, False, c


failing.tight = True


def search(job):
    name, whole, U, R, Q, force = job
    ch, told = hard() if name.startswith("made steady") else form.channel(), []
    newton = N.Newton(ch, N.Memory(whole=whole), B.ages(*AGES), Q, force, tell=told.append)
    if name == "forced: linear solve":
        newton.MOST = 1
    out = {}

    def solve():
        if "slope" in name:                                              # along the guide's direction
            newton.scale(U, R)
            F, ev = newton.balance(U, R)
            newton.memory.count = newton.memory.seen.copy()
            z = newton.prepare(U, R, ev)(F)
            sl = {e: newton.slope((U, R), F, z, e) for e in (1e-5, 1e-6, 1e-7)}
            out["slopes"] = [newton.norm(tuple(a - b for a, b in zip(sl[e], sl[1e-6]))) / newton.norm(sl[1e-6]) for e in (1e-5, 1e-7)]
            newton.evaluations = 0
        saved = []
        U1, R1, n = newton.solve(U, R, keep=saved.append)
        out["evaluations"] = newton.evaluations
        if name == "late real-time state":                               # stopped after the third step and gone on
            U2, R2, _ = newton.solve(st=saved[2])
            out["resume"] = np.array_equal(U1, U2) and np.array_equal(R1, R2)
        if name == "forced: map":
            v2_bench_cap.one = failing
        word, m = newton.word(U1, R1, n, point=False)
        v2_bench_cap.one = Go.cap_tight
        out.update(word=word, n=n, told=told)
        return U1, R1, out
    try:
        return guarded(ch, solve)
    except Exception as x:
        if type(x).__module__ != "b1d_row_guard":
            raise
        return None                                                      # refused or stopped: nothing of this solve is given


if __name__ == "__main__":
    ch, big = form.channel(), hard()
    off = lambda c, A, B_: (abs(c.total(A[1]) / c.total(B_[1]) - 1), abs(np.abs(c.stress(A[1])).max() / np.abs(c.stress(B_[1])).max() - 1), np.linalg.norm(A[0] - B_[0]) / np.linalg.norm(B_[0]))
    Q = stirring(ch, 2.5)
    with ProcessPoolExecutor(4) as ex:
        a, b, near, m = ex.submit(known, False), ex.submit(known, True), ex.submit(late, 0), ex.submit(made, 0)
        old, near, m = {False: a.result(), True: b.result()}, near.result(), m.result()
        rng = np.random.default_rng(1)
        shake = np.where(np.arange(ch.nw) > 0, np.exp(rng.uniform(-0.4, 0.4, ch.nw)), 1)[:, None, None]
        U, R, _ = old[True]
        V, P, o = m
        top = np.linalg.eigvalsh(P)[..., -1][..., None, None] * np.eye(big.n)
        jobs = [("10% off, slope, projector", False, 0.9 * old[False][0], 1.1 * old[False][1], Q, 0), ("10% off, slope", True, 0.9 * U, 1.1 * R, Q, 0), ("each wave off by up to half", True, 0.9 * U, shake * R, Q, 0),
                ("late real-time state", True, near[0], near[1], Q, 0), ("made steady (i), 2% off, slope", True, 0.98 * V, 1.02 * P, o["Q"], o["force"]), ("made steady (ii), another kept set", True, 0.98 * V, 1.02 * P + 3e-6 * top, o["Q"], o["force"]),
                ("stirring taken away", True, U, R, 0 * Q, 0), ("stirring taken away, a hundredth of the energy", True, U, 0.01 * R, 0 * Q, 0), ("made-up start", True, *Go.start(ch, 60.0), Q, 0),
                ("forced: linear solve", True, near[0], near[1], Q, 0), ("forced: map", True, 0.9 * U, 1.1 * R, Q, 0)]
        got = list(ex.map(search, jobs))
    print("row guard: clear for all solves but those named below\nages 0.01, 1.15, 10; words read without the point-by-point momentum line, which no state of 12 modes can meet")
    d = near[2]
    print("late real-time state: exchange with a constant past against the run's own %.1f%% apart; change in the last unit %.1f%% of R, p = %.2f, cosine %.2f; energy %.1f%% from the steady state's" % (100 * d["apart"], 100 * d["change"], d["p"], d["cosine"], 100 * off(ch, near, old[True])[0]))
    print("made-up steady state: at most %d motions cut at an age; kept in a block and wave %d to %d of %d" % (o["cuts"], *o["kept"], o["n"]))
    miss = []
    for (name, w, *_), x in zip(jobs, got):
        if x is None:
            miss.append((np.inf,))
            print("\n%s: row guard refused or stopped; nothing of it is given" % name)
            continue
        A, S, g = x
        c, ref = (big, m) if name.startswith("made steady") else (ch, old[w])
        miss.append(off(c, (A, S), ref))
        n = g["n"]
        print("\n%s: word '%s'; %d steps, %d directions, %d evaluations, set renewed %d times" % (name, g["word"], n["steps"], n["directions"], g["evaluations"], n["renewed"]))
        for t in g["told"]:
            print("  " + t)
    print()
    pick = lambda *k: [x for j, y in zip(jobs, miss) if any(j[0].startswith(i) for i in k) for x in y]
    line("D1", "derivative at 1e-5 and 1e-7 of the state against 1e-6", [x for y in got if y and "slopes" in y[2] for x in y[2]["slopes"]], 1e-2)
    line("D2", "stirred steady state found again from 10% off, both ways of births: energy, largest <uv>, mean flow", pick("10%"), 1e-3)
    line("D3", "the same from each wave off by up to half", pick("each"), 1e-3)
    line("D4", "the same from a late real-time state", pick("late"), 1e-3)
    line("D5", "check (i), made steady, from 2% off", pick("made steady (i),"), 1e-3)
    line("D6", "check (ii), from another kept set", pick("made steady (ii)"), 1e-3)
    for j, y in zip(jobs, got):
        if j[0].startswith(("stirring", "forced")):
            print("words  %s: %s" % (j[0], y[2]["word"] if y else "row guard refused or stopped"))
    print("stop and resume bit-identical:", bool(got[3] and got[3][2]["resume"]))
