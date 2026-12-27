"""One run of form 1c on a plane channel with the test bench: python tools/v2_bench_channel.py RUN DIR
RUN: A1 A2 A3 A4a A4b A4c B1 B2 N, W0 (A1 settled on even ages), W+ W- (real time from W0), V-A1 and the like (arrival.md), RT1 to RT5, Cdead, RT1x and Cdead30 (the extension), RTcheck (real_time.md; the last on the stirred first user), RT6 and RT4x (memory window), RTcompare and RTwindows DIR_WITH_CSV, figures RUN DIR (reports/turbmom_ops/push/bench/plan.md).  States go to DIR (never into the repository); the log holds nothing that plan's section 4 forbids.
Through tools/run_resumable.sh: an existing state is always continued."""
import hashlib
import json
import os
import pickle
import sys
import time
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


#       start energy, step, end, window, border, exchange off
REAL = {"RTcheck": (60.0, 0.04, 0.4, 0.4, 1e-6, False), "RT1": (6.0, 0.02, 20.0, 1.5, 1e-6, False), "RT2": (6.0, 0.01, 8.0, 1.5, 1e-6, False), "RT3": (1.0, 0.02, 10.0, 1.5, 1e-6, False),
        "RT4": (6.0, 0.02, 5.0, 3.0, 1e-6, False), "RT5": (6.0, 0.02, 5.0, 1.5, 1e-8, False), "Cdead": (6.0, 0.02, 20.0, 1.5, 1e-6, True)}
# the one extension ruled on Cdead's word (real_time.md, section 1): the same run, only the end time changes; it starts from a copy of the state of the run named here
REAL.update({n: (*REAL[x][:2], end, *REAL[x][3:]) for n, x, end in (("RT1x", "RT1", 30.0), ("Cdead30", "Cdead", 30.0), ("RTcheckx", "RTcheck", 0.8), ("RTcheck2", "RTcheck", 0.8))})
FROM = {"RT1x": "RT1", "Cdead30": "Cdead", "RTcheckx": "RTcheck"}           # RTcheck2: the same time in one go
# ruled on the memory window before any word was read: RT6 drops nothing; RT4x goes on from RT4 whatever its word, unless it didn't count or blew up
REAL.update({"RTcheck6": (6.0, 0.02, 1.6, 1.6, 1e-6, False), "RT6": (6.0, 0.02, 10.0, 10.0, 1e-6, False), "RT4x": (*REAL["RT4"][:2], 20.0, *REAL["RT4"][3:])})
FROM["RT4x"] = "RT4"
OVER = {"RT6": (1.5, 3.0), "RT4x": (1.5,), "RTcheck2": (0.1, 0.2), "RTcheck6": (0.4, 0.8)}         # P at these ages, at every whole t of the run itself (RTcheck2: at its end only)
# late checks of RT1 (late_checks.md): RT2 and RT5 go on, only the end time changes; RT1w is RT1 with births whole.  They end by themselves at LATEST, so that the row guard is asked in every case
REAL.update({"RT2x": (*REAL["RT2"][:2], 20.0, *REAL["RT2"][3:]), "RT5x": (*REAL["RT5"][:2], 20.0, *REAL["RT5"][3:]), "RT1w": REAL["RT1"], "RTcheckw": REAL["RTcheck"], "RTcheckc": (*REAL["RTcheck"][:2], 4.0, *REAL["RTcheck"][3:])})
FROM.update({"RT2x": "RT2", "RT5x": "RT5"})
WHOLE = {"RT1w", "RTcheckw"}
LATEST = {**dict.fromkeys(("RT2x", "RT5x", "RT1w"), 1798359600), "RTcheckc": 0}             # 27 December 2026, 08:20 UTC; RTcheckc: at once after its tenth step, to try it
SPARSE = {"RT6": 5, "RT4x": 5, "RTcheck6": 5}                                             # large states: saved every so many steps


def stretches(t, over, own):
    """times after t = 1 with averages below the lines for over 0.2 units: [(from, to)]"""
    low, out, a = ((over < -1e-4) | (own < -1e-2)) & (t > 1), [], None
    for j in range(len(t)):
        if low[j] and a is None:
            a = j
        if a is not None and (not low[j] or j == len(t) - 1):
            e = j if low[j] else j - 1
            if t[e] - t[a - 1] > 0.2:
                out.append((t[a], t[e]))
            a = None
    return out


