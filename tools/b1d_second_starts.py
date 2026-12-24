"""What decides which start of the second code's list settles first, for the sweep cases whose log line carries an
"@f" mark.  Calls the frozen second code (turbmom.b1d_second.refine, unchanged) as its `solve` does, once per start of
START_LIST, with the start factor as it is and multiplied by 1 + d for |d| from 1e-15 to 1e-13.  Off the benchmark's
rows.  Prints no value: only how each attempt ended and differences in units of 0.1 %.  The output depends on the
machine (that is the question), so it is not a replayed validation log.
    python tools/b1d_second_starts.py <flow> <index> <model> [trials per start]
"""
import collections
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "validation"), str(ROOT / "src")]
import numpy as np  # noqa: E402

from turbmom import b1d_second as second  # noqa: E402
from turbmom_b1d_sweep_common import CASES, TOL, both_starts, quiet  # noqa: E402

LEVELS, DEGREE, ASK, SETTLED = [20, 40, 80, 160], 5, 2e-5, 2e-4     # b1d_second.solve's defaults and settling test


def attempt(case, model, mult):
    pkw = dict(inertial=False, const_mu=False, start_mult=mult)
    try:
        out, change, ok, mr, _, _, hist = second.refine(case, model, LEVELS, DEGREE, ASK, False, pkw)
    except Exception as exc:                                        # noqa: BLE001
        return f"raised {type(exc).__name__}", None, ""
    grids = " ".join(f"{n}:{'ok' if good else 'CAP'}/{it}" for n, _, good, it in hist)
    if not all(np.isfinite(v) for v in out.values()):
        return "not finite", None, grids
    if ok and change < SETTLED:
        return "settled", out, grids
    last_ok = hist[-1][2]
    how = ("iteration cap on the last mesh" if not last_ok else "laminar" if mr < 1 else
           "converged, the last refinement still changes it")
    return how, None, grids + f"  last change {change:.1e} mut/mu {mr:.3g}"


def main(flow, index, model, trials=9):
    np.seterr(all="ignore")
    case = CASES[flow][index]
    rng = np.random.default_rng(20261223)
    with quiet():
        states, _ = both_starts(case, model, limit=TOL)
    first = {q: states[("main", q)][0][1] for s, q in states if s == "main"}
    print(f"{flow} {index} {model}: {trials} perturbed attempts and one unperturbed per start", flush=True)
    seen, ends = [], {}
    for mult in second.START_LIST:
        factors = [mult] + [mult * (1 + float(rng.choice((-1, 1)) * 10 ** rng.uniform(-15, -13))) for _ in range(trials)]
        for i, f in enumerate(factors):
            with quiet():
                how, out, grids = attempt(case, model, f)
            ends.setdefault(mult, []).append(how)
            if out is not None:
                seen.append(out)
            diff = "" if out is None else f"  against the first code {max(abs(first[q] / out[q] - 1) for q in out) / TOL:.3f}"
            print(f"  start x{mult:<4g} {'as is    ' if i == 0 else f'd {f / mult - 1:+.0e}'}  {how:48s}{diff}  [{grids}]",
                  flush=True)
    for mult, how in ends.items():
        print(f"start x{mult:<4g} " + ", ".join(f"{k} {v}" for k, v in collections.Counter(how).items()))
    wins = collections.Counter(next((m for m in second.START_LIST if ends[m][i] == "settled"), None)
                               for i in range(trials + 1))
    print("first of the list to settle: " + ", ".join(f"x{m:g} {v}" if m else f"none {v}" for m, v in wins.items()))
    spread = max((abs(a[q] / b[q] - 1) for a in seen for b in seen for q in a), default=0.0)
    print(f"all settled attempts apart by at most {spread / TOL:.4f} (units of 0.1 %)")


if __name__ == "__main__":
    a = sys.argv
    main(a[1], int(a[2]), a[3], *(int(x) for x in a[4:5]))
