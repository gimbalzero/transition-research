"""Driver of factor_search_plan.md (reports/turbmom_ops/push/bench/), to the conditions of judge/push_factor_search_gate.md.  NOT TO BE STARTED before Fitzwilliam's list of the conditions and the coordinator's word.
    python tools/v2_bench_factor_search.py a FOLDER                 part (a): the hard stirred case, S1 to S4.  The same command goes on where it stopped
    python tools/v2_bench_factor_search.py b-near RUN FOLDER        part (b): is RUN's exchange within 20% of that of a constant past?  Only over or not over is printed
    python tools/v2_bench_factor_search.py b-search RUN FOLDER      the one wall search, after its cost rule.  Its word goes into searches.md before the next line is used
    python tools/v2_bench_factor_search.py b-second RUN FOLDER      last age 20 from the state found, only after "converged"
FOLDER holds states (mean flow inside): never pushed, never opened.  Every solve goes through the row guard, with Re_tau before it and with Re_tau and Re_b in one call after it; what a solve says
is printed only when the guard is clear.  Never printed: bulk velocity, friction, profiles, loss in wall units, anything on how the exchange divides by age."""
import os
import pickle
import sys
import time
from calendar import timegm
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
from b1d_row_guard import Incomplete, NearRow, RowGuard  # noqa: E402
from turbmom import v2_bench as B  # noqa: E402
from turbmom import v2_bench_cap  # noqa: E402
from turbmom import v2_bench_factor_newton as FN  # noqa: E402
from turbmom import v2_bench_factors as X  # noqa: E402
from turbmom import v2_bench_newton as N  # noqa: E402
from turbmom import v2_bench_run as Go  # noqa: E402
from turbmom_v2_bench_checks import stirring  # noqa: E402
from v2_bench_basis import fingerprint, same  # noqa: E402

v2_bench_cap.one = Go.cap_tight
herm = B.herm
utc = lambda text: timegm(time.strptime(text, "%Y-%m-%d %H:%M"))
NO_NEW_Q, STOP, NO_WALL = utc("2026-12-26 23:00"), utc("2026-12-27 07:30"), utc("2026-12-27 02:00")
LADDER = [(Re, q) for Re in (120, 100, 80) for q in (10, 5, 2.5, 1.25, 0.625)]
AGES, MODES, STEP, TIMES, HARD = (0.01, 1.15, 10), 18, 0.04, (2.0, 4.0), 5
up = lambda: time.time() > STOP


def say(text):
    print(time.strftime("%H:%M:%S ", time.gmtime()) + text, flush=True)


def save(path, thing):
    path.with_suffix(".new").write_bytes(pickle.dumps(thing))
    os.replace(path.with_suffix(".new"), path)


def load(path, ch):
    st = pickle.loads(path.read_bytes())
    if not same(ch, st["basis"]):
        sys.exit(f"{path.name}: the state's basis isn't this machine's; refused")
    return st


def guarded(ch, name, folder, solve):
    """solve() -> U, rest.  Returns 'clear', 'near a row' or 'no such flow', and rest only if clear.  The guard's own text goes to the closed file"""
    closed, Re = open(folder / f"{name}_guard.closed", "a"), 1 / ch.nu
    guard = RowGuard(f"bench {name}", log=lambda *a: print(*a, file=closed, flush=True))

    def shut():                                                          # also after a stop: what became of the solve is said, and the guard is closed
        try:
            guard.close(dropped="state dropped, nothing of it given")
        except (NearRow, Incomplete) as y:
            print("at close:", type(y).__name__, file=closed, flush=True)
            guard.close = lambda *a, **k: None
    try:
        with guard.solve("plane", Re_tau=Re) as c:
            U, rest = solve()
            c.result(Re_tau=Re, Re_b=Re * float((ch.phi.T @ ch.w) @ U / 2))
        guard.close()
        return "clear", rest
    except NearRow:
        shut()
        return "near a row", None
    except Incomplete as x:
        print(x, file=closed, flush=True)
        shut()
        if "no such flow" not in str(x):
            raise RuntimeError(f"{name}: the row guard could not compare; see the closed file") from None
        return "no such flow", None
    except BaseException:
        shut()
        raise


