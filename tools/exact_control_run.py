"""One run of the exact equations cut to the bench's waves: python tools/exact_control_run.py RUN DIR      (reports/turbmom_ops/push/exact-control/plan.md)
RUN: E1, E2 (half the step), E3 (other draws), E0 (swirls acting on swirls switched off), T, TT (try stop, resume and going on; print a hash only).  COMPARE DIR: the lines between runs, and the word of C-exact.
After that word is committed, in every case: ON-E1, ON-E2, ON-E3 go on from the saved states to t = 30 (ON-T: tried on T, TT is the same without a stop); COMPARE30 DIR: the two answers for t = 20 to 30, no new word.
Through tools/run_resumable.sh: an existing state is always continued.  States hold the mean flow: they stay in DIR, outside the repository.  While a run goes on it prints its time only."""
import hashlib
import os
import sys
import time
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom.exact_control import Exact, bench_start, draw  # noqa: E402

END, RE = 20.0, 150.0
#       step, seed, swirls on swirls, draws, to
RUNS = {"E1": (0.004, 1, True, 128, END), "E2": (0.002, 1, True, 128, END), "E3": (0.004, 2, True, 128, END), "E0": (0.004, 1, False, 128, END), "T": (0.004, 3, True, 8, 1.0), "TT": (0.004, 3, True, 8, 1.5)}
ON = {"E1": 30.0, "E2": 30.0, "E3": 30.0, "T": 1.5}


def save(sim, path):
    tmp = Path(str(path) + ".tmp.npz")
    np.savez(tmp, **sim.state())
    os.replace(tmp, path)


def load(sim, path):
    with np.load(path) as f:
        sim.load(f)


def budget(q, unit=1.0):
    """per time unit: change of all kinetic energy less (work - losses), over the work.  Simpson's rule over the steps"""
    from scipy.integrate import simpson
    one = int(round(unit / (q[1, 0] - q[0, 0])))
    out = []
    for a in range(0, len(q) - one, one):
        p = q[a:a + one + 1]
        total, net = p[:, 1] + p[:, 4], p[:, 6] - p[:, 5] - p[:, 3]
        out.append((total[-1] - total[0] - simpson(net, x=p[:, 0])) / simpson(p[:, 6], x=p[:, 0]))
    return np.array(out)


def slope(t, x, a):
    s = t >= t[-1] - a - 1e-9
    return float(np.polyfit(t[s], np.log(x[s]), 1)[0])


def word(q, bulk, miss, end=END):
    """section 3 of real_time.md as reworded by the ruling (wording C), first line that fits, on the averages over the draws.  q: t, energy, largest <uv>, ...; bulk: only tested, never shown.
    Returns the word (None: go on) and the two slopes over the last 10 units"""
    t, E, uv = q[:, 0], q[:, 1], q[:, 2]
    if not (np.isfinite(q[:, :7]).all() and np.isfinite(bulk).all() and np.isfinite(miss).all()):
        return "didn't count", None
    if any(abs(x) > (0.02 if j == 0 else 0.01) for j, x in enumerate(miss)):
        return "didn't count", None
    if E.max() > 1e4:
        return "blew up", None
    last = t >= t[-1] - 5 - 1e-9
    if t[-1] >= 6 - 1e-9:
        for z in np.arange(6, int(t[-1] + 1e-9) + 1):                    # whole units: 5 of them with weak stress and falling energy
            k = np.interp(z - np.arange(5, -1, -1), t, E)
            if uv[(t >= z - 5 - 1e-9) & (t <= z + 1e-9)].max() < 0.01 and (np.diff(k) < 0).all():
                return "died", None
    if t[-1] < end - 1e-9:
        return None, None
    sl = slope(t, E, 10), slope(t, uv, 10)
    if max(x[last].max() / x[last].min() - 1 for x in (np.asarray(bulk), E, uv)) < 0.005:
        return "came to rest", sl
    if uv[t >= t[-1] - 10 - 1e-9].min() > 0.1:
        if max(map(abs, sl)) < 0.01:
            return "lives for 20 units", sl
        return "still fading" if min(sl) <= -0.01 else "still growing", sl
    return "no answer", sl


def make(name):
    dt, seed, on, draws, _ = RUNS[name]
    sim = Exact(7, 7, np.pi, np.pi / 2, 28, 30, 1 / RE, draws, swirls=on)
    U, R, miss, _ = bench_start(sim)
    assert miss < 1e-11
    sim.U, sim.c = U, draw(sim, R, seed)
    sim.set_step(dt)
    return sim


