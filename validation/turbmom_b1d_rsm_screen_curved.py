"""Screen S-RSM, curved channel. Run:  python validation/turbmom_b1d_rsm_screen_curved.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm_screen as S  # noqa: E402

if __name__ == "__main__":
    table = []
    for p in S.curved_points():
        res = {}
        for weight in ("area", "gap"):
            print("\ncurved channel  Re_b %.0f  %s  bulk velocity: %s mean" % (p["Re_b"], p["name"], weight),
                  flush=True)
            res[weight] = S.run_point("curved", S.curved_case, p, weight)
            print("  status: %s" % res[weight][0], flush=True)
        table.append((p, res))
    print("\nC_f by wall (primary: area-weighted bulk velocity; gap mean beside)")
    print("%-11s %-8s %12s %12s %9s %-12s %5s %12s %-12s" % ("point", "wall", "model", "simulation", "error", "status",
                                                            "n", "gap: error", "gap: status"))
    for p, res in table:
        status, fine, two = res["area"]
        for wall in ("convex", "concave"):
            d, gap = p["dns"][wall], res["gap"][1]
            err = lambda r: "%+.1f%%" % (100 * (r["fr"][wall] / d - 1)) if r["ok"] else "-"
            print("%-11s %-8s %s %12.6e %9s %-12s %5s %12s %-12s"
                  % (p["name"], wall, S.cell(fine, wall), d, err(fine), status, fine["n"] if fine["ok"] else "-", err(gap),
                     res["gap"][0]))
            if status != "ok":
                print("%-11s %-8s %s  (second start)" % ("", "", S.cell(two, wall)))
