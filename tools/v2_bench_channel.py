"""One run of form 1c on a plane channel with the test bench: python tools/v2_bench_channel.py RUN DIR
RUN: A1 A2 A3 A4a A4b A4c B1 B2 N, W0 (A1 settled on even ages), W+ W- (real time from W0), V-A1 and the like (arrival.md), RT1 RT2 RT3 RTcheck (real_time.md; the last on the stirred first user), RTcompare DIR_WITH_BOTH_CSV (reports/turbmom_ops/push/bench/plan.md).  States go to DIR (never into the repository); the log holds nothing that plan's section 4 forbids.
Through tools/run_resumable.sh: an existing state is always continued."""
import hashlib
import json
import os
import pickle
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom import v2_bench as B  # noqa: E402
from turbmom import v2_bench_run as Go  # noqa: E402

#      size, ages, start energy or the run whose end state is taken, border (None: no cap), added energy
RUNS = {"A1": ("A", "plan", 6.0, 1e-6, 0), "A2": ("A", "plan", 1.0, 1e-6, 0), "A3": ("A", "fine", "A1", 1e-6, 0), "A4a": ("A", "plan", "A1", 1e-5, 0), "A4b": ("A", "plan", "A1", 1e-7, 0), "A4c": ("A", "plan", "A1", 1e-6, 1e-5),
        "W0": ("A", "even", "A1", 1e-6, 0), "B1": ("B1", "plan", "A1", 1e-6, 0), "B2": ("B2", "plan", "A1", 1e-6, 0), "N": ("A", "plan", 6.0, None, 0)}


EVEN = 0.02 * np.arange(76)


def real(name, folder, Re=150.0):
    """W: 3 time units, saved after every step; the word on both is given by whichever ends last"""
    folder = Path(folder)
    pool = ProcessPoolExecutor(4, mp_context=get_context("fork"))
    list(pool.map(abs, range(8)))
    closed = open(folder / f"{name}_guard.closed", "a")
    ch, path = channel("A", Re), folder / f"{name}.state"
    with open(folder / "W0.state", "rb") as f:
        end = pickle.load(f)
    assert end["word"] == "settled", "W starts from a settled state only"
    new = not path.exists()
    if new:
        G = B.Form1c(pool=pool)(ch, end["U"], end["R"], EVEN, {})
        m = Go.real_time(ch, end["U"], end["R"], G, {"W+": 1.05, "W-": 0.95}[name], 0.02, 1e-6, pool)
        kept = [float(ch.total(m.R))]
    else:
        with open(path, "rb") as f:
            q = pickle.load(f)
        m = Go.real_time(ch, q["U"], q["R"], [None] + q["G"], 1.0, 0.02, 1e-6, pool)
        m.old, m.t, kept = q["old"], q["t"], q["energy"]
        print("resumed at t = %.2f" % m.t, flush=True)
    guard = RowGuard(f"bench {name}", log=lambda *a: print(*a, file=closed, flush=True))
    with guard.solve("plane", Re_tau=Re) as s:
        while m.t < 3 - 1e-9:
            m.step()
            kept.append(float(ch.total(m.R)))
            e = np.linalg.eigvalsh(m.R)
            print("%s t %.2f energy %.4f lowest %.1e" % (name, m.t, kept[-1], min(e.min() / e.max(), 0)), flush=True)
            with open(path.with_suffix(".new"), "wb") as f:
                pickle.dump(dict(U=m.U, R=m.R, G=m.G, old=m.old, t=m.t, energy=kept), f)
            os.replace(path.with_suffix(".new"), path)
        try:
            s.result(Re_tau=Re, Re_b=Re * float(ch.phi.T @ ch.w @ m.U) / 2)
        except Exception as x:
            print("guard ended with", type(x).__name__, file=closed, flush=True)
            print("row guard: refused or stopped")                       # no further output: the coordinator decides
            return
    guard.close()
    other = folder / ("W-.state" if name == "W+" else "W+.state")
    if other.exists():
        with open(other, "rb") as f:
            o = pickle.load(f)["energy"]
        if len(o) == len(kept):
            was, now, base = abs(o[0] - kept[0]), abs(o[-1] - kept[-1]), end["end"]["energy"]
            near = max(abs(o[-1] / base - 1), abs(kept[-1] / base - 1)) < 0.05
            print("WORD W: %s  (the two energies differ by %.2f%% at the start, %.2f%% at the end)" % ("lasts for 3 units" if now < was and near else "doesn't last" if now > was else "no answer", 100 * was / base, 100 * now / base))


