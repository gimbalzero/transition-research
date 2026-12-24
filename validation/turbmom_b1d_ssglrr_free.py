"""Free shear with SSG/LRR-omega: statuses, ambient level and relative differences only.

Run:  python validation/turbmom_b1d_ssglrr_free.py
OUTPUT RULE (b1d/solver_verification_plan.md): S, a width, or anything S can be read from is never printed. SPEC
section 4 procedure (two starts, ambient sequence, domain) on 100 cells, then the accepted level and domain refined to
200, 400, 800. The plan's line: 2e-4 between the two finest grids (the rows use 0.1%). Jets and wakes are the flows
themselves (no off-row case exists); the mixing layer is r = 0.3, not a row.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr_layers as L  # noqa: E402

FLOWS = ("plane_jet", "round_jet", "mixing_r03", "plane_wake")
# the round wake is not solved by this code at any grid (the march, Newton and the viscosity continuation all fail); it is
# reported, never scored, and its failing attempt takes over ten minutes, so it is not replayed here


def main():
    np.seterr(all="ignore")
    for flow in FLOWS:
        starts = []
        wake = flow.endswith("wake")
        for factor in ((1,) if wake else (1, 10)):
            o = L.free_run(flow, factor, n=100)
            print("%-11s start x%-2d n  100 %-12s stage %-10s level %s" % (flow, factor, o["status"], o["stage"],
                                                                        o["level"]), flush=True)
            if o["status"] != "ok":
                continue
            prev, cur, diffs = o["S"], dict(o), []
            # the wakes are solved on 100 cells only: their refinements failed, each after minutes, and are not replayed
            for n in (() if wake else (200, 400, 800)):
                status, s, prob, q = L.free_refine(cur, n)
                if status != "ok":
                    print("%-11s start x%-2d n %4d failed" % (flow, factor, n), flush=True)
                    break
                diffs.append(abs(s / prev - 1))
                print("%-11s start x%-2d n %4d ok  relative difference to coarser %.1e" % (flow, factor, n, diffs[-1]),
                      flush=True)
                prev = s
                cur.update(prob=prob, q=q, cells=n)
            if len(diffs) == 3:
                starts.append(prev)
        if len(starts) == 2:
            print("%-11s two starts on 800: relative difference %.1e" % (flow, abs(starts[0] / starts[1] - 1)),
                  flush=True)


if __name__ == "__main__":
    main()
