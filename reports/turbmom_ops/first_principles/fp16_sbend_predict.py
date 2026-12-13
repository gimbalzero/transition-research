"""fp16: prediction table for LOOP12 (LOOP12_FREEZE.md, bd58f1f): sheared turbulence through an S-bend, computed
before the stress file is opened. Owner sandbox, screen-grade. Writes fp16_sbend_table.json."""
import json
import os
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from fp15_curved_transient import Population

HERE = os.path.dirname(os.path.abspath(__file__))
SEGMENTS = [(0.85, 5.07, -0.05), (5.07, 9.30, 0.06), (9.30, 12.32, 0.0)]  # HOM28A.DAT, negative entrance


def run(G, dt, mirror):
    pop = Population("coupling", 0.45, 17, 34, dt)
    for _ in range(int(round(40.0 / dt))):
        pop.step(0.0)
    x, rows = 0.85, [[0.85] + [float(v) for v in pop.ratios()[0]]]
    for x0, x1, sc in SEGMENTS:
        sc = -sc if mirror else sc
        n = int(np.ceil((x1 - x0) * G * (1 - sc) / dt))
        saved = pop.dt
        pop.dt = (x1 - x0) * G * (1 - sc) / n
        for i in range(n):
            pop.step(-sc / (1 - sc))
            rows.append([x0 + (i + 1) * (x1 - x0) / n] + [float(v) for v in pop.ratios()[0]])
        pop.dt = saved
    return rows


if __name__ == "__main__":
    cfg = {"scored": (1.6, 0.05, False), "half_step": (1.6, 0.025, False), "G1.2": (1.2, 0.05, False),
           "G2.0": (2.0, 0.05, False), "mirrored": (1.6, 0.05, True)}
    with ProcessPoolExecutor(4) as ex:
        fut = {k: ex.submit(run, *v) for k, v in cfg.items()}
        out = {k: f.result() for k, f in fut.items()}
    json.dump(out, open(os.path.join(HERE, "fp16_sbend_table.json"), "w"))
    print("columns: s/h, uu/q2, vv/q2, ww/q2, -uv/q2")
    for k, rows in out.items():
        a = np.array(rows)
        print(k)
        for x in (0.85, 3.0, 5.07, 7.0, 9.30, 12.32):
            r = a[np.argmin(np.abs(a[:, 0] - x))]
            print("   " + " ".join(f"{v:.3f}" for v in r))
