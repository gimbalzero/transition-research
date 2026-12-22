"""Screen S-RSM, axially rotating pipe. Run:  python validation/turbmom_b1d_rsm_screen_pipe.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm_screen as S  # noqa: E402

if __name__ == "__main__":
    table = []
    for p in S.rotating_pipe_points():
        print("\nrotating pipe  Re_b %.0f  %s" % (p["Re_b"], p["name"]), flush=True)
        status, fine, two = S.run_point("pipe", S.rotating_pipe_case, p)
        print("  status: %s" % status, flush=True)
        ex = None
        if p["N"] > 0 and fine["ok"]:
            s, q = fine["s"], fine["q"]
            ex = S.fit_exponent(s.yc, q[:, 0] + p["N"] * s.yc)
        table.append((p, status, fine, two, ex))
    assert table[0][1] == "ok"
    base = table[0][2]["fr"]["wall"]
    lam0, lam0_file = table[0][0]["lam0_table"], table[0][0]["lam_dns"]
    print("\nlambda, relative to N = 0 (model's own; simulation over lambda_0 of the paper, column 17)")
    print("%-6s %11s %11s %8s %8s %8s %8s %-12s %5s" % ("point", "lambda mod", "lambda sim", "abs err", "rel mod",
                                                        "rel sim", "error", "status", "n"))
    for p, status, fine, two, ex in table:
        d = p["lam_dns"]
        rd = d / lam0
        if not fine["ok"]:
            print("%-6s %11s %11.6f %8s %8s %8.4f %8s %-12s %5s" % (p["name"], "-", d, "-", "-", rd, "-", status, "-"))
            continue
        v = fine["fr"]["wall"]
        rm = v / base
        rel = "%+7.1f%%" % (100 * (rm / rd - 1)) if p["N"] > 0 else "-"
        print("%-6s %11.6f %11.6f %+7.1f%% %8.4f %8.4f %8s %-12s %5d"
              % (p["name"], v, d, 100 * (v / d - 1), rm, rd, rel, status, fine["n"]))
        if status != "ok" and two["ok"]:
            print("%-6s %11.6f  (second start)" % ("", two["fr"]["wall"]))
    print("\nsame, with the simulation's N = 0 taken from its own file (lambda %.4e, column 12):" % lam0_file)
    for p, status, fine, two, ex in table[1:]:
        err = "%+6.1f%%" % (100 * (fine["fr"]["wall"] / base / (p["lam_dns"] / lam0_file) - 1)) if fine["ok"] else "-"
        print("  %-6s error %s" % (p["name"], err))
    print("\nexponent of the swirl profile over r/R 0.3-0.7")
    print("  %-6s %8s %10s" % ("point", "model", "simulation"))
    for p, status, fine, two, ex in table[1:]:
        print("  %-6s %8s %10.3f" % (p["name"], "-" if ex is None else "%.3f" % ex, S.pipe_exponent_dns(p["N"])))
