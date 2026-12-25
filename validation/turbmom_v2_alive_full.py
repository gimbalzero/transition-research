"""Seventh form with its fading over every stirrer in the net, as written; correction asked for by reports/turbmom_ops/judge/alive_test_audit.md.
Mark pushed first (reports/turbmom_ops/pieces/wall/which_memory.md): the judge's k within 5%, -uv/k within 0.01.  Screen-grade, averages only."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_alive_shear import run

CASES = [(("seventh", 2.5, .05, .05, 0, 1.0, 20), True, 2.5, .32), (("seventh", 2.5, .01, .05, 0, .1, 20), True, 3.43, .234), (("seventh", 2.5, .05, .05, 0, 1.0, 20), False, None, None)]
def go(c): return run(c[0], every=c[1])
if __name__ == "__main__":
    with ProcessPoolExecutor(3) as pool: res = list(pool.map(go, CASES))
    for (job, every, kj, sj), (_, o, start, low, err) in zip(CASES, res):
        if o is None: print(job, err); continue
        s = o[o[:, 0] >= 30]; q = s[:, 1:4].mean(0); k, uv = q.sum() / 2, -2 * s[:, 4].mean() / q.sum()
        c = lambda a, z: o[(o[:, 0] >= a) & (o[:, 0] < z)][:, 2:4].sum(1).mean()
        out, vis = (s[-1, 6] - s[0, 6]) / (s[-1, 0] - s[0, 0]), s[:, 5].mean()
        print(f"viscosity 1/{1/job[2]:.0f}, start {job[5]}, fading over {'every stirrer' if every else 'pairs in the net only'}: k {k:.2f}, -uv/k {uv:.3f}, shares {q[0]/2/k:.2f} {q[1]/2/k:.2f} {q[2]/2/k:.2f}, "
              f"cross-flow S t 30-40 over 20-30 {c(30, 41) / c(20, 30):.2f}, put-back {out / (out + vis):.2f} of the loss, lowest eigenvalue {low:.0e}"
              + (f"  | judge {kj}, {sj}: {'holds' if abs(k / kj - 1) < .05 and abs(uv - sj) < .01 else 'FAILS'}" if kj else ""))
