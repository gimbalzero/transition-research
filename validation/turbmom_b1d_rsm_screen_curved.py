"""Screen S-RSM, curved channel. Run:  python validation/turbmom_b1d_rsm_screen_curved.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm_screen as S  # noqa: E402

if __name__ == "__main__":
    table = []
    for p in S.curved_points():
        print("\ncurved channel  Re_b %.0f  %s" % (p["Re_b"], p["name"]), flush=True)
        status, fine, two, _ = S.run_point("curved", S.curved_case, p, "gap")
        print("  status: %s" % status, flush=True)
        print("  area-weighted bulk velocity instead of the gap mean (n 400, first start):", flush=True)
        area = S.one_solve("curved", S.curved_case, p, 400, 1.0, 1e-9, "area")
        print("    %s  %s" % ("  ".join("%s %.6e" % kv for kv in area["fr"].items()),
                              "converged" if area["ok"] else "NOT CONVERGED"), flush=True)
        table.append((p, status, fine, two, area))
    print("\nC_f by wall")
    print("%-11s %-8s %12s %12s %9s %-12s %5s %14s" % ("point", "wall", "model", "simulation", "error", "status", "n",
                                                       "area-mean err"))
    for p, status, fine, two, area in table:
        for wall in ("convex", "concave"):
            v, d = fine["fr"][wall], p["dns"][wall]
            print("%-11s %-8s %12.6e %12.6e %+8.1f%% %-12s %5d %+13.1f%%"
                  % (p["name"], wall, v, d, 100 * (v / d - 1), status, fine["n"], 100 * (area["fr"][wall] / d - 1)))
            if status != "ok":
                print("%-11s %-8s %12.6e  (second start)" % ("", "", two["fr"][wall]))
