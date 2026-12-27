"""The word of C-exact with the conditions of its gate ruling, tried on made-up tracks (no flow).  Plan: reports/turbmom_ops/push/exact-control/plan.md, section 3.  A few seconds."""
import contextlib
import io
import os
import sys
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from exact_control_run import alive, verdict, verdict30  # noqa: E402

one, fall = (lambda t: 1 + 0 * t), (lambda a: lambda t: np.exp(-a * t))


def made(seed, f, end=20, living=128, rest=0.8, swing=0.25, uv=0.6, size=3.0, even=False):
    """a track whose budget closes; `living` draws follow f, the others also die at the rate `rest` (even: the living spread evenly over the draws, so that groups of draws scatter little); the average is held at size * f"""
    t = np.arange(0, end + 1e-4, 0.02)
    e = 1 + swing * np.sin(2 * np.pi * (t[:, None] / 3.3 + np.random.default_rng(seed).random(128)))
    dead = np.setdiff1d(np.arange(128), np.arange(living) * 128 // living) if even else np.arange(living, 128)
    e[:, dead] *= np.exp(-rest * t)[:, None]
    e *= (size * f(t) / e.mean(1))[:, None] * (1 + 0.02 * np.sin(2 * np.pi * t / 3.3))[:, None]
    E = e.mean(1)
    return np.c_[t, E, uv * f(t), 1 - np.gradient(E, t), 0 * t, 0 * t, 0 * t + 1, e]


def four(f, dead=fall(0.5), others=None, **k):
    g = others or f
    return dict(E0=made(9, dead), E1=made(1, f, **k), E2=made(1, f, **k), E3=made(2, g, **k))


grow, slow = fall(-0.02), fall(0.009)
late = lambda t: np.where(t > 22, np.exp(-0.6 * (t - 22)), 1.0)  # noqa: E731
blown = lambda t: np.where(t > 12, 2e4, 1.0)  # noqa: E731
noise = four(one)
noise["E3"] = made(2, one, size=3.6)
odd = "  [the control hadn't died by 20 units]"
CASES = [("all alive", four(one), "lives for 20 units"),
         ("48 of 128 alive, evenly spread", four(one, living=48, swing=0.02, even=True), "lives for 20 units, on average only: no answer for table E"),
         ("8 of 128 alive (judge)", four(one, living=8, swing=0.02), "didn't count (lines between the runs)"),
         ("8 alive, wide scatter (judge)", four(one, living=8, swing=0.9), "didn't count (lines between the runs)"),
         ("E0 barely fading beside slow falls (judge)", four(slow, dead=fall(0.011)), "didn't count (the control E0)"),
         ("E0 fading well below the others", four(one, dead=fall(0.1)), "lives for 20 units" + odd),
         ("E0 blows up", four(one, dead=blown), "didn't count (the control E0)"),
         ("one run grows by 0.7% more a unit", four(fall(-0.0075), others=fall(-0.0115)), "alive, no single word"),
         ("all grow", four(grow), "still growing"), ("all fade", four(fall(0.04)), "still fading"), ("all die", four(fall(0.5)), "died"),
         ("one run 20% higher", noise, "didn't count (lines between the runs)"), ("a run is missing", {k: v for k, v in four(one).items() if k != "E3"}, "not finished")]
bad = 0
for name, q, want in CASES:
    with contextlib.redirect_stdout(io.StringIO()):
        got = verdict(q)
    bad += got != want
    print("%-4s %-46s alive %3d  %s" % ("ok" if got == want else "MISS", name, alive(q["E1"])[0], got))
print("to t = 30")
on = lambda f, **k: {n: made(s, f, 30, **k) for n, s in (("E1", 1), ("E2", 1), ("E3", 2))}  # noqa: E731
nan = on(one)
nan["E2"][-3:, 9] = np.nan
short = dict(on(one), E3=made(2, one, 25))
few = on(one, living=48, swing=0.02, even=True)
for name, q, at20, want in [("all alive", on(one), "lives for 20 units", True), ("dies after 22", on(late), "lives for 20 units", False), ("48 alive, evenly spread", few, "lives for 20 units", False),
                            ("not a number in one draw", nan, "lives for 20 units", False), ("one run ends at 25", short, "still growing", False), ("on average only at 20", on(one), CASES[1][2], False),
                            ("still fading at 20", on(one), "still fading", False), ("alive, no single word at 20", on(one), "alive, no single word" + odd, True)]:
    with contextlib.redirect_stdout(io.StringIO()):
        got = verdict30(q, at20)
    bad += got != want
    print("%-4s %-46s %s" % ("ok" if got == want else "MISS", name, "may be read" if got else "no answer past 20 units"))
print("ALL WORDS AS THEY SHOULD BE" if not bad else "MISSED: %d" % bad)
sys.exit(bool(bad))
