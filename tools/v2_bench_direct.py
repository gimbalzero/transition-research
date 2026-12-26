"""The direct search for a steady state of form 1c on the channel, Re_tau 150, from the last state of a real-time run (reports/turbmom_ops/push/bench/direct_search.md).
    python tools/v2_bench_direct.py near RUN FOLDER              one evaluation: is the run's exchange within 20% of that of a constant past (the figure stays in a closed file), and the drift
    python tools/v2_bench_direct.py search NAME RUN FOLDER [auto] [projector] [last=10] [first=0.01] [ratio=1.15] [border=1e-6] [energy=1] [until=UNIX TIME]
**Not to be used as it stands: checks (i) and (ii) of condition 7 miss (direct_search.md).**  FOLDER holds RUN.state, RUN.log and RUN.csv and never leaves the machine.  The search saves NAME.state after every step; the same command goes on from it.  Nothing runs before the judge's ruling.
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
from v2_bench_basis import fingerprint, mismatch, same  # noqa: E402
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


def load(run, folder, ch):
    """a state whose coefficients belong to another basis is refused: by the fingerprint in it, or, for a real-time state (saved without one), by its own record at every birth it holds"""
    with open(folder / f"{run}.state", "rb") as f:
        st = pickle.load(f)
    if "basis" in st:
        good = same(ch, st["basis"])
    else:
        miss, end = mismatch(ch, st)
        good = max(end + list(miss[:, 1])) < 1e-9
    if not good:
        sys.exit(f"{run}: the state's basis isn't this machine's; refused")
    return st


def lines_of(run, folder):
    """condition 1: the run's own log and csv.  Sends away unless guard clear, word there and not void, t at least 5, largest <uv> over 10% in the last two units"""
    log = (folder / f"{run}.log").read_text()
    q = np.loadtxt(folder / f"{run}.csv", delimiter=",", skiprows=1)
    word = [x for x in log.splitlines() if x.startswith(f"WORD {run}: ")]
    if "row guard: clear" not in log or not word or "didn't count" in word[0] or "blew up" in word[0] or q[-1, 0] < 5 or q[q[:, 0] > q[-1, 0] - 2, 2].min() <= 0.1:
        sys.exit(f"{run} doesn't meet condition 1: no search from it")


def near(run, folder, pool):
    lines_of(run, folder)
    ch = channel()
    st, dt = load(run, folder, ch), STEP[run]

    def solve():
        m = B.March(ch, st["U"], st["R"], dt, len(st["G"]), cap=lambda R: v2_bench_cap.Cap(R, 1e-6, pool), G=st["G"], old=st["old"])
        ev = B.evaluate(ch, N.Memory(pool=pool), st["U"], st["R"], B.ages(0.01, 1.15, 10))             # births as in the run: the projector
        far = N.apart(ch, B.exchange(ev, st["R"]), m.exchange(m.R, m.G, m.old))
        (folder / f"near_{run}_figure.closed").write_text(f"{far}\n")
        d = N.drift(ch, st["R"], st["old"], dt, 1.0)
        return st["U"], "%s at t = %.2f: exchange with a constant past against the run's own: %s\ndrift over the last three whole units: p = %.3f, cosine %.3f, change in the last unit %.2f%% of R" % (
            run, st["t"], "over 20%: no search from here" if far > 0.2 else "not over 20%", d["p"], d["cosine"], 100 * d["change"])
    guarded(ch, f"near_{run}", folder, solve)


def guess(ch, q, dt):
    """condition 6: the end of ONE slow motion, for the swirls only; None if it isn't one, or if the averages aren't possible"""
    d = N.drift(ch, q["R"], q["old"], dt, 1.0)
    if not (0 < d["p"] < 0.9 and d["cosine"] >= 0.95):
        return None
    R = q["R"] + d["d"] * d["p"] / (1 - d["p"])
    e = np.linalg.eigvalsh(R)[:, 1:]
    return R if (e[..., 0] >= -1e-6 * e[..., -1]).all() else None


def search(name, run, folder, pool, words):
    lines_of(run, folder)
    o = dict(dict(last=10.0, first=0.01, ratio=1.15, border=1e-6, energy=1.0, until=0.0), **{k: float(v) for k, v in (x.split("=") for x in words if "=" in x)})
    ch, path, steps = channel(), folder / f"{name}.state", folder / f"{name}_steps.closed"
    memory = N.Memory(border=o["border"], pool=pool, whole="projector" not in words)
    s = B.ages(o["first"], o["ratio"], o["last"])
    st = load(name, folder, ch) if path.exists() else None
    mark = fingerprint(ch)

    def keep(state):
        path.with_suffix(".new").write_bytes(pickle.dumps(dict(state, basis=mark)))
        os.replace(path.with_suffix(".new"), path)

    def tell(t):                                                         # shown at once: the step and the balance.  The rest waits in a closed file until the guard is clear
        with open(steps, "a") as f:
            f.write(t + "\n")
        print(time.strftime("%H:%M:%S ", time.gmtime()) + t.split("  length")[0], flush=True)

    def solve():
        newton = N.Newton(ch, memory, s, tell=tell, clock=lambda: o["until"] and time.time() > o["until"])
        if st:
            print("goes on after step", st["n"]["steps"], flush=True)
            U, R, n = newton.solve(st=st, keep=keep)
        else:
            q = load(run, folder, ch)
            U, R, start = q["U"], q["R"] * o["energy"], "the run's last state"
            if "auto" in words:                                          # of the two starts the one with the smaller rate
                G = guess(ch, q, STEP[run])
                if G is not None:
                    rate = [newton.word(U, X, dict(last=None, why=None))[1]["rate"] for X in (R, G)]
                    if rate[1] < rate[0]:
                        R, start = G, "the guess"
            print("start:", start, flush=True)
            U, R, n = newton.solve(U, R, keep=keep)
        word, m = newton.word(U, R, n)
        return U, steps.read_text() + "WORD %s: %s (steps %d, set renewed %d, directions %d; last age reached %.2f)\nrate %.1e budget %.1e%% momentum %.1e (floor %.1e, own %.1e)  energy %.6f  largest <uv> %.5f  lowest %.1e own %.1e  maps without certificate %d" % (
            name, word, n["steps"], n["renewed"], n["directions"], s[-1], m["rate"], 100 * m["budget"], m["momentum"], m["floor"], m["own_momentum"], m["energy"], m["share"], m["lowest"], m["own"], m["uncertified"])
    guarded(ch, name, folder, solve)


if __name__ == "__main__":
    workers = ProcessPoolExecutor(4, mp_context=get_context("fork"))
    list(workers.map(abs, range(8)))
    if sys.argv[1] == "near":
        near(sys.argv[2], Path(sys.argv[3]), workers)
    else:
        search(sys.argv[2], sys.argv[3], Path(sys.argv[4]), workers, sys.argv[5:])