REAL = {"RTcheck": (60.0, 0.04, 0.4), "RT1": (6.0, 0.02, 20.0), "RT2": (6.0, 0.01, 3.0), "RT3": (1.0, 0.02, 10.0)}     # start energy, step, end


def real_word(q, end, leaks, bad):
    """real_time.md, section 3, first line that fits.  q: the track; returns None while the run should go on"""
    t = q[:, 0]
    if bad:
        return "didn't count (a map without certificate)"
    if any(abs(x) > (0.02 if j == 0 else 0.01) for j, x in enumerate(leaks)):
        return "didn't count (energy budget)"
    last = lambda a: q[t >= t[-1] - a - 1e-9]
    if t[-1] >= 6 - 1e-9:
        k = np.interp(t[-1] - np.arange(5, -1, -1), t, q[:, 2])
        if last(5)[:, 3].max() < 0.01 and (np.diff(k) < 0).all():
            return "died"
    if t[-1] < end - 1e-9:
        return None
    low = (q[:, 4] < -1e-4) | (q[:, 5] < -1e-2)
    run = most = 0.0
    for j in range(1, len(q)):
        run = run + t[j] - t[j - 1] if low[j] and t[j] > 1 else 0.0
        most = max(most, run)
    if most > 0.2:
        return "averages went negative (for %.2f units at a stretch)" % most
    if end < 20:
        return "ran to its end"
    a, b = last(5), q[(t >= end - 10 - 1e-9) & (t <= end - 5 + 1e-9)]
    band = [x.max() / x.min() - 1 for x in (a[:, 1], a[:, 2], a[:, 3])]
    if max(band) < 0.005:
        return "came to rest"
    if last(10)[:, 3].min() > 0.1 and abs(a[:, 2].mean() / b[:, 2].mean() - 1) < 0.2:
        return "lives for 20 units"
    return "no answer"


