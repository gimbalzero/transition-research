"""SSG/LRR-omega free shear, off the rows: the order of S under grid refinement and where the fields change.

Run:  python validation/turbmom_b1d_ssglrr_free_grid.py [FLOW]   (no argument: mixing_r03 to 12800 cells, as in the .log)      (mixing_r03; or a jet or wake, altered model)
The accepted ambient level and domain of the 100-cell procedure, first start, then 200 to 25600 (NMAX) cells with the march of
b1d_ssglrr_free.py. S, widths and anything they can be read from are not printed: relative changes, observed orders,
the place of the largest change of f and of k as a fraction of the distance of the layer's 1 % edge, and the smallest
omega and normal stress of each state.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr_free as F  # noqa: E402


def main(flow):
    np.seterr(all="ignore")
    altered = flow in F.ALTERED_ONLY
    print("%s, %s model, first start" % (flow, "altered" if altered else "published"), flush=True)
    o = F.run(flow, 1, n=100, altered=altered)
    if o["status"] != "ok":
        print("the 100-cell procedure ends %s at %s" % (o["status"], o["stage"]))
        return
    cur, prev_s, prev, last = dict(o), o["S"], (o["prob"], o["q"]), None
    for n in (200, 400, 800, 1600, 3200, 6400, 12800, 25600):
        if n > int(os.environ.get("NMAX", 12800)):
            break
        status, s, prob, q = F.refine(cur, n)
        if status != "ok":
            print("n %5d %s" % (n, status), flush=True)
            break
        change, prev_s = abs(s / prev_s - 1), s
        order = np.log2(last / change) if last else float("nan")
        last = change
        old, q0 = prev
        k0 = 0.5 * q0[:, 2:5].sum(1)
        k1 = np.interp(old.xc, prob.xc, 0.5 * q[:, 2:5].sum(1))
        f1 = np.interp(old.xc, prob.xc, q[:, 0])
        edge = prob.one_percent(q)
        where = [abs(old.xc[np.argmax(np.abs(d))]) / edge for d in (f1 - q0[:, 0], k1 - k0)]
        size = [np.abs(f1 - q0[:, 0]).max() / np.ptp(q[:, 0]), np.abs(k1 - k0).max() / (0.5 * q[:, 2:5].sum(1)).max()]
        low = min(q[:, j].min() for j in (2, 3, 4, 6))
        print("n %5d ok  change of S %.1e  order %4.2f | largest change of f %.1e at %.2f of the edge, of k %.1e at "
              "%.2f | smallest omega or normal stress %.1e" % (n, change, order, size[0], where[0], size[1], where[1],
                                                                low), flush=True)
        cur.update(prob=prob, q=q, cells=n)
        prev = (prob, q)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mixing_r03")
