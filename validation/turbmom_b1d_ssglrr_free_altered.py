"""SSG/LRR-omega free shear, the ALTERED model (b1d/rsm_free_altered.md) on the jets and wakes: SPEC section 4's
procedure with the transport march, both starts. Its numbers say nothing about a row.

Run:  python validation/turbmom_b1d_ssglrr_free_altered.py
S, widths and anything they can be read from are never printed. Level 0, ambient sequence and domain on 100 cells, then
200, 400, ... 3200 cells; printed: statuses, relative changes, the two starts' difference and the smallest omega or
normal stress.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr_free as F  # noqa: E402


def main():
    np.seterr(all="ignore")
    for flow in F.ALTERED_ONLY:
        final = []
        for factor in (1, 10):
            o = F.run(flow, factor, n=100, altered=True)
            print("%-11s start x%-2d n  100 %-12s stage %-10s level %s" % (flow, factor, o["status"], o["stage"],
                                                                        o["level"]), flush=True)
            if o["status"] != "ok":
                continue
            prev, cur = o["S"], dict(o)
            for n in (200, 400, 800, 1600, 3200):
                status, s, prob, q = F.refine(cur, n)
                if status != "ok":
                    print("%-11s start x%-2d n %4d failed" % (flow, factor, n), flush=True)
                    break
                diff, prev = abs(s / prev - 1), s
                cur.update(prob=prob, q=q, cells=n)
                print("%-11s start x%-2d n %4d ok  relative difference to coarser %.1e  smallest omega or normal "
                      "stress %.1e" % (flow, factor, n, diff, min(q[:, j].min() for j in (2, 3, 4, 6))), flush=True)
            else:
                res = np.abs(cur["prob"].residual(cur["q"])).max()
                print("%-11s start x%-2d largest node residual on 3200 cells %.0e" % (flow, factor, res), flush=True)
                final.append(prev)
        if len(final) == 2:
            print("%-11s two starts on 3200 cells: relative difference %.1e" % (
                flow, abs(final[0] / final[1] - 1)), flush=True)


if __name__ == "__main__":
    main()