def report(name, o):
    m, n = o["m"], o
    text = "WORD %s: %s%s; steps %d, directions %d, trials given up for an uncertified cap %d" % (name, o["word"], " (%s)" % o["more"] if o["more"] else "", n["steps"], n["directions"], n["uncertified"])
    if m:
        text += "\n  rate %.1e budget %.1e%% own momentum %.1e point by point %.1e (floor %.1e)  largest own-size balance %.1e in block (%d, %d)  all lines met: %s\n  energy %.6f largest <uv> %.5f  most motions cut %d\n  smallest r/r_max by block: %s" % (
            m["rate"], 100 * m["budget"], m["own_momentum"], m["momentum"], m["floor"], m["own_size"], *m["own_at"], m["lines"], m["energy"], m["share"], m["cut"], " ".join("%.0e" % w for w in m["weakest"].ravel()))
    return text


def newton(ch, name, folder, U, A, Q, ages, point, pool):
    """one search, saved after every step; its steps are printed when the guard is clear, before that only their number"""
    path, mark, told, refused = folder / f"{name}.state", fingerprint(ch), folder / f"{name}_steps.closed", folder / f"{name}.refused"
    if refused.exists():                                                 # a refusal stands: the same command never solves it again
        say(f"WORD {name}: row guard '{refused.read_text()}', said before; not solved again")
        return refused.read_text(), None

    def tell(t):
        with open(told, "a") as f:
            f.write("  " + t + "\n")
        say(f"{name}: {t.split('  balance')[0]}")                          # the step's number only
    n = FN.Newton(ch, B.ages(*ages), Q, pool=pool, tell=tell)
    n.POINT = point
    st = load(path, ch) if path.exists() else None

    def solve():
        u, a, o = n.solve(U, A, st=st, keep=lambda x: save(path, dict(x, basis=mark)), clock=up)
        return u, (u, a, o)
    how, got = guarded(ch, name, folder, solve)
    if how != "clear":
        refused.write_text(how)
        path.unlink(missing_ok=True)                                     # the state is dropped, nobody carries it on
        say(f"WORD {name}: row guard '{how}'; nothing of it is given")
        return how, None
    if told.exists():
        print(told.read_text(), end="")
    say(report(name, got[2]))
    save(folder / f"{name}.found", dict(U=got[0], A=got[1], o=got[2], basis=mark))
    return how, got


def off(ch, a, b):
    """energy, largest <uv>, mean flow of a against b"""
    r, s = a[1] @ herm(a[1]), b[1] @ herm(b[1])
    return abs(ch.total(r) / ch.total(s) - 1), abs(np.abs(ch.stress(r)).max() / np.abs(ch.stress(s)).max() - 1), float(np.linalg.norm(a[0] - b[0]) / np.linalg.norm(b[0]))


def shaken(A, share, seed=2):
    """every motion changed by up to `share`, at random"""
    rng = np.random.default_rng(seed)
    Z = rng.normal(size=A.shape) + 1j * rng.normal(size=A.shape)
    Z = (Z + herm(Z)) / 2
    e, v = np.linalg.eigh(Z / np.linalg.norm(Z, 2, axis=(-1, -2))[..., None, None])
    return A @ ((v * np.exp(share / 2 * e)[..., None, :]) @ herm(v))


# ---- part (a)
class NoState(Exception):
    pass


def small(Re):
    return B.Channel(B.Even(2, 2, np.pi, np.pi / 2), MODES, 1 / Re, threads=4)


