"""Screen S-RSM, plane Couette flow. Run:  python validation/turbmom_b1d_rsm_screen_couette.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm_screen as S  # noqa: E402

if __name__ == "__main__":
    p = S.couette_points()[0]
    print("plane Couette  %s; simulation end points (Re_tau, C_f): %s"
          % (p["name"], ", ".join("%.2f %.6f" % e for e in p["ends"])))
    status, fine, two, _ = S.run_point("couette", S.couette_case, p)
    print("  status: %s" % status)
    print("\nC_f by wall")
    print("%-11s %-6s %12s %12s %9s %-12s %5s" % ("point", "wall", "model", "simulation", "error", "status", "n"))
    for wall in ("lower", "upper"):
        v, d = fine["fr"][wall], p["dns"][wall]
        print("%-11s %-6s %12.6e %12.6e %+8.1f%% %-12s %5d" % (p["name"], wall, v, d, 100 * (v / d - 1), status, fine["n"]))
        if status != "ok":
            print("%-11s %-6s %12.6e  (second start)" % ("", "", two["fr"][wall]))
