"""Screen S-RSM, axially rotating pipe. Run:  python validation/turbmom_b1d_rsm_screen_pipe.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm_screen as S  # noqa: E402

if __name__ == "__main__":
    table = []
    for p in S.rotating_pipe_points():
        print("\nrotating pipe  Re_b %.0f  %s" % (p["Re_b"], p["name"]), flush=True)
        status, fine, two, _ = S.run_point("pipe", S.rotating_pipe_case, p)
        print("  status: %s" % status, flush=True)
        ex = None
        if p["N"] > 0:
            s, q = fine["s"], fine["q"]
            ex = S.fit_exponent(s.yc, q[:, 0] + p["N"] * s.yc)
        table.append((p, status, fine, two, ex))
    base, base_status = table[0][2]["fr"]["wall"], table[0][1]
    print("\nlambda, relative to N = 0 (model's own; simulation over lambda_0 of the paper, column 17)")
    print("%-6s %11s %11s %8s %8s %8s %8s %-12s %5s" % ("point", "lambda mod", "lambda sim", "abs err", "rel mod",
                                                        "rel sim", "error", "status", "n"))
    lam0 = table[0][0]["lam0_table"]
    lam0_file = table[0][0]["lam_dns"]
    for p, status, fine, two, ex in table:
        v, d = fine["fr"]["wall"], p["lam_dns"]
        rm, rd = v / base, (d / lam0)
        rel = "%+7.1f%%" % (100 * (rm / rd - 1))
        print("%-6s %11.6f %11.6f %+7.1f%% %8.4f %8.4f %8s %-12s %5d"
              % (p["name"], v, d, 100 * (v / d - 1), rm, rd, rel if p["N"] > 0 else "-", status, fine["n"]))
        if status != "ok":
            print("%-6s %11.6f  (second start)" % ("", two["fr"]["wall"]))
    if base_status != "ok":
        print("the model's N = 0 reference is %s" % base_status)
    print("\nsame, with the simulation's N = 0 taken from its own file (lambda %.4e, column 12):" % lam0_file)
    for p, status, fine, two, ex in table[1:]:
        print("  %-6s error %+6.1f%%" % (p["name"], 100 * (fine["fr"]["wall"] / base / (p["lam_dns"] / lam0_file) - 1)))
    print("\nexponent of the swirl profile over r/R 0.3-0.7")
    print("  %-6s %8s %10s" % ("point", "model", "simulation"))
    for p, status, fine, two, ex in table[1:]:
        print("  %-6s %8.3f %10.3f" % (p["name"], ex, S.pipe_exponent_dns(p["N"])))
