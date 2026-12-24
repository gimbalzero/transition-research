"""Made-up data: how often does the gate's slow-run check (reports/turbmom_ops/b1d/v2_tid.md, section 4) tell two laws from one? Best fits only."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from turbmom_v2_tid_common import ADEQUATE, LRR, PENALTY, SSG, Problem
from turbmom_v2_tid_madeup import make


def one(job):
    law, fast, seed = job
    src, out = make(law, seed, fast=fast), []
    for power in (1, 2):
        pb = Problem(src, trend=power)
        c, p = pb.best()
        s = pb.slow()
        out += [c / pb.dof, s.misfit(p) - s.best()[0]]
    return out


if __name__ == "__main__":
    n = 40
    jobs = [("one law, SSG", SSG, None), ("one law, LRR", LRR, None), ("LRR, fast SSG", LRR, SSG), ("SSG, fast LRR", SSG, LRR)]
    with ProcessPoolExecutor(4) as ex:
        res = np.array(list(ex.map(one, [(a, b, 1000 + s) for _, a, b in jobs for s in range(n)], chunksize=5))).reshape(len(jobs), n, 4)
    print(f"{n} sets each, errors as on the page. Penalty limit {PENALTY}, chi2/dof limit {ADEQUATE}. MISFIT with 1/Re, with 1/Re^2")
    for (name, *_), a in zip(jobs, res):
        m = [(a[:, 2 * i] > ADEQUATE) | (a[:, 2 * i + 1] > PENALTY) for i in (0, 1)]
        print(f"   {name:14s} penalty (1/Re) {a[:,1].min():4.1f} to {a[:,1].max():4.1f}, median {np.median(a[:,1]):4.1f};  (1/Re^2) {a[:,3].min():4.1f} to {a[:,3].max():4.1f};  "
              f"MISFIT in both {(m[0]&m[1]).sum()}, in one {(m[0]^m[1]).sum()}, in neither {(~m[0]&~m[1]).sum()}")
