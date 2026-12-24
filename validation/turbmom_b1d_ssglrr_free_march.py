"""SSG/LRR-omega free shear, the cases outside frozen_inputs.json: SPEC section 4's procedure with the transport march.

Run:  python validation/turbmom_b1d_ssglrr_free_march.py
OUTPUT RULE (b1d/solver_verification_plan.md): S, a width, or anything S can be read from is never printed. Two starts;
level 0, ambient sequence and domain on 100 cells; then the accepted level and domain on 200, 400, ... cells until the
change is below 2e-4 (at most 3200), and once more with the tolerance tightened tenfold.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr_free as F  # noqa: E402


def main():
    np.seterr(all="ignore")
    for flow in F.OFF_ROWS:
        final = []
        for factor in (1, 10):
            o = F.run(flow, factor, n=100)
            print("%-11s start x%-2d n  100 %-12s stage %-10s level %s" % (flow, factor, o["status"], o["stage"],
                                                                        o["level"]), flush=True)
            if o["status"] != "ok":
                continue
            prev, cur, settled = o["S"], dict(o), False
            for n in (200, 400, 800, 1600, 3200):
                status, s, prob, q = F.refine(cur, n)
                if status != "ok":
                    print("%-11s start x%-2d n %4d failed" % (flow, factor, n), flush=True)
                    break
                diff, prev = abs(s / prev - 1), s
                cur.update(prob=prob, q=q, cells=n)
                print("%-11s start x%-2d n %4d ok  relative difference to coarser %.1e" % (flow, factor, n, diff),
                      flush=True)
                if diff < 2e-4:
                    settled = True
                    break
            if not settled:
                res = np.abs(cur["prob"].residual(cur["q"])).max(axis=0)
                print("%-11s start x%-2d not settled on %d cells; largest node residual by equation %s" % (
                    flow, factor, cur["cells"], " ".join("%.0e" % v for v in res)), flush=True)
                final.append((cur["cells"], prev))
                continue
            status, s, prob, q = F.refine(cur, cur["cells"], tol=1e-10)
            res = np.abs(cur["prob"].residual(cur["q"])).max(axis=0)
            print("%-11s start x%-2d tolerance / 10: %s, change %.1e; largest node residual by equation %s" % (
                flow, factor, status, abs(s / prev - 1) if s else float("nan"),
                " ".join("%.0e" % v for v in res)), flush=True)
            final.append((cur["cells"], prev))
        if len(final) == 2:
            print("%-11s two starts (%d and %d cells): relative difference %.1e" % (
                flow, final[0][0], final[1][0], abs(final[0][1] / final[1][1] - 1)), flush=True)


if __name__ == "__main__":
    main()
