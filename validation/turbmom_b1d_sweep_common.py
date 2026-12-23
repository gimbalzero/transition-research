"""The off-row sweep of the B1D 1-D solver against the second code (reports/turbmom_ops/b1d/solver_sweep_plan.md).
Shared by the turbmom_b1d_sweep_<group>.py scripts.  Correction of 2026-12-22: rough_pipe case 2 is the benchmark row
rough_pipe.lambda.rk15.logRe6.006; no other case is a row.  Only states and code differences are printed."""
import contextlib
import ctypes
import json
import os
import sys

import numpy as np
from numpy.polynomial import legendre as leg

from turbmom_b1d_solver_common import ROOT, both_starts, solver_tag
from turbmom import b1d_second as second

CASES = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_sweep_cases.json").read_text())["flows"]
TOL = 1e-3                                       # the plan: every output of a solve within 0.1 %


def second_solves(case, model):
    """{solve: (values {quantity: v}, largest mu_t/mu, settled)} from the second code."""
    if case["flow"] != "rough_channel":
        r = second.solve(case, model)
        settled = bool(r.get("converged")) and r.get("change", 1.0) < 2e-4
        return {"main": (r, r.get("max_mut_ratio", 0.0), settled)}
    out = {}
    how = case.get("measure")
    for name, rough in (("smooth", False), ("rough", True)):
        res = second.refine(case, model, [20, 40, 80, 160], 5, 1e-7, False,
                            dict(inertial=False, const_mu=False, rough=rough))
        _, change, ok, mr, S, U, _ = res
        m = S.mesh
        if how == "centre":
            u = U[m.nn - 1]
        elif how == "bulk":
            u = np.sum(m.w * m.interp(U[: m.nn])[0])
        else:
            xq, wq = leg.leggauss(8)
            e = m.edges
            pts = np.concatenate([[0.2], e[(e > 0.2) & (e < 0.3)], [0.3]])
            u = sum(0.5 * (b - a) * np.dot(wq, m.eval(U[: m.nn], 0.5 * (a + b) + 0.5 * (b - a) * xq))
                    for a, b in zip(pts[:-1], pts[1:])) / 0.1
        out[name] = ({"dUplus": float(u)}, mr, bool(ok) and change < 2e-4)
    return out


def state_word(mr):
    return "laminar" if mr < 1 else "turbulent"


def start_mark(res, key=None):
    """"" unless a start of the second code's list settled on another value (more than 0.1 %) than the one used: then
    "@<factor used>[also@<factor>,...]" (no spaces: tools/b1d_adapter.py reads these lines).  Which start settles first
    is decided by rounding on some cases and is not printed (reports/turbmom_ops/b1d/second_code_starts.md)."""
    if not isinstance(res, dict) or not res.get("other_states"):
        return ""
    also = "".join(f"[also@{m:g}" + "".join(f",{k}={v:.6g}" for k, v in o.items() if key in (None, k)) + "]"
                   for m, o in res["other_states"])
    return f"@{res['start_mult']:g}{also}"


@contextlib.contextmanager
def quiet():
    """BLAS prints to the process's stdout when the second code factorises a non-finite matrix in an attempt that
    fails; those lines are not results and do not replay."""
    sys.stdout.flush()
    saved = os.dup(1)
    with open(os.devnull, "w") as null:
        os.dup2(null.fileno(), 1)
        try:
            yield
        finally:
            ctypes.CDLL(None).fflush(None)          # the C library's buffered BLAS messages go to the null device too
            os.dup2(saved, 1)
            os.close(saved)


def job(flow, index, model):
    """lines of the table for one case and model, and the counts."""
    np.seterr(all="ignore")
    case = CASES[flow][index]
    label = f"{flow:20s} {index:2d} {model:4s}"
    try:
        ref = second_solves(case, model)
    except Exception as exc:                                      # noqa: BLE001
        ref, why = None, type(exc).__name__
    try:
        states, _ = both_starts(case, model, limit=TOL)
    except Exception as exc:                                      # noqa: BLE001
        return [f"{label} first code raised {type(exc).__name__}: {exc} FAIL"], dict(FAIL=1)
    lines, count = [], dict(PASS=0, FAIL=0, NOREF=0)
    solves = ["smooth", "rough"] if case["flow"] == "rough_channel" else ["main"]
    for solve in solves:
        quantities = [q for (s, q) in states if s == solve]
        for start in (0, 1):
            got = [states[(solve, q)][start] for q in quantities]
            words = sorted({g[0] for g in got})
            mine = "/".join(words)
            if ref is None or not ref[solve][2]:
                other = "not settled" if ref is not None else f"raised {why}"
                tag, diff = "NOREF", ""
            else:
                values, mr, _ = ref[solve]
                other = state_word(mr) + start_mark(values)
                if mine != state_word(mr):
                    tag, diff = "FAIL", ""
                else:
                    d = max(abs(g[1] / values[q] - 1) if g[1] is not None else np.inf for g, q in zip(got, quantities))
                    tag, diff = ("PASS" if d <= TOL else "FAIL"), f"diff {d / TOL:7.2f}"
            count[tag] += 1
            reason = next((g[2] for g in got if g[2]), "")
            lines.append(f"{label} {solve:6s} start {start + 1}: first {mine:11s} second {other:11s} {diff} {tag}"
                         + (f"  [{reason[:90]}]" if tag != "PASS" and reason else ""))
    if case["flow"] == "rough_channel" and ref is not None and ref["smooth"][2] and ref["rough"][2]:
        want = ref["smooth"][0]["dUplus"] - ref["rough"][0]["dUplus"]
        for start in (0, 1):
            a, b = states[("smooth", "dUplus")][start], states[("rough", "dUplus")][start]
            if a[1] is None or b[1] is None:
                tag, diff = "FAIL", ""
            else:
                d = abs((a[1] - b[1]) / want - 1)
                tag, diff = ("PASS" if d <= TOL else "FAIL"), f"diff {d / TOL:7.2f}"
            count[tag] += 1
            lines.append(f"{label} dU     start {start + 1}: {diff} {tag}")
    for solve in solves:                                          # the plan: two starts that differ are listed
        for q in [q for (s, q) in states if s == solve]:
            a, b = states[(solve, q)]
            if a[1] is not None and b[1] is not None and abs(b[1] - a[1]) > TOL * abs(a[1]):
                lines.append(f"{label} {solve:6s} {q}: THE TWO STARTS DIFFER")
    return lines, count


def main(title, flows, indices=range(12)):
    print(f"B1D off-row sweep, {title}: per solve and start, first code against second code; diff in units of 0.1 %. "
          "Which start of its list the second code takes is decided by rounding on some cases and is not printed; when "
          "the first does not settle the others are run, and one settling more than 0.1 % from the value used is always "
          "printed, as @used[also@other] (reports/turbmom_ops/b1d/second_code_starts.md)" + solver_tag("b1d_second"))
    total = dict(PASS=0, FAIL=0, NOREF=0)
    for flow in flows:
        for index in indices:
            for model in ("sa", "kw", "sst"):
                with quiet():
                    lines, count = job(flow, index, model)
                for line in lines:
                    print(line, flush=True)
                for k, v in count.items():
                    total[k] += v
    print(f"solves passed {total['PASS']}, failed {total['FAIL']}, second code not settled {total['NOREF']}")