def begin(Re, q, folder, pool):
    """real time, stirred, energy 6 without a past, nothing dropped, births whole; the guard at both times.  Returns how it went and the states at the two times, raised where they are nearly empty"""
    ch, name = small(Re), f"start_{Re}_{q}"
    path, mark, Q, out = folder / f"{name}.state", fingerprint(ch), stirring(ch, q), []
    for T in TIMES:
        done = folder / f"{name}_t{T:g}.found"
        if not done.exists():
            st = load(path, ch) if path.exists() else None
            r = Go.RealTime(ch, *Go.start(ch, 6.0), STEP, TIMES[-1], border=1e-6, pool=pool, Q=Q, st=st, whole=True)

            def solve():
                while r.m.t < T - 1e-9:
                    if up():
                        raise FN.TimeUp
                    x = r.step()
                    if not np.isfinite(x[2]) or x[2] > 1e4:              # "blew up" of real_time.md
                        raise NoState
                    if len(r.track) % 5 == 0:
                        save(path, dict(r.state(), basis=mark))
                return r.m.U, (r.m.U, r.m.R, r.bad)
            try:
                how, got = guarded(ch, name, folder, solve)
            except (NoState, np.linalg.LinAlgError, ValueError) as x:   # ValueError: a matrix exponential of numbers that aren't finite
                if isinstance(x, ValueError) and "NaN" not in str(x) and "infinity" not in str(x).lower() and "infs" not in str(x):
                    raise                                                # another fault: the program ends with it
                say(f"{name}: ended by {type(x).__name__}{': ' + str(x) if str(x) else ': energy above 1e4 or not finite'}, at t = {r.m.t:.2f}")
                path.unlink(missing_ok=True)
                return "blew up on the way", None
            if how != "clear":
                path.unlink(missing_ok=True)
                return how, None
            save(path, dict(r.state(), basis=mark))
            save(done, dict(U=got[0], R=got[1], bad=got[2], basis=mark))
        st = load(done, ch)
        R, raised = X.raised(st["R"])
        out.append((st["U"], X.factor(R)))
        say(f"{name}: t = {T:g}, row guard clear, maps without certificate on the way {st['bad']}, averages raised {raised}")
    return "clear", out


def ended(folder):
    """a guard refusal after the hard state was chosen ends (a) for good (condition 6)"""
    return sorted(folder.glob("S*.refused"))


def part_a(folder, pool):
    if ended(folder):
        return say(f"(a) ended: guard, not held (in {ended(folder)[0].stem}); not solved again")
    log, chosen = folder / "ladder.pkl", None
    ladder = pickle.loads(log.read_bytes()) if log.exists() else {}
    for Re, q in LADDER:
        if (Re, q) not in ladder:
            if time.time() > NO_NEW_Q and not (folder / f"start_{Re}_{q}.state").exists():
                return say("(a): no new strength after 23:00 UTC; ended without a hard case")
            say(f"start: Re_tau {Re}, strength {q}")
            how, states = begin(Re, q, folder, pool)
            if how == "clear":
                try:
                    cut = X.balance(small(Re), *states[1], B.ages(*AGES), stirring(small(Re), q), pool=pool)["cert"]["cut"]
                    how = "hard" if cut >= HARD else "not hard"
                    say(f"start: at t = {TIMES[1]:g} at most {cut} motions of one block cut at an age")
                except X.Uncertified:
                    how = "no certificate at the start"
            say(f"start: Re_tau {Re}, strength {q}: {how}")
            ladder[Re, q] = how
            save(log, ladder)
        if ladder[Re, q] == "near a row":
            return say("(a): near a row; everything ends, the coordinator decides")
        if ladder[Re, q] == "hard":
            chosen = Re, q
            break
    if chosen is None:
        return say("(a): no hard case in the whole list; back to the judge")
    Re, q = chosen
    ch, Q = small(Re), stirring(small(Re), q)
    _, states = begin(Re, q, folder, pool)
    out = {}

    def run(name, start, ages=AGES):
        path = folder / f"{name}.found"
        if path.exists():
            st = load(path, ch)
            out[name] = st["U"], st["A"], st["o"]
        else:
            how, got = newton(ch, name, folder, *start, Q, ages, False, pool)
            if how != "clear":
                return False
            out[name] = got
        return out[name][2]["word"].startswith("converged")
    if not run("S1", states[1]):
        return say("(a) ended: guard, not held (in S1)" if ended(folder) else "(a) DOESN'T HOLD: S1 didn't converge")
    one, cut = out["S1"], out["S1"][2]["m"]["cut"]
    say("S1: %s; at the state found at most %d motions of one block are cut at an age%s" % (one[2]["word"], cut, "" if cut >= HARD else ": (a) DIDN'T TEST A HARD STATE"))
    ok = cut >= HARD
    for name, start, ages, limit in (("S2_from_t2", states[0], AGES, 1e-3), ("S2_shaken", (one[0], shaken(one[1], 0.1)), AGES, 1e-3), ("S3_last_20", one[:2], (0.01, 1.15, 20), 0.02), ("S3_ratio_107", one[:2], (0.005, 1.07, 10), 0.02)):
        good = run(name, start, ages)
        if name not in out:
            return say(f"(a) ended: guard, not held (in {name})")
        d = off(ch, out[name], one)
        say("%s: %s; off S1: energy %.1e, largest <uv> %.1e, mean flow %.1e; line %.0e: %s" % (name, out[name][2]["word"], *d, limit, "within" if good and max(d) <= limit else "MISSES"))
        ok &= good and max(d) <= limit
    weakest = float(one[2]["m"]["weakest"].min())
    border = min(1e-8, weakest / 100)
    memory, s = N.Memory(border=border, pool=pool, whole=True), B.ages(*AGES)

    def other():
        R = one[1] @ herm(one[1])
        return one[0], Go.Run(ch, memory, s, {}, Q).measure(B.evaluate(ch, memory, one[0], R, s), ch.linear(one[0]), one[0], R)
    how, m = guarded(ch, "S4", folder, other)
    if how != "clear":
        (folder / "S4.refused").write_text(how)
        return say("(a) ended: guard, not held (in S4)")
    good = m["uncertified"] == 0 and m["rate"] <= 1e-3 and m["budget"] <= 5e-4
    say("S4: the present program at S1's state, border %.0e: rate %.1e (line 1e-3), work against loss %.1e%% (line 0.05%%), maps without certificate %d: %s" % (border, m["rate"], 100 * m["budget"], m["uncertified"], "within" if good else "MISSES"))
    say("(a) %s by the program's reading; somebody else reads S1 to S4 against their lines" % ("HOLDS" if ok and good else "DOESN'T HOLD"))
    say("how the list went: " + "; ".join(f"Re_tau {a} strength {b:g}: {c}" for (a, b), c in ladder.items()))


