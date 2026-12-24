"""Fine-grid wall limit of the SSG/LRR-omega channel at Yin's three Reynolds numbers: first code against second codes.

Run:  python validation/turbmom_b1d_ssglrr_compare.py
None of the three is a benchmark row. Also the six verification cases, first code against the codes' committed logs.
Pass line: 0.1% (SPEC section 8).
"""
import importlib
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
sys.path.insert(0, HERE)
from turbmom import b1d_ssglrr as m  # noqa: E402
from turbmom import b1d_ssglrr_second as second  # noqa: E402

six = importlib.import_module("turbmom_b1d_ssglrr_six")
RE = (178.1, 392.2, 587.2)


def first_channel(re_tau):
    m.check_not_a_row("channel", Re_tau=re_tau)
    n, sol, q, info, _ = m.grid_sequence(m.channel(re_tau), 1, (200, 400, 800, 1600))[-1]
    assert info["converged"]
    return 2 / sol.bulk(q)**2


def second_channel(re_tau):
    case = second.make_case("channel", {"Re_tau": re_tau, "utau": 1.0})
    prob = second.Problem(case, second.Mesh(case, 20, 4))
    x, ok, _, _ = second.solve(prob, second.start_state(prob, 1.0), dt0=0.05)
    assert ok
    for nel in (40, 80):
        fine = second.Problem(case, second.Mesh(case, nel, 4))
        x, ok, _, _ = second.solve(fine, second.transfer(prob, x, fine), dt0=1.0)
        assert ok
        prob = fine
    return 2 / second.outputs(prob, x)[0]["Ub_plus"]**2


def extrapolated():
    """{flow: {name: value}} from the second code written from the TMR text (its committed log)."""
    with open(os.path.join(HERE, "turbmom_b1d_ssglrr_tmr.log")) as fh:
        text = fh.read()
    out = {}
    for block in text.split("\n== ")[1:]:
        flow = block.split(":")[0]
        for line in block.splitlines():
            if line.strip().startswith("extrapolated"):
                out[flow] = {k: float(v) for k, v in re.findall(r"(Cf_convex|Cf_concave|Retau_unstable|Retau_stable|"
                                                                r"Ub_plus|lambda|Cf) ([0-9.eE+-]+)", line)}
    return out


def converged_values(log):
    """{flow: [values]} from the 'Converged values' block of the second code's log."""
    with open(os.path.join(HERE, log)) as fh:
        block = fh.read().split("Converged values")[1]
    out = {}
    for line in block.splitlines():
        found = re.findall(r"=([0-9.eE+-]+)", line)
        if found:
            out[line.split()[0]] = [float(v) for v in found]
    return out


if __name__ == "__main__":
    np.seterr(all="ignore")
    worst = 0.0
    for re_tau in RE:
        a, b = first_channel(re_tau), second_channel(re_tau)
        worst = max(worst, abs(a / b - 1))
        print("channel Re_tau %6.1f  C_f x1e3 first %.5f  second %.5f  difference %.1e" % (
            re_tau, 1e3 * a, 1e3 * b, abs(a / b - 1)))
    other = converged_values("turbmom_b1d_ssglrr_second.log")
    for name, vals in other.items():
        n, sol, q, info, _ = m.grid_sequence(six.build(name), 1, (200, 400, 800, 1600))[-1]
        mine = m.output(sol, q, name)
        d = max(abs(a / b - 1) for a, b in zip(mine, vals))
        worst = max(worst, d)
        print("%-16s first %s  second %s  difference %.1e" % (
            name, " ".join("%.7g" % v for v in mine), " ".join("%.7g" % v for v in vals), d))
    print("against the second code written from the TMR text (extrapolated values)")
    keys = {"channel": ("Ub_plus",), "pipe": ("lambda",), "couette": ("Cf",), "rotating_pipe": ("lambda",),
            "rotating_channel": ("Retau_unstable", "Retau_stable"), "curved_channel": ("Cf_convex", "Cf_concave")}
    theirs = extrapolated()
    for name, want in keys.items():
        n, sol, q, info, _ = m.grid_sequence(six.build(name), 1, (200, 400, 800, 1600))[-1]
        mine = m.output(sol, q, name)
        d = max(abs(a / theirs[name][k] - 1) for a, k in zip(mine, want))
        worst = max(worst, d)
        print("%-16s first %s  TMR code %s  difference %.1e" % (
            name, " ".join("%.7g" % v for v in mine), " ".join("%.7g" % theirs[name][k] for k in want), d))
    print("largest difference %.1e: %s" % (worst, "PASS" if worst <= 1e-3 else "FAIL"))