def real_word(q, end, leaks, bad):
    """real_time.md, section 3, first line that fits.  q: the track; returns None while the run should go on"""
    t = q[:, 0]
    if bad:
        return "didn't count (a map without certificate)"
    if not np.isfinite(q).all() or not np.isfinite(leaks).all():
        return "didn't count (a number that isn't finite)"
    if any(abs(x) > (0.02 if j == 0 else 0.01) for j, x in enumerate(leaks)):
        return "didn't count (energy budget)"
    if q[-1, 2] > 1e4 or q[:, 4].min() < -0.1:
        return "blew up (at t = %.2f)" % t[-1]
    last = lambda a: q[t >= t[-1] - a - 1e-9]
    died = False
    if t[-1] >= 6 - 1e-9:
        k = np.interp(t[-1] - np.arange(5, -1, -1), t, q[:, 2])
        died = last(5)[:, 3].max() < 0.01 and (np.diff(k) < 0).all()
    if t[-1] < end - 1e-9 and not died:
        return None
    low = stretches(t, q[:, 4], q[:, 5])
    if low:
        return "averages went negative (t = %s)%s" % (", ".join("%.2f to %.2f" % x for x in low), "; died" if died else "")
    if died:
        return "died"
    if end < 20:
        return "ran to its end"
    if end > 20:                                                         # the extension gives no other word
        b = last(10)
        return "no answer by t = %g (slopes of ln energy %.4f, ln largest <uv> %.4f a unit)" % (end, *(np.polyfit(b[:, 0], np.log(b[:, k]), 1)[0] for k in (2, 3)))
    a, b = last(5), last(10)
    if max(x.max() / x.min() - 1 for x in (a[:, 1], a[:, 2], a[:, 3])) < 0.005:
        return "came to rest"
    slope = [np.polyfit(b[:, 0], np.log(b[:, k]), 1)[0] for k in (2, 3)]
    if b[:, 3].min() > 0.1:
        return "%s (slopes of ln energy %.4f, ln largest <uv> %.4f a unit)" % ("lives for 20 units" if max(map(abs, slope)) < 0.01 else "still fading" if min(slope) <= -0.01 else "still growing", *slope)
    return "no answer"