def real_time(name, folder, Re=150.0):
    """form 1c's own motion from a start without a past"""
    from turbmom import v2_bench_cap
    from turbmom.pair_sum_bench import cap_one
    v2_bench_cap.one = cap_one
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    energy, dt, end = REAL[name]
    pool = ProcessPoolExecutor(4, mp_context=get_context("fork"))
    list(pool.map(abs, range(8)))
    closed, path, Q, window = open(folder / f"{name}_guard.closed", "a"), folder / f"{name}.state", 0, 1.5
    if name == "RTcheck":                                                # stirred, Re_tau 20: the machine and the program, not the channel
        sys.path.insert(0, str(ROOT / "validation"))
        from turbmom_v2_bench_checks import stirring
        Re, window = 20.0, 0.4
        ch = channel("test", Re)
        Q = stirring(ch, 2.5)
    else:
        ch = channel("A", Re)
    st = None
    if path.exists():
        with open(path, "rb") as f:
            st = pickle.load(f)
        print("resumed at t = %.2f" % st["t"], flush=True)
    r = Go.RealTime(ch, *Go.start(ch, energy), dt, window, pool=pool, Q=Q, st=st)
    one = int(round(1 / dt))
    guard = RowGuard(f"bench {name}", log=lambda *a: print(*a, file=closed, flush=True))
    with guard.solve("plane", Re_tau=Re) as s:
        while True:
            n = len(r.track) - 1
            leaks = [r.leak(j * one, (j + 1) * one) for j in range(n // one)]
            word = real_word(np.array(r.track, float), end, leaks, r.bad)
            if word:
                break
            x = r.step()
            if n % 5 == 4:
                print("%s t %.2f  energy %.4f  share of <uv> %.3f  lowest %.1e own %.1e  budget miss of the last full unit %s" % (name, x[0], x[2], x[3], x[4], x[5], "%.1e" % leaks[-1] if leaks else "-"), flush=True)
            with open(path.with_suffix(".new"), "wb") as f:
                pickle.dump(r.state(), f)
            os.replace(path.with_suffix(".new"), path)
            write_open(folder / f"{name}.csv", r.track)
        try:
            s.result(Re_tau=Re, Re_b=Re * r.track[-1][1])
        except Exception as x:
            print("guard ended with", type(x).__name__, file=closed, flush=True)
            print("row guard: refused or stopped")                       # no further output: the coordinator decides
            return
    guard.close()
    q = np.array(r.track, float)
    print("row guard: clear\nWORD %s: %s  at t = %.2f; lowest average %.1e, of its own wave %.1e; budget miss by unit, per cent: %s" % (name, word, q[-1, 0], q[:, 4].min(), q[:, 5].min(), " ".join("%.2f" % (100 * x) for x in leaks)))
    print("end state: energy %.17g, sha256 of R %s" % (r.track[-1][2], hashlib.sha256(r.m.R.tobytes()).hexdigest()))


def write_open(path, track):
    """what may be shown of a track: time, energy, largest <uv>, lowest averages.  No bulk velocity"""
    np.savetxt(path, np.array(track, float)[:, [0, 2, 3, 4, 5]], delimiter=",", header="t,energy,largest_uv,lowest,lowest_own", comments="", fmt="%.10g")


def real_compare(folder):
    """RT2 against RT1 at t = 1, 2, 3 and their lowest averages over the same time (real_time.md, section 3)"""
    p, q = (np.loadtxt(Path(folder) / f"{n}.csv", delimiter=",", skiprows=1) for n in ("RT1", "RT2"))
    worst = 0.0
    for t in (1, 2, 3):
        a, b = (x[np.argmin(np.abs(x[:, 0] - t))] for x in (p, q))
        d = [100 * (b[k] / a[k] - 1) for k in (1, 2)]
        worst = max(worst, *map(abs, d))
        print("half step against full at t = %d, per cent: energy %.2f, largest <uv> %.2f" % (t, *d))
    print("RT1 and RT3 %s (line 5%%)" % ("count" if worst <= 5 else "DON'T COUNT"))
    for k, what in ((3, "over the largest"), (4, "over its own wave")):
        print("lowest average for 1 < t <= 3, %s: step 0.02 %.1e, step 0.01 %.1e" % (what, *(x[(x[:, 0] > 1) & (x[:, 0] <= 3 + 1e-9), k].min() for x in (p, q))))


def arrival(name, folder, Re=150.0):
    """V-X: had run X arrived?"""
    folder, x = Path(folder), name[2:]
    size, ages, _, border, _ = RUNS[x]
    pool = ProcessPoolExecutor(4, mp_context=get_context("fork"))
    list(pool.map(abs, range(8)))
    closed = open(folder / f"{name}_guard.closed", "a")
    path = folder / f"{name}.state"
    with open(path if path.exists() else folder / f"{x}.state", "rb") as f:
        st = pickle.load(f)
    if not path.exists():
        st = Go.Arrival.after(st)
    ch = channel(size, Re)
    memory = B.Form1c(cap=border is not None, border=border or 1e-6, pool=pool)
    run = Go.Arrival(ch, memory, B.ages(*Go.AGES[ages]), st, path=path, tell=lambda t: print(t, flush=True))
    guard = RowGuard(f"bench {name}", log=lambda *a: print(*a, file=closed, flush=True))
    with guard.solve("plane", Re_tau=Re) as s:
        while run.st["word"] is None:
            run.round()
        try:
            s.result(Re_tau=Re, Re_b=Re * run.st["end"]["bulk_"])
        except Exception as e:
            print("guard ended with", type(e).__name__, file=closed, flush=True)
            print("row guard: refused or stopped")                       # no further output: the coordinator decides
            return
    guard.close()
    print("row guard: clear\n%s: %s was called '%s'; carried on it is '%s' after %d evaluations; against %s, in per cent: bulk velocity %.2f, energy %.2f, largest <uv> %.2f; negative averages beyond the plan's line: %s"
          % (name, x, st["base_word"], st["word"], st["n"], x, *(100 * st["off"]), st["negative"]))


def channel(size, Re):
    Kx, Kz, box, Nv = Go.SIZES[size]
    return B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / Re)


def main(name, folder, Re=150.0):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    size, ages, source, border, add = RUNS[name]
    pool = ProcessPoolExecutor(4, mp_context=get_context("fork"))
    list(pool.map(abs, range(8)))
    closed = open(folder / f"{name}_guard.closed", "a")                  # never read into a log: it holds Re_b
    guard = RowGuard(f"bench {name}", log=lambda *a: print(*a, file=closed, flush=True))
    ch = channel(size, Re)
    memory = B.Form1c(cap=border is not None, border=border or 1e-6, pool=pool)
    path = folder / f"{name}.state"
    if path.exists():
        with open(path, "rb") as f:
            st = pickle.load(f)
        print("resumed after round", st["n"], "with the program that reads the changed and the frozen line", flush=True)
    else:
        if isinstance(source, str):
            with open(folder / f"{source}.state", "rb") as f:
                end = pickle.load(f)
            Um, R = end["U"], end["R"]
            if RUNS[source][0] != size:
                Um, R = Go.carry(channel(RUNS[source][0], Re), ch, Um, R)
        else:
            Um, R = Go.start(ch, source)
        if add:
            R = R + add * np.linalg.eigvalsh(R)[..., -1][..., None, None] * B.empty(ch)
        st = Go.Run.fresh(Um, R)
        print("%s: Re_tau %g, waves up to %d and %d, %d modes, box %.3f x %.3f, ages %s, border %s, start %s" % (name, Re, ch.net.nx - 1, ch.net.nz - 1, 2 * ch.n - 2 >> 1, 2 * np.pi / ch.net.kx[1], 2 * np.pi / ch.net.kz[1], Go.AGES.get(ages, "even, 0.02 to 1.5"), border, source), flush=True)
    copy = Path(tempfile.gettempdir()) / "bench_copies"
    copy.mkdir(exist_ok=True)
    run = Go.Run(ch, memory, EVEN if ages == "even" else B.ages(*Go.AGES[ages]), st, path=path, second=copy / f"{name}.state", tell=lambda t: print(t, flush=True))
    state = "clear"
    try:
        with guard.solve("plane", Re_tau=Re) as s:
            while run.st["word"] is None:
                run.round()
            try:
                s.result(Re_tau=Re, Re_b=Re * run.st["end"]["bulk_"])
            except Exception as e:
                state = "stopped by the guard" if type(e).__name__ == "NearRow" else "refused by the guard"
                raise
        guard.close()
    except Exception as e:
        print("guard or run ended with", type(e).__name__, file=closed, flush=True)
        if state == "clear":
            raise
    print("row guard:", state)
    if state != "clear":                                                 # no further output: the coordinator decides
        return
    st = run.st
    print("WORD %s: %s with the line changed on 26 December, %s under the frozen line; after %d evaluations; point-by-point momentum %.1e, floor %.1e" % (name, st["new"], st["old"], st["n"], st["last"]["momentum"], st["last"]["floor"]))
    if st.get("moved") is not None:
        print("numbers moved by %.2f%% while the residuals fell tenfold" % (100 * st["moved"]))
    if isinstance(source, str):
        with open(folder / f"{source}.state", "rb") as f:
            e = pickle.load(f)["end"]
        print("against %s, in per cent: bulk velocity %.2f, energy %.2f, largest <uv> %.2f" % (source, *(100 * (st["end"][k] / e[k] - 1) for k in ("bulk_", "energy", "share"))))
    R = st["R"]
    parts = ch.energies(R)
    print("uu, vv, ww by height (distance from the wall over half gap), each over its own largest")
    for j in range(0, ch.nh, 2):
        print("  %.4f  %.3f %.3f %.3f" % (1 + ch.y[j], *(parts[:, j] / parts.max(1))))
    e = ch.mult * np.einsum("swaa->w", R).real
    print("energy by wave over the largest wave; rows kz, columns kx")
    print(np.array2string((e / ch.mult.clip(1)).reshape(ch.net.nz, ch.net.nx) / (e / ch.mult.clip(1)).max(), precision=3, suppress_small=True, max_line_width=200))
    print("cuts by age:", st["last"]["cuts"])
    print("state: sha256 %s, %d bytes" % (hashlib.sha256(path.read_bytes()).hexdigest(), path.stat().st_size))
    with open(folder / f"{name}.word", "w") as f:
        json.dump(dict(word=st["new"], frozen=st["old"], n=st["n"]), f)


if __name__ == "__main__":
    if sys.argv[1] == "RTcompare":
        sys.exit(real_compare(sys.argv[2]))
    (real if sys.argv[1] in ("W+", "W-") else real_time if sys.argv[1] in REAL else arrival if sys.argv[1].startswith("V-") else main)(sys.argv[1], sys.argv[2])
