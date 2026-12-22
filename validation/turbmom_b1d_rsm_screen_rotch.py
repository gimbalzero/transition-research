"""Screen S-RSM, spanwise-rotating channel. Run:  python validation/turbmom_b1d_rsm_screen_rotch.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm_screen as S  # noqa: E402

if __name__ == "__main__":
    table = []
    for p in S.rotating_channel_points():
        print("\nrotating channel  Re_b %.0f  %s" % (p["Re_b"], p["name"]), flush=True)
        status, fine, two, _ = S.run_point("rotch", S.rotating_channel_case, p)
        table.append((p, status, fine, two))
        print("  status: %s" % status, flush=True)
    print("\nfriction u_tau^2/U_b^2 by wall (U_tau/U_b from the model in brackets)")
    print("%-8s %-9s %12s %12s %9s %-12s %5s" % ("point", "wall", "model", "simulation", "error", "status", "n"))
    for p, status, fine, two in table:
        for wall in ("unstable", "stable"):
            v, d = fine["fr"][wall], p["dns"][wall]
            print("%-8s %-9s %12.6e %12.6e %+8.1f%% %-12s %5d" % (p["name"], wall, v, d, 100 * (v / d - 1), status,
                                                               fine["n"]))
            if status != "ok":
                print("%-8s %-9s %12.6e  (second start)" % ("", "", two["fr"][wall]))
