"""Shared by the B1D solver checks: run a case from both starts and let the scorer's own functions (tools/b1d_score.py)
say what each start and each solve is.  There is one set of status rules, the scorer's."""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
import b1d_score as score  # noqa: E402
from turbmom import b1d  # noqa: E402


def solver_tag(*extra):
    """ " [solver <path> sha256:<64 hex>; ...]" for a log's first line: the solver files that made it, hashed."""
    files = [f"src/turbmom/{n}.py" for n in ("b1d", "b1d_rows_map") + extra]
    return " [solver " + "; ".join(f"{f} sha256:{hashlib.sha256((ROOT / f).read_bytes()).hexdigest()}"
                                   for f in files) + "]"


def check_row(case, quantity, value=1.0):
    """a stand-in row for a case that is not a row: relative bands, so the step-2 limit is 0.1 % of the value."""
    kind = "sink" if case["flow"] == "sink" else "wall"
    return dict(w=None, value_unit="fraction of the value", quantity=quantity, flow_kind=kind, value_centre=value)


def start_state(record, row, siblings):
    """(state, value, reason) of one start record, by the scorer: it is offered each status word and keeps the one
    that its own rules give."""
    last = None
    for word in score.STATES:
        try:
            return score.start_state(dict(record, status=word), row, siblings, "check")
        except score.Refused as exc:
            last = exc
    raise last


def both_starts(case, model, limit=2e-4, inertial=False):
    """{(solve, quantity): [state of start 1, state of start 2]}, each (state, value, reason), and the records."""
    names = dict(channel=["Ub_plus"], pipe=["Ub_plus", "lambda"], open_channel=["Ub_plus"], couette=["Cf"],
                 annulus=["Cf_inner", "Cf_outer"], cp_kkh=["Retau_fixed", "Retau_moving"],
                 cp_flowrate=["Retau_fixed", "Retau_moving"], cp_cpqs=["Retau_fpg"], cp_cheng=["Retau_top"],
                 rotating_channel=["Retau_unstable", "Retau_stable"], rotating_pipe=["lambda"],
                 curved_channel=["Cf_convex", "Cf_concave"], injection=["Cf_blown", "Cf_suction"],
                 rough_pipe=["lambda"], rough_channel=["dUplus"], compressible_channel=["Cf"],
                 compressible_pipe=["Cf"], sink=["Re_theta", "H"])[case["flow"]]
    lim = {q: (lambda v: limit * abs(v)) for q in names}
    runs = [b1d.records(case, model, mult, lim, inertial=inertial) for mult in (1.0, 10.0)]
    siblings = {q: check_row(case, q) for q in names}
    out = {}
    for q in names:
        for s in runs[0][q]:
            out[(s, q)] = [start_state(r[q][s], siblings[q], siblings) for r in runs]
    return out, runs


def state_of(starts, limit=2e-4):
    """the two starts of one solve, by the scorer's solve rule."""
    row = dict(w=None, value_unit="fraction", value_centre=1.0)
    return score.solve_state(starts, row, [s[1] for s in starts])
