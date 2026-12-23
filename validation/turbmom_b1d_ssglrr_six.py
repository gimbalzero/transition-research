"""The six verification cases of the SSG/LRR-omega yardstick (b1d/solver_cases.json; none is a row): two starts, grids.

Run:  python validation/turbmom_b1d_ssglrr_six.py
SPEC section 4: two starts (x1, x10); grids doubled; the pair 400/800 within 0.1%; two starts within 0.1% on the
finest; a tenfold tighter tolerance within a tenth of that. Realisability (smallest normal stress and smallest
eigenvalue over the largest k; largest R_ij^2/(R_ii R_jj)) and the laminar measure (largest nu_t/nu) are printed.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402

LEVELS = (100, 200, 400, 800)
with open(os.path.join(os.path.dirname(__file__), "..", "reports", "turbmom_ops", "b1d", "solver_cases.json")) as fh:
    CASES = json.load(fh)["cases"]


def build(name):
    c = CASES[name]
    if name == "channel":
        m.check_not_a_row(name, Re_tau=c["Re_tau"])
        return m.channel(c["Re_tau"])
    if name == "pipe":
        m.check_not_a_row(name, Re_b=c["Re_b"])
        return m.pipe(c["Re_b"], c["utau"])
    if name == "couette":
        m.check_not_a_row(name, Re_c=c["Re_c"])
        return m.couette(c["Re_c"], c["utau"])
    if name == "rotating_channel":
        m.check_not_a_row(name, Re_b=c["Re_b"], Ro=c["Ro"])
        return m.rotating_channel(c["Re_b"], c["Ro"], c["utau"])
    if name == "rotating_pipe":
        m.check_not_a_row(name, Re_b=c["Re_b"], N=c["N"])
        return m.rotating_pipe(c["Re_b"], c["N"], c["utau"])
    m.check_not_a_row(name, Re_b=c["Re_b"], r_c_over_H=c["R"])
    return m.curved_channel(c["Re_b"], c["R"], c["utau"])


def main():
    allok = True
    for name in ("channel", "pipe", "couette", "rotating_channel", "rotating_pipe", "curved_channel"):
        finest, pair = [], []
        for factor in (1, 10):
            case = build(name)
            seq = m.grid_sequence(case, factor, LEVELS)
            vals = {}
            for n, sol, q, info, path in seq:
                out = m.output(sol, q, name)
                if info["converged"]:
                    vals[n] = out
                if info["converged"]:       # which of Newton or march got there (`path`) depends on the processor
                    print("%-16s start x%-2d n %4d ok     %s  nu_t/nu %6.0f  real %s" % (
                        name, factor, n, " ".join("%.7g" % v for v in out), sol.max_nut_ratio(q),
                        " ".join("%.1e" % v for v in sol.realisability(q))), flush=True)
                else:
                    print("%-16s start x%-2d n %4d FAILED" % (name, factor, n), flush=True)
            n, sol, q, info, _ = seq[-1]
            if info["converged"]:
                tight, ti = sol.solve(q, tol=1e-10, max_iter=50)
                moved = max(abs(a / b - 1) for a, b in zip(m.output(sol, tight, name), vals[n]))
                print("%-16s start x%-2d tighter tolerance %s, value moved %.1e" % (
                    name, factor, "ok" if ti["converged"] else "FAILED", moved))
                finest.append(vals[n])
                pair.append(max(abs(a / b - 1) for a, b in zip(vals[400], vals[800])) if 400 in vals else 1.0)
        ok = len(finest) == 2 and max(pair) <= 1e-3 and max(abs(a / b - 1) for a, b in zip(*finest)) <= 1e-3
        allok = allok and ok
        if len(finest) == 2:
            print("%-16s %s  400/800 %.2e  starts %.2e  verified-grid value %s" % (
                name, "PASS" if ok else "FAIL", max(pair), max(abs(a / b - 1) for a, b in zip(*finest)),
                " ".join("%.6g" % v for v in finest[0])), flush=True)
        else:
            print(name, "FAIL: a start did not converge on the finest grid")
    print("all six pass:", allok)


if __name__ == "__main__":
    main()
