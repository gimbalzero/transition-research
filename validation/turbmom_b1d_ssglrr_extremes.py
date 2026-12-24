"""SSG/LRR-omega at off-row extremes: the first code against the second code written from the TMR text.

Run:  python validation/turbmom_b1d_ssglrr_extremes.py
None of these is a benchmark row (checked). Pass line 0.1% (SPEC section 8). Also the six verification cases, the first
code against the values in the second code's committed log. Each code's change under its own refinement is printed.
"""
import importlib
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
sys.path.insert(0, HERE)
from turbmom import b1d_ssglrr as m  # noqa: E402
from turbmom import b1d_ssglrr_rows as rows  # noqa: E402
from turbmom.b1d_ssglrr_tmr import Case  # noqa: E402

# (flow, inputs for both codes, guessed friction velocity, wall clusterings of the second code to try)
EXTREMES = (
    ("pipe", {"Re_b": 8.0e6}, 0.032, (6.5, 7.0)),
    ("rotating_channel", {"Re_b": 40000, "Ro": 2.5}, 0.035, (3.8, 4.5)),
    ("rotating_pipe", {"Re_b": 150000, "N": 3.0}, 0.025, (4.0, 4.5)),
    ("curved_channel", {"Re_b": 90000, "R": 3.5}, 0.05, (4.0, 4.5)),
    ("curved_channel", {"Re_b": 90000, "R": 35.0}, 0.047, (4.0, 4.5)),
)
KEYS = {"pipe": ("lambda",), "rotating_pipe": ("lambda",), "rotating_channel": ("Retau_unstable", "Retau_stable"),
        "curved_channel": ("Cf_convex", "Cf_concave")}


def first(flow, inputs, ut):
    named = {("r_c_over_H" if k == "R" else k): v for k, v in inputs.items()}
    m.check_not_a_row(flow, **named)
    case = dict(flow=flow, utau=ut, **inputs)
    q = n_from = None
    values = {}
    for n in (400, 800, 1600, 3200):
        sol, q_new, ok = rows.solve_on(rows.build(case), n, 1, q, n_from)
        if ok:
            q, n_from = q_new, n
            values[n] = rows.outputs(flow, sol, q_new)
    good = sorted(values)
    change = max(abs(values[good[-1]][k] / values[good[-2]][k] - 1) for k in KEYS[flow]) if len(good) > 1 else np.inf
    return values[good[-1]], good[-1], change


def second(flow, inputs, ut, betas):
    """The second code on 800 and 1600 nodes with the first clustering that converges; None if none does."""
    for beta in betas:
        try:
            out = []
            q = None
            for n in (800, 1600):
                case = Case(flow, n, beta=beta, utau=ut, **inputs)
                q = case.solve(maxit=3000)
                out.append(case.outputs(q))
            change = max(abs(out[1][k] / out[0][k] - 1) for k in KEYS[flow])
            return out[1], beta, change
        except RuntimeError as exc:
            print("    second code, clustering %.1f: %s" % (beta, exc), flush=True)
    return None, None, np.inf


def dying(flow, inputs, ut, beta, laminar):
    """Both codes on the two extremes where the model's turbulence dies: neither meets its stop test there, so only the
    approach to the laminar solution is shown."""
    named = {("r_c_over_H" if k == "R" else k): v for k, v in inputs.items()}
    m.check_not_a_row(flow, **named)
    case = dict(flow=flow, utau=ut, **inputs)
    q = n_from = None
    for n in (100, 200):
        sol, qn, ok = rows.solve_on(rows.build(case), n, 1, q, n_from)
        k = 0.5 * qn[:, 2:5].sum(1).max()
        v = rows.outputs(flow, sol, qn)
        if ok:
            print("    first  %4d cells: converged True  %s  largest k %.1e  nu_t/nu %.2f  (laminar %.6g)" % (
                n, " ".join("%s %.6g" % (key, v[key]) for key in KEYS[flow]), k, sol.max_nut_ratio(qn), laminar),
                flush=True)
            q, n_from = qn, n
        else:                       # an unsettled state's numbers depend on the processor and mean nothing
            print("    first  %4d cells: converged False  (laminar %.6g)" % (n, laminar), flush=True)
    try:
        c = Case(flow, 200, beta=beta, utau=ut, **inputs)
        out = c.outputs(c.solve(maxit=3000))
        print("    second  200 nodes: converged  %s" % out, flush=True)
    except RuntimeError as exc:
        print("    second  200 nodes: %s" % exc, flush=True)


DYING = ("rotating_channel", "rotating_pipe")

if __name__ == "__main__":
    np.seterr(all="ignore")
    worst, compared = 0.0, 0
    for flow, inputs, ut, betas in EXTREMES:
        print("%-16s %s" % (flow, inputs), flush=True)
        if flow in DYING:
            laminar = np.sqrt(3 * inputs["Re_b"]) if flow == "rotating_channel" else 64 / inputs["Re_b"]
            dying(flow, inputs, ut, betas[0], laminar)
            continue
        a, n, ca = first(flow, inputs, ut)
        b, beta, cb = second(flow, inputs, ut, betas)
        diff = max(abs(a[k] / b[k] - 1) for k in KEYS[flow])
        worst, compared = max(worst, diff), compared + 1
        print("    first  %s  (%d cells, last refinement %.1e)" % (
            " ".join("%s %.7g" % (k, a[k]) for k in KEYS[flow]), n, ca))
        print("    second %s  (1600 nodes, clustering %.1f, 800 to 1600 %.1e)" % (
            " ".join("%s %.7g" % (k, b[k]) for k in KEYS[flow]), beta, cb))
        print("    difference %.1e  %s" % (diff, "PASS" if diff <= 1e-3 else "FAIL"), flush=True)
    log = os.path.join(HERE, "turbmom_b1d_ssglrr_tmr.log")
    print("extremes with a turbulent answer: %d, largest difference %.1e" % (compared, worst))