def run(name, folder):
    on = name.startswith("ON-")
    folder, base = Path(folder), name.removeprefix("ON-")
    end = ON[base] if on else RUNS[base][4]
    assert ROOT not in folder.resolve().parents, "states hold the mean flow: DIR must lie outside the repository"
    folder.mkdir(parents=True, exist_ok=True)
    path, closed = folder / f"{name}.npz", open(folder / f"{name}_guard.closed", "a")
    sim = make(base)
    if on and not path.exists():
        assert (folder / f"{base}_track.npy").exists(), "the run itself must have ended first"
        load(sim, folder / f"{base}.npz")
        print("goes on from the saved state at t = %.3f" % sim.t, flush=True)
    elif path.exists():
        load(sim, path)
        print("resumed at t = %.3f" % sim.t, flush=True)
    guard = RowGuard(f"exact control {name}", log=lambda *a: print(*a, file=closed, flush=True))
    unit = int(round(1 / sim.dt))
    with guard.solve("plane", Re_tau=RE) as s:
        while sim.n < round(end / sim.dt):
            sim.step()
            if sim.n % (unit // 10) == 0:
                save(sim, path)
            if sim.n % unit == 0:
                print("%s %s t %.1f" % (time.strftime("%H:%M:%S", time.gmtime()), name, sim.t), flush=True)
                q = np.array(sim.track)
                w = word(q, q[:, 6] / 2, budget(q), END) if len(q) > unit else (None, None)
                if w[0] and not on or w[0] in ("didn't count", "blew up"):
                    break
        sim.finish()
        q = np.array(sim.track)
        np.save(folder / f"{name}_track.npy", q)
        try:
            s.result(Re_tau=RE, Re_b=RE * q[-1, 6] / 2)
        except Exception as x:
            print("guard ended with", type(x).__name__, file=closed, flush=True)
            print("row guard: refused or stopped")                       # no further output: the coordinator decides
            return
    guard.close()
    print("row guard: clear")
    print("end state sha256", hashlib.sha256(sim.c.tobytes() + sim.U.tobytes()).hexdigest())
    if not on and base[0] == "E":
        tell(name, q)


def groups(q, f, n=16):
    """standard error of f over the draws, leaving out one group of draws at a time.  The draws share a mean flow, so this misses what they do together"""
    e = q[:, 7:]
    parts = np.array_split(np.arange(e.shape[1]), n)
    x = np.array([f(np.delete(e, p, 1).mean(1)) for p in parts])
    return float(np.sqrt((n - 1) / n * ((x - x.mean()) ** 2).sum()))


def alive(q):
    """condition 1, at the end of a track: draws with at least a tenth of the average energy, and the largest draw's share of the energy"""
    e = q[-1, 7:]
    return int((e >= 0.1 * e.mean()).sum()), float(e.max() / e.sum())


def tell(name, q):
    m = budget(q)
    w, sl = word(q, q[:, 6] / 2, m)
    t, E = q[:, 0], q[:, 1]
    print("WORD %s: %s at t = %.1f; %d draws; energy at the end over its start %.3f +- %.3f" % (name, w, t[-1], q.shape[1] - 7, E[-1] / E[0], groups(q, lambda e: e[-1] / e[0])))
    print("     energy budget by unit, largest miss over the work of the driving %.1e" % np.abs(m).max())
    if name != "E0":
        print("     alive draws %d of %d; largest draw's share of the energy %.1f%%" % (alive(q)[0], q.shape[1] - 7, 100 * alive(q)[1]))
    if sl:
        print("     slopes over the last 10 units: ln energy %+.4f +- %.4f a unit, ln largest <uv> %+.4f a unit" % (sl[0], groups(q, lambda e: slope(t, e, 10)), sl[1]))


def between(q, a, b, first, last):
    """the lines of plan.md, section 3, between two runs at every whole t from first to last"""
    T = np.arange(first, min(q[a][-1, 0], q[b][-1, 0], last) + 0.5)
    at = lambda x, j: np.array([x[np.abs(x[:, 0] - s).argmin(), j] for s in T])                                         # noqa: E731
    E, uv = [np.abs(at(q[a], j) / at(q[b], j) - 1) for j in (1, 2)]
    err = np.array([np.hypot(*(groups(q[n][i:i + 1], lambda e: e[0]) / q[n][i, 1] for n in (a, b) for i in [np.abs(q[n][:, 0] - s).argmin()])) for s in T])
    wide = bool((3.5 * err[T >= 1] > 0.25).any() or not np.isfinite(err).all())                                         # condition 2: too much scatter to compare
    line = np.clip(3.5 * err, 0.05, 0.25)
    ok = len(T) > 0 and not wide and bool((E < line).all()) and (b == "E3" or bool((uv[T <= 2] < 0.05).all()))
    print("%s against %s, per cent at t = %d, %d, ...: energy %s; its line %s; largest <uv> %s: %s" % (a, b, first, first + 1, *(" ".join("%.1f" % (100 * v) for v in x) for x in (E, line, uv)), "within the lines" if ok else "MISSED: scatter over 25%" if wide else "MISSED"))
    return ok


def tracks(folder, names):
    return {n: np.load(p) for n in names if (p := Path(folder) / f"{n}_track.npy").exists()}


THREE, LIVING = ("E1", "E2", "E3"), ("lives for 20 units", "came to rest", "still growing")


def verdict(q):
    """the word of C-exact at t = 20, with conditions 1 to 4 of the ruling.  q: tracks of E0 to E3"""
    if set(q) != {"E0", *THREE}:
        return "not finished"
    words = {n: word(x, x[:, 6] / 2, budget(x))[0] for n, x in q.items()}
    fine = all([between(q, a, b, 0, END) for a, b in (("E1", "E2"), ("E1", "E3"))])
    print("words:", words)
    count = {n: alive(q[n]) for n in THREE}
    print("alive draws at the end, largest share of the energy:", {n: "%d, %.1f%%" % (a, 100 * b) for n, (a, b) in count.items()})
    share = q["E0"][-1, 1] / min(q[n][-1, 1] for n in THREE)              # a run that stopped at "died" enters with its last energy
    print("E0's energy at the end below half of the lowest of the others:", bool(share < 0.5))
    if words["E0"] in ("lives for 20 units", "came to rest", "still growing", "didn't count", "blew up") or (words["E0"] != "died" and not share < 0.5):
        return "didn't count (the control E0)"
    if not fine:
        return "didn't count (lines between the runs)"
    three = {words[n] for n in THREE}
    out = three.pop() if len(three) == 1 else "alive, no single word" if three <= set(LIVING) else "no single word"
    if out in (*LIVING, "alive, no single word") and min(a for a, _ in count.values()) < 64:
        out += ", on average only: no answer for table E"
    return out + ("" if words["E0"] == "died" else "  [the control hadn't died by 20 units]")


def compare(folder):
    print("WORD of C-exact:", verdict(tracks(folder, ("E0", *THREE))))


def verdict30(q, at20):
    """t = 20 to 30: no new word.  Returns whether a "died" of form 1c after t = 20 may be read against C-exact (condition 5)"""
    if set(q) != set(THREE):
        print("not finished: only", sorted(q))
        return False
    counts = {n: bool(np.isfinite(x).all() and abs(x[-1, 0] - 30) < 1e-6 and np.abs(budget(x)[1:]).max() < 0.01) for n, x in q.items()}
    above = {n: bool(x[x[:, 0] >= 10 - 1e-9, 2].min() > 0.1) for n, x in q.items()}
    lines = all([between(q, a, b, 20, 30) for a, b in (("E1", "E2"), ("E1", "E3"))])
    count = {n: alive(x) for n, x in q.items()}
    print("finite, to t = 30, budget line kept:", counts)
    print("1. largest <uv> above 10% of the wall stress from t = 10 to 30:", above, "-> in all three:", all(above.values()) and all(counts.values()))
    print("2. lines between the runs hold from t = 20 to 30:", lines)
    print("alive draws at t = 30, largest share of the energy:", {n: "%d, %.1f%%" % (a, 100 * b) for n, (a, b) in count.items()})
    held = at20.split("  [")[0] in (*LIVING, "alive, no single word")
    return held and all(counts.values()) and all(above.values()) and lines and min(a for a, _ in count.values()) >= 64


def compare30(folder):
    at20 = verdict(tracks(folder, ("E0", *THREE)))
    print("word at t = 20:", at20, "\n--- t = 20 to 30")
    ok = verdict30({n[3:]: x for n, x in tracks(folder, ["ON-" + n for n in THREE]).items()}, at20)
    print("TO 30:", "all of condition 5 met" if ok else "no answer past 20 units; the word at 20 stands")


if __name__ == "__main__":
    if sys.argv[1] == "COMPARE":
        compare(sys.argv[2])
    elif sys.argv[1] == "COMPARE30":
        compare30(sys.argv[2])
    else:
        run(sys.argv[1], sys.argv[2])
