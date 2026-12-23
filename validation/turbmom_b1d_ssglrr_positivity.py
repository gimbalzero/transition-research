"""SSG/LRR-omega: are omega^(-1/2) and every normal stress (so k) positive at every node of every solve? Off the rows.

Run:  python validation/turbmom_b1d_ssglrr_positivity.py [wall|layers]   (no argument: both, as in the .log)
Each runner's stand-in cases (none has the inputs of a frozen row) go through the row procedure up to 200 cells, both
starts. Every path that makes or moves a state is wrapped from outside: the starting fields, the move to a finer grid,
the step limiter of Newton and of the march, and what solve and march return. Printed per case: how many states, how
many non-positive node values among them, and over the converged solves the smallest S / max S, k and normal stress.
No solver file is changed.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))
import b1d_rsm_layers as Y  # noqa: E402
import b1d_rsm_other as O  # noqa: E402
import b1d_rsm_rows as T  # noqa: E402
import b1d_rsm_walls as W  # noqa: E402
import b1d_rsm_walls_add as D  # noqa: E402
import b1d_run_rows as R  # noqa: E402

rows_map = R.load(ROOT, "b1d_rows_map")
NMAX = 200


def new_tally():
    return dict(states=0, bad=0, solves=0, converged=0, s=np.inf, k=np.inf, rr=np.inf)


tally = new_tally()


def look(q, normal, s):
    """count a state's non-positive (or non-finite) node values."""
    part = np.c_[q[:, normal], q[:, s]]
    tally["states"] += 1
    tally["bad"] += int(np.sum(~(part > 0)))


def wrap(cls, name, normal, s, kind):
    original = getattr(cls, name)

    def wrapped(self, *a, **kw):
        out = original(self, *a, **kw)
        if kind == "state":
            look(out, normal, s)
        else:
            q, info = out
            look(q, normal, s)
            tally["solves"] += 1
            if info["converged"]:
                tally["converged"] += 1
                tally["s"] = min(tally["s"], float(q[:, s].min() / q[:, s].max()))
                tally["k"] = min(tally["k"], float(0.5 * q[:, normal].sum(1).min()))
                tally["rr"] = min(tally["rr"], float(q[:, normal].min()))
        return out

    setattr(cls, name, wrapped)


def wrap_function(module, name, normal, s):
    original = getattr(module, name)

    def wrapped(*a, **kw):
        out = original(*a, **kw)
        look(out, normal, s)
        return out

    setattr(module, name, wrapped)


def report(label, problem):
    t = tally
    # the log holds what every processor class reproduces; how many states and solves the path took, and the smallest
    # values met on it, go to stderr
    print("%-58s %s non-positive %d" % (label, problem, t["bad"]), flush=True)
    print("%-58s states %5d  solves %3d (%3d converged)  min S/Smax %.1e  min k %.1e  min normal %.1e" % (
        label, t["states"], t["solves"], t["converged"], t["s"], t["k"], t["rr"]), file=sys.stderr, flush=True)


def checked(rows):
    frozen = [i for i, r in rows.items() if R.is_frozen(i, r)]
    assert not frozen, frozen
    return rows


def wall():
    m = R.load(ROOT, "b1d_ssglrr")
    mine = R.load(ROOT, "b1d_ssglrr_rows")
    more = R.load(ROOT, "b1d_ssglrr_more")
    walls = R.load(ROOT, "b1d_ssglrr_walls")
    graded = R.load(ROOT, "b1d_ssglrr_graded")
    other = R.load(ROOT, "b1d_ssglrr_other")
    normal, s = [2, 3, 4], m.S
    wrap(m.Solver, "_limit", normal, s, "state")
    wrap(m.Solver, "start", normal, s, "state")
    wrap(walls.OwnWalls, "start", normal, s, "state")
    wrap(m.Solver, "solve", normal, s, "solve")
    wrap(m.Solver, "march", normal, s, "solve")
    wrap_function(m, "interpolate", normal, s)
    assert more.Cheng._limit is m.Solver._limit and walls.OwnWalls._limit is m.Solver._limit
    sets = [("six flows", T.cases(checked(T.trial_rows())), None),
            ("other flows", T.cases(checked(O.trial_rows())), other),
            ("own-wall starts", W.cases(checked(W.trial_rows())), walls),
            ("own-wall starts, graded grid", D.cases(checked(D.trial_rows())), graded)]
    total = 0
    for name, cases, module in sets:
        for case, group in cases:
            tally.update(new_tally())
            limits = rows_map.limits(group)
            label = "%s: %s" % (name, group[0]["row_id"])
            try:
                if module is None:
                    for factor in (1, 10):
                        mine.start_run(case["flow"], case, factor, limits, nmax=NMAX, fine=NMAX)
                else:
                    with module.installed() as base:
                        for factor in (1, 10):
                            base.start_run(case["flow"], case, factor, limits, nmax=NMAX, fine=NMAX)
                report(label, "ok    ")
            except Exception as exc:                                    # reported, never hidden
                report(label, "RAISED %s" % type(exc).__name__)
            total += tally["bad"]
    print("non-positive node values in all: %d" % total)


def layers():
    L = R.load(ROOT, "b1d_ssglrr_layers")
    mine = R.load(ROOT, "b1d_ssglrr_layer_rows")
    normal, s = [1, 2, 3], 5
    for cls in (L.Sink, L.Compressible):
        wrap(cls, "limit", normal, s, "state")
        wrap(cls, "start", normal, s, "state")
    wrap(L.Problem, "solve", normal, s, "solve")
    wrap(L.Problem, "march", normal, s, "solve")
    wrap_function(L, "sink_move", normal, s)
    wrap_function(mine, "_move", normal, s)
    total = 0
    for case, group in T.cases(checked(Y.trial_rows())):
        tally.update(new_tally())
        limits = rows_map.limits(group)
        label = "sink and supersonic: %s" % group[0]["row_id"]
        try:
            for factor in (1, 10):
                mine.start_run(case, factor, limits, nmax=NMAX, fine=NMAX)
            report(label, "ok    ")
        except Exception as exc:
            report(label, "RAISED %s" % type(exc).__name__)
        total += tally["bad"]
    print("non-positive node values in all: %d" % total)


if __name__ == "__main__":
    np.seterr(all="ignore")
    if len(sys.argv) > 1:
        {"wall": wall, "layers": layers}[sys.argv[1]]()
    else:                               # one process each: the wrapping of one part must not reach the other
        for part in ("wall", "layers"):
            print("== " + part, flush=True)
            subprocess.run([sys.executable, __file__, part], check=True)