def real_time(name, folder, Re=150.0):
    """form 1c's own motion from a start without a past"""
    from turbmom import v2_bench_cap
    v2_bench_cap.one = Go.cap_tight
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    energy, dt, end, window, border, off = REAL[name]
    pool = ProcessPoolExecutor(4, mp_context=get_context("fork"))
    list(pool.map(abs, range(8)))
    closed, path, Q = open(folder / f"{name}_guard.closed", "a"), folder / f"{name}.state", 0
    if name in FROM and not path.exists() and (folder / f"{FROM[name]}.state").exists():
        with open(folder / f"{FROM[name]}.state", "rb") as f:
            q, o = pickle.load(f), REAL[FROM[name]]
        k = int(round(1 / dt))
        leaks = [Go.RealTime.leak(type("T", (), dict(track=q["track"])), j * k, (j + 1) * k) for j in range((len(q["track"]) - 1) // k)]
        was = real_word(np.array(q["track"], float), o[2], leaks, q["bad"])
        if was is None or was.startswith(("didn't count", "blew up")) if name == "RT4x" else was != ("no answer" if o[2] >= 20 else "ran to its end"):
            sys.exit(f"{FROM[name]} isn't extended: its word is '{was}'")
        path.write_bytes((folder / f"{FROM[name]}.state").read_bytes())
        print("goes on from a copy of the state of %s at t = %.2f, whose word was '%s'" % (FROM[name], q["t"], was), flush=True)
    elif name in ("RT1x", "RT4x", "RT2x", "RT5x") and not path.exists():
        sys.exit(f"{name} needs the state of {FROM[name]}")
    if name.startswith("RTcheck"):                                       # stirred, Re_tau 20: the machine and the program, not the channel
        sys.path.insert(0, str(ROOT / "validation"))
        from turbmom_v2_bench_checks import stirring
        Re = 20.0
        ch = channel("test", Re)
        Q = stirring(ch, 2.5)
    else:
        ch = channel("A", Re)
    st = None
    if path.exists():
        with open(path, "rb") as f:
            st = pickle.load(f)
        print("resumed at t = %.2f" % st["t"], flush=True)
        if name in LATEST:                                               # the signs of the basis differ between processor types: the state is read against the run's own record at every birth it holds
            from v2_bench_basis import mismatch
            miss, last = mismatch(ch, st)
            if max(last + list(miss[:, 1])) > 1e-9:
                sys.exit(f"{name}: the state's basis isn't this machine's; refused")
            print("basis: the same at all %d births held" % len(miss), flush=True)
    r = Go.RealTime(ch, *Go.start(ch, energy), dt, window, border=border, pool=pool, Q=Q, st=st, off=off, whole=name in WHOLE)
    one = int(round(1 / dt))
    guard = RowGuard(f"bench {name}", log=lambda *a: print(*a, file=closed, flush=True))
    with guard.solve("plane", Re_tau=Re) as s:
        while True:
            n = len(r.track) - 1
            leaks = [r.leak(j * one, (j + 1) * one) for j in range(n // one)]
            word = real_word(np.array(r.track, float), end, leaks, r.bad)
            if not word and time.time() > LATEST.get(name, np.inf) and n >= 10:
                word = "stopped by the clock"
            if word:
                break
            try:
                x = r.step()
            except np.linalg.LinAlgError:
                word = "didn't count (a number that isn't finite)"
                break
            if name in SPARSE and (n + 1) % one == 0:
                write_figures(folder, name, r)
            if n % 5 == 4:
                print("%s t %.2f  energy %.4f  share of <uv> %.3f  lowest %.1e own %.1e  budget miss of the last full unit %s" % (name, x[0], x[2], x[3], x[4], x[5], "%.1e" % leaks[-1] if leaks else "-"), flush=True)
            if (n + 1) % SPARSE.get(name, 1) == 0:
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


def write_figures(folder, name, r):
    """P, Q, K into the closed file; one entry per time, a repeat after a resume replaces the old one"""
    path, f = Path(folder) / f"{name}_figures.closed", r.figures(OVER.get(name, ()))
    text = Go.tell_figures(r.ch, f, name)
    old = path.read_text().split("\n\n") if path.exists() else []
    path.write_text("\n\n".join([x.strip("\n") for x in old if x.strip() and not x.startswith(text.split(";")[0] + ";")] + [text.strip("\n")]) + "\n")


def last_figures(name, folder):
    """figures RUN DIR: from the last state of RT1, RT2, RT3, RT4, RT5 (RTcheck, RTcheck2 to try it)"""
    folder = Path(folder)
    energy, dt, end, window, border, off = REAL[name]
    ch = channel("test", 20.0) if name.startswith("RTcheck") else channel("A", 150.0)
    with open(folder / f"{name}.state", "rb") as f:
        st = pickle.load(f)
    from turbmom import v2_bench_cap
    v2_bench_cap.one = Go.cap_tight
    write_figures(folder, name, Go.RealTime(ch, st["U"], st["R"], dt, window, border=border, st=st, off=off))
    print("figures of %s at t = %.2f written to a closed file, sha256 %s" % (name, st["t"], hashlib.sha256((folder / f"{name}_figures.closed").read_bytes()).hexdigest()))


def real_windows(folder):
    """agreement of the runs with different memory (window ruling): energy and largest <uv> within 5% at every whole t from 2 on where largest <uv> is over 1% of the wall stress"""
    read = lambda n: np.loadtxt(Path(folder) / f"{n}.csv", delimiter=",", skiprows=1) if (Path(folder) / f"{n}.csv").exists() else None
    for a, b in (("RT1", "RT6"), ("RT4x", "RT6"), ("RT1", "RT4x")):
        p, q = read(a), read(b)
        if p is None or q is None:
            print("%s against %s: missing" % (a, b))
            continue
        worst, asked = 0.0, []
        for t in range(2, int(min(p[-1, 0], q[-1, 0]) + 1e-6) + 1):
            x, y = (z[np.argmin(np.abs(z[:, 0] - t))] for z in (p, q))
            d = [100 * (x[k] / y[k] - 1) for k in (1, 2)]
            weak = max(x[2], y[2]) <= 0.01
            print("%s against %s at t = %d, per cent: energy %.2f, largest <uv> %.2f%s" % (a, b, t, *d, "  (not asked: <uv> under 1%)" if weak else ""))
            if not weak:
                worst = max(worst, *map(abs, d))
                asked.append(t)
        print("%s and %s %s" % (a, b, "agree up to t = %d" % asked[-1] if asked and worst <= 5 else "DON'T AGREE (at most %.1f%%)" % worst if asked else "can't be compared"))


def real_late(folder):
    """late_checks.md: RT2x, RT5x and RT1w against RT1 from t = 10 to their end, at every whole t and at any time; the line is 5%"""
    read = lambda n: np.loadtxt(Path(folder) / f"{n}.csv", delimiter=",", skiprows=1)
    one = read("RT1")
    for n in ("RT2x", "RT5x", "RT1w"):
        if not (Path(folder) / f"{n}.csv").exists():
            print(n, "missing")
            continue
        q = read(n)
        end = min(q[-1, 0], one[-1, 0])
        for since in (1, 10):
            both = [(a, q[np.argmin(np.abs(q[:, 0] - a[0]))]) for a in one if since - 1e-9 <= a[0] <= end + 1e-9]
            if not both:
                print("%s ended at t = %.2f: nothing to compare from t = %d" % (n, end, since))
                continue
            d = np.array([[a[0], *(100 * (b[k] / a[k] - 1) for k in (1, 2))] for a, b in both])
            whole = d[np.abs(d[:, 0] - np.round(d[:, 0])) < 1e-6]
            most = lambda x: "energy %.2f, largest <uv> %.2f" % tuple(np.abs(x[:, 1:]).max(0))
            print("%s against RT1, t = %d to %.2f, per cent: whole t %s; any time %s: %s 5%%" % (n, since, end, most(whole), most(d), "within" if np.abs(d[:, 1:]).max() <= 5 else "OVER"))
        for t in range(10, int(end + 1e-6) + 1, 2):
            b = d[np.argmin(np.abs(d[:, 0] - t))]
            print("   t = %2d: energy %+.2f, largest <uv> %+.2f" % (t, b[1], b[2]))


def write_open(path, track):
    """what may be shown of a track: time, energy, largest <uv>, lowest averages.  No bulk velocity"""
    np.savetxt(path, np.array(track, float)[:, [0, 2, 3, 4, 5]], delimiter=",", header="t,energy,largest_uv,lowest,lowest_own", comments="", fmt="%.10g")


def real_compare(folder):
    """RT2, RT4 and RT5 against RT1 (real_time.md, sections 1 and 3); a missing file is passed over"""
    read = lambda n: np.loadtxt(Path(folder) / f"{n}.csv", delimiter=",", skiprows=1) if (Path(folder) / f"{n}.csv").exists() else None
    one = read("RT1")
    low = stretches(one[:, 0], one[:, 3], one[:, 4])
    print("RT1 averages below the lines:", ", ".join("t = %.2f to %.2f" % x for x in low) or "nowhere for over 0.2 units after t = 1")
    for n, first, what in (("RT2", 1, "RT1 and RT3 didn't count"), ("RT4", 2, "depends on the window"), ("RT5", 1, "depends on the border")):
        q = read(n)
        if q is None:
            print(n, "missing")
            continue
        worst, end = 0.0, int(min(q[-1, 0], one[-1, 0]) + 1e-6)
        for t in range(first, end + 1):
            a, b = (x[np.argmin(np.abs(x[:, 0] - t))] for x in (one, q))
            d = [100 * (b[k] / a[k] - 1) for k in (1, 2)]
            worst = max(worst, *map(abs, d))
            print("%s against RT1 at t = %d, per cent: energy %.2f, largest <uv> %.2f" % (n, t, *d))
        fails = worst > 5 or (n == "RT2" and end < 3)
        print("%s: %s" % (n, what if fails else "within 5%% up to t = %d" % end))
        for a, b in low:
            if n != "RT4":
                part = [x[(x[:, 0] >= a - 1e-9) & (x[:, 0] <= b + 1e-9)] for x in (one, q)]
                covers = q[-1, 0] >= b - 1e-9
                print("  t = %.2f to %.2f: %s" % (a, b, "depth over RT1's, over the largest %.2f, over its own wave %.2f (asked: 0.8)" % tuple(part[1][:, k].min() / min(part[0][:, k].min(), -1e-300) for k in (3, 4)) if covers else "not covered"))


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
    if sys.argv[1] == "RTlate":
        sys.exit(real_late(sys.argv[2]))
    if sys.argv[1] == "RTwindows":
        sys.exit(real_windows(sys.argv[2]))
    if sys.argv[1] == "figures":
        sys.exit(last_figures(sys.argv[2], sys.argv[3]))
    (real if sys.argv[1] in ("W+", "W-") else real_time if sys.argv[1] in REAL else arrival if sys.argv[1].startswith("V-") else main)(sys.argv[1], sys.argv[2])
