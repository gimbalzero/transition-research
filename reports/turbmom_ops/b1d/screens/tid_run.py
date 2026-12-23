"""T-ID (stage 1) and T-ROT (stage 2) on real data: reports/turbmom_ops/b1d/v2_tid.md. Closed without --gate <judge report>.
Output goes to screens/tid_stage1.txt and tid_stage2.txt, committed unedited."""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "validation"))
import numpy as np
from turbmom_v2_tid_common import DT, LRR, ROT, SSG, Problem, beside, brethouwer, report, rotation_rule, shear_sources

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--gate", help="path of the judge report that allows this run")
    a.add_argument("--stage", type=int, choices=(1, 2))
    a = a.parse_args()
    if not (a.gate and a.stage and os.path.exists(a.gate)):
        raise SystemExit("closed: needs --stage and --gate <judge report that allows the run>")
    S = shear_sources()
    pb = Problem(S)
    c0, p0, iv, v = report("T-ID, whole list", pb)
    print("T-ID outcome:", v[0], *v[1])
    if a.stage == 1:
        report("beside, papers differ by a fixed offset only", Problem(S, wander=0.))
        report("beside, shear numbers below 10 only", Problem([s for s in S if not ("x" in s and 1 / s["x"].min() > 10)]))
        report("beside, without the log layer", Problem([s for s in S if s["name"] != "log layer"]))
        report("beside, time step halved", Problem(S, dt=DT / 2))
        report("beside, quadratic slow term free", Problem(S, extra=True))
    elif v[0] != "OPEN":
        raise SystemExit("T-ID left no named constant open: T-ROT may not be run")
    else:
        for w in ("mid", "low", "high"):
            both = Problem(S + brethouwer(ROT, w))
            c, p, bad = rotation_rule(pb, both, c0)
            print(f"T-ROT, S k/eps {w}: {'one set fits' if not bad else 'NO SINGLE SET FITS: ' + '; '.join(bad)}; constants {np.round(p, 3)}")
            if w == "mid":
                report("   intervals", both)
                for n, q in (("this set", p), ("published SSG, linear part", SSG), ("published LRR", LRR)):
                    print(f"   {n}: " + ", ".join(f"{k} {v:.3f}" for k, v in beside(q).items()))
