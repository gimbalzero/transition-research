"""Made-up data: how much do the rotation measures of homogeneous turbulence move along each 95% interval of T-ID?
Preparation for the ruling on when an open constant counts (reports/turbmom_ops/b1d/v2_tid.md). No measured value read, no limit set."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from turbmom_v2_tid_common import GAP, LRR, MEASURES, NAMES, SSG, along, rate, rotation, shear_stress
from turbmom_v2_tid_madeup import MID, make, scaled


def one(job):
    law, f, seed = job
    pb = scaled(make(law, seed, f), f)
    _, _, iv = pb.intervals()
    return along(pb), iv[:, 1] - iv[:, 0], np.ptp([rotation(q) for q in pb.kept], 0)


if __name__ == "__main__":
    worst = 0
    for p in (SSG, LRR, MID):                          # the algebra against the stress equations marched to a steady state
        for R in (-.5, 0.):
            for pe in (1.56, 1.):
                b, g = np.array([0, 0, -.05]), np.append(p, 0)
                for _ in range(6000):
                    k = rate(b, -2 * b[2] / pe, g, R)
                    b = b + .02 * rate(b + .01 * k, -2 * (b + .01 * k)[2] / pe, g, R)
                worst = max(worst, abs(-b[2] - shear_stress(p, R, pe)))
    print(f"b12 by algebra against marching, 12 states: largest difference {worst:.1e}\n")
    print("Values: " + "; ".join(MEASURES))
    for n, p in (("SSG", SSG), ("LRR", LRR), ("between", MID)):
        print(f"   {n:8s}" + " ".join("%6.2f" % v for v in rotation(p)))
    print("   |SSG-LRR|" + " ".join("%5.2f " % v for v in abs(rotation(SSG) - rotation(LRR))))
    n = 6
    cases = [(a, p, f) for a, p in (("SSG", SSG), ("LRR", LRR), ("between", MID)) for f in (1., 2.)]
    with ProcessPoolExecutor(4) as ex:
        res = list(ex.map(one, [(p, f, 100 + s) for _, p, f in cases for s in range(n)]))
    print(f"\nChange along each interval, others refitted; median of {n} made-up sets, same order. * : interval at least as wide as LRR to SSG")
    for i, (a, _, f) in enumerate(cases):
        r = res[i * n:i * n + n]
        m, w = np.median([q[0] for q in r], 0), np.median([q[1] for q in r], 0)
        print(f"   true law {a}, errors x {f:.0f}")
        for j, c in enumerate(NAMES):
            print(f"      {c:4s}{'*' if j and w[j] >= GAP[j] else ' '}" + " ".join("%6.2f" % v for v in m[j]))
        print("      all   " + " ".join("%6.2f" % v for v in np.median([q[2] for q in r], 0)))
