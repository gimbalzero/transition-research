"""The direct search for a steady state of form 1c on the channel, Re_tau 150, from the last state of a real-time run (reports/turbmom_ops/push/bench/direct_search.md).
    python tools/v2_bench_direct.py near RUN FOLDER              one evaluation: how far the run's exchange is from that of a constant past, and the drift.  Nothing else is printed
    python tools/v2_bench_direct.py search NAME RUN FOLDER [whole] [last=12] [first=0.01] [ratio=1.15] [border=1e-6] [energy=1] [guess]
FOLDER holds RUN.state and never leaves the machine.  The search saves NAME.state after every step; the same command goes on from it.  Nothing runs before the judge's ruling.
Never printed: bulk velocity, friction, profiles, loss in wall units, and anything on how the exchange or the survivors divide by age."""
import os
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom import v2_bench as B  # noqa: E402
from turbmom import v2_bench_cap  # noqa: E402
from turbmom import v2_bench_newton as N  # noqa: E402
from turbmom import v2_bench_run as Go  # noqa: E402

STEP = {"RT6": 0.02, "RT4x": 0.02, "RT1": 0.02}
v2_bench_cap.one = Go.cap_tight


def channel(Re=150.0):
    Kx, Kz, box, Nv = Go.SIZES["A"]
    return B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / Re)


def guarded(ch, name, folder, solve):
    """solve() -> U, text.  The text is printed only if the guard is clear"""
    closed, Re = open(folder / f"{name}_guard.closed", "a"), 1 / ch.nu
    guard = RowGuard(f"bench {name}", log=lambda *a: print(*a, file=closed, flush=True))
    try:
        with guard.solve("plane", Re_tau=Re) as c:
            U, text = solve()
            c.result(Re_tau=Re, Re_b=Re * float((ch.phi.T @ ch.w) @ U / 2))
        guard.close()
    except Exception as x:
        if type(x).__module__ != "b1d_row_guard":
            raise
        print("guard ended with", type(x).__name__, file=closed, flush=True)
        print("row guard: refused or stopped")
        return
    print("row guard: clear\n" + text)


def load(run, folder):
    with open(folder / f"{run}.state", "rb") as f:
        return pickle.load(f)


def near(run, folder, pool):
    ch, st, dt = channel(), load(run, folder), STEP[run]

    def solve():
        m = B.March(ch, st["U"], st["R"], dt, len(st["G"]), cap=lambda R: v2_bench_cap.Cap(R, 1e-6, pool), G=st["G"], old=st["old"])
        ev = B.evaluate(ch, N.Memory(pool=pool), st["U"], st["R"], B.ages(0.01, 1.15, 12))
        far = N.apart(ch, B.exchange(ev, st["R"]), m.exchange(m.R, m.G, m.old))
        d = N.drift(ch, st["R"], st["old"], dt, 1.0)
        rate = "rate of the slow motion %.3f a unit" % -np.log(d["p"]) if 0 < d["p"] < 1 and d["cosine"] > 0.9 else "no end in sight" if d["cosine"] > 0.9 else "more than one motion, no rate"
        return st["U"], "%s at t = %.2f: exchange with a constant past against the run's own: %.1f%% apart (over 20%%: no search from here; 5 to 20%%: the cause first)\ndrift: change in the last unit %.2f%% of R; over that of the unit before, p = %.3f, cosine %.3f: %s" % (
            run, st["t"], 100 * far, 100 * d["change"], d["p"], d["cosine"], rate)
    guarded(ch, f"near_{run}", folder, solve)


def search(name, run, folder, pool, words):
    o = dict(dict(last=12.0, first=0.01, ratio=1.15, border=1e-6, energy=1.0), **{k: float(v) for k, v in (x.split("=") for x in words if "=" in x)})
    ch, path, steps = channel(), folder / f"{name}.state", folder / f"{name}_steps.closed"
    memory = N.Memory(border=o["border"], pool=pool, whole="whole" in words)
    s = B.ages(o["first"], o["ratio"], o["last"])
    st = load(name, folder) if path.exists() else None

    def keep(state):
        path.with_suffix(".new").write_bytes(pickle.dumps(state))
        os.replace(path.with_suffix(".new"), path)

    def solve():
        def tell(t):                                                     # shown at once: the step and the balance.  The rest waits in a closed file until the guard is clear
            with open(steps, "a") as f:
                f.write(t + "\n")
            print(time.strftime("%H:%M:%S ", time.gmtime()) + t.split("  length")[0], flush=True)
        newton = N.Newton(ch, memory, s, tell=tell)
        if st:
            print("goes on after step", st["notes"]["steps"], flush=True)
            U, R, word, notes = newton.solve(None, None, goal=1e-6, st=st, keep=keep)
        else:
            q = load(run, folder)
            U, R = q["U"], q["R"] * o["energy"]
            if "guess" in words:                                         # the end of the slow motion, for the swirls only: the run doesn't keep the mean flow's past
                d = N.drift(ch, q["R"], q["old"], STEP[run], 1.0)
                R = q["R"] + d["d"] * d["p"] / (1 - d["p"]) if 0 < d["p"] < 1 else R
                if np.linalg.eigvalsh(R).min() < -1e-12 * np.linalg.eigvalsh(R).max() or not 0 < d["p"] < 1:
                    return U, "the guess isn't used: its averages aren't possible, or there is no end in sight"
            U, R, word, notes = newton.solve(U, R, goal=1e-6, keep=keep)
        memory.count = None
        m = N.lines(ch, memory, s, U, R)
        good = word == "still" and m["first"] and m["tenfold"] and m["uncertified"] == 0 and notes["changed"] == 0
        says = "laminar" if word == "laminar" or m["share"] < 0.01 else "converged" if good and m["possible"] and m["share"] > 0.1 else "converged, averages negative" if good and m["share"] > 0.1 else "not converged"
        return U, steps.read_text() + "WORD %s: %s (search: %s; steps %d, sets %d, directions %d)\nrate %.1e budget %.1e%% momentum %.1e (floor %.1e, own %.1e)  energy %.6f  largest <uv> %.5f  lowest %.1e own %.1e  maps without certificate %d  kept set changed by %d" % (
            name, says, word, notes["steps"], notes["sets"], notes["directions"], m["rate"], 100 * m["budget"], m["momentum"], m["floor"], m["own_momentum"], m["energy"], m["share"], m["lowest"], m["own"], m["uncertified"], notes["changed"])
    guarded(ch, name, folder, solve)


if __name__ == "__main__":
    workers = ProcessPoolExecutor(4, mp_context=get_context("fork"))
    list(workers.map(abs, range(8)))
    if sys.argv[1] == "near":
        near(sys.argv[2], Path(sys.argv[3]), workers)
    else:
        search(sys.argv[2], sys.argv[3], Path(sys.argv[4]), workers, sys.argv[5:])