# ---- part (b)
def wall():
    Kx, Kz, box, Nv = Go.SIZES["A"]
    return B.Channel(B.Even(Kx, Kz, np.pi * box, np.pi / 2 * box), Nv, 1 / 150)


REACHED, SWIRLS = 5.0, 0.1


def real_state(run, folder, ch):
    """condition 8.  An ended run: guard clear, a word that counts, t at least 5, <uv> over 10% in its last two units.  A run that is still going (the coordinator, 17:37 UTC: allowed from t = 5 on): the same
    read from the state itself, by the run's own rules; its row guard hasn't spoken, so the guard of this program speaks for the state (in `near`, with both numbers).  The state is copied once, at the first
    reading, and every later command uses that copy, RUN_start.state"""
    import shutil

    from v2_bench_channel import REAL, real_word
    from v2_bench_direct import lines_of
    from v2_bench_direct import load as checked
    log, copy = folder / f"{run}.log", folder / f"{run}_start.state"
    ended_ = log.exists() and any(x.startswith("DONE exit") for x in log.read_text().splitlines())
    if not copy.exists():
        if ended_:
            lines_of(run, folder)
        shutil.copyfile(folder / f"{run}.state", copy.with_suffix(".new"))
        os.replace(copy.with_suffix(".new"), copy)
        copy.with_suffix(".how").write_text("ended" if ended_ else "still running")
    st = checked(f"{run}_start", folder, ch)                             # the basis, by the run's own record
    q = np.array(st["track"], float)
    one = int(round(1 / (q[1, 0] - q[0, 0])))
    leaks = [Go.RealTime.leak(type("T", (), dict(track=st["track"])), j * one, (j + 1) * one) for j in range((len(q) - 1) // one)]
    word = real_word(q, REAL[run][2], leaks, st["bad"]) if run in REAL else None
    reason = ("its word is against it" if word and word.startswith(("didn't count", "blew up")) else f"it hasn't reached t = {REACHED:g}" if q[-1, 0] < REACHED - 1e-9
              else "largest <uv> was under 10% in the last two units" if q[q[:, 0] > q[-1, 0] - 2, 3].min() <= SWIRLS else "")
    say(f"{run}: {copy.with_suffix('.how').read_text()} when its state was copied, t = {q[-1, 0]:.2f}; condition 8: {'met' if not reason else 'NOT met, ' + reason}")
    if reason:
        copy.unlink()                                                    # a run that is still going may meet it later
        sys.exit(1)
    return st


def near(run, folder, pool):
    if (folder / f"near_{run}.refused").exists():
        return say(f"{run}: row guard, said before; not evaluated again")
    ch = wall()
    st = real_state(run, folder, ch)
    dt = st["track"][1][0] - st["track"][0][0]

    def solve():
        m = B.March(ch, st["U"], st["R"], dt, len(st["G"]), cap=lambda R: v2_bench_cap.Cap(R, 1e-6, pool), G=st["G"], old=st["old"])
        ev = B.evaluate(ch, N.Memory(pool=pool), st["U"], st["R"], dt * np.arange(len(st["G"]) + 1))      # like with like: the run's own births, steps and last age
        return st["U"], N.apart(ch, B.exchange(ev, st["R"]), m.exchange(m.R, m.G, m.old))
    how, far = guarded(ch, f"near_{run}", folder, solve)
    if how == "clear":
        (folder / f"near_{run}_figure.closed").write_text(f"{far}\n")
        save(folder / f"near_{run}.ok", far <= 0.2)
    else:
        (folder / f"near_{run}.refused").write_text(how)
    say(f"{run}: exchange with a constant past against the run's own: " + ("over 20%: (b) ends" if how == "clear" and far > 0.2 else "not over 20%" if how == "clear" else f"row guard '{how}'"))


def dear(ch, U, A, ages, pool):
    """condition 9: ten steps of one guide and twelve evaluations, from the first evaluation in factors"""
    n = FN.Newton(ch, B.ages(*ages), pool=pool)
    t = time.time()
    b = n.balance(U, A, keep=True)
    t1 = time.time()
    n.prepare((U, A), b)
    hours = 10 * (time.time() - t1 + 12 * (t1 - t)) / 3600
    say("cost: one evaluation %.0f s, one guide %.0f s, ten steps %.1f h%s" % (t1 - t, time.time() - t1, hours, ": too dear, not started" if hours > 5 else ""))
    return hours > 5


def wall_search(run, folder, pool, second=False):
    name, ages = (f"W2_{run}_last_20", (0.01, 1.15, 20)) if second else (f"W1_{run}", AGES)
    ch = wall()
    if (folder / f"{name}.refused").exists():
        return say(f"WORD {name}: row guard, said before; not solved again")
    if not (folder / f"{name}.state").exists():
        if time.time() > NO_WALL:
            return say(f"WORD {name}: not started, after 02:00 UTC")
    if second:
        st = load(folder / f"W1_{run}.found", ch)
        if not st["o"]["word"].startswith("converged"):
            return say("no second search: the first didn't converge")
        U, A = st["U"], st["A"]
    else:
        ok = folder / f"near_{run}.ok"
        if not ok.exists() or not pickle.loads(ok.read_bytes()):
            return say(f"{run}: b-near hasn't said 'not over 20%'; no search")
        st = real_state(run, folder, ch)
        R, raised = X.raised(st["R"])
        U, A = st["U"], X.factor(R)
        say(f"{name}: start {run} at t = {st['t']:.2f}; averages raised to 1e-10 of their block's largest: {raised}")
    if not (folder / f"{name}.state").exists():
        try:
            if dear(ch, U, A, ages, pool):
                return say(f"WORD {name}: too dear")
        except X.Uncertified:
            return say(f"WORD {name}: didn't count (a map of the first evaluation has no certificate)")
    how, got = newton(ch, name, folder, U, A, 0, ages, True, pool)
    if how == "clear" and got[2]["word"].startswith("converged"):
        d = off(ch, got, (U, A))
        say("%s against its start: energy and largest <uv> %s" % (name, "within 20%: near" if max(d[:2]) <= 0.2 else "not within 20%: not near") if not second else
            "%s against last age 10: energy %.1e, largest <uv> %.1e, mean flow %.1e; line 2e-2" % (name, *d))


if __name__ == "__main__":
    workers = ProcessPoolExecutor(4, mp_context=get_context("fork"))
    list(workers.map(abs, range(8)))
    where = Path(sys.argv[-1])
    where.mkdir(parents=True, exist_ok=True)
    try:
        if sys.argv[1] == "a":
            part_a(where, workers)
        elif sys.argv[1] == "b-near":
            near(sys.argv[2], where, workers)
        else:
            wall_search(sys.argv[2], where, workers, second=sys.argv[1] == "b-second")
    except FN.TimeUp:
        say("stopped: clock (07:30 UTC); states saved")
