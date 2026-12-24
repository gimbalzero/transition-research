"""Made-up data for T-ROT (reports/turbmom_ops/b1d/v2_tid.md, section 6) with the gate's changes 8 and 10 and the final ruling's C and D.
From the rotating files only times and the ranges of S k/eps are used; no measured stress enters."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from turbmom_v2_tid_common import GAP, LRR, NAMES, NOISE, ROT, SSG, Problem, brethouwer, outcome, stage_two
from turbmom_v2_tid_madeup import make


def two(job):
    law, other, seed, slope = job
    files = {k: brethouwer(ROT, k) for k in ("mid", "low", "high")}
    runs = [(s["name"], s["group"], s["t"], 18., 32, s["R"], NOISE, (0, 0, 0)) for s in files["mid"]]
    src = make(law, seed, other=other, slope=slope, runs=runs)
    plain, rot = [s for s in src if s.get("R", 0) == 0], [s for s in src if s.get("R", 0) != 0]
    read = {k: [dict(s, x=s["x"] * q["x"] / m["x"]) for s, q, m in zip(rot, files[k], files["mid"])] for k in files}
    one = outcome(Problem(plain))
    named = one["counts"] or [NAMES[max((1, 2, 3, 4), key=lambda i: (one["iv"][i, 1] - one["iv"][i, 0]) / GAP[i])]]   # the widest, where none counts
    word, bad, _, notes = stage_two(plain, read, one, named)
    return word, bad, any(notes.values())


if __name__ == "__main__":
    n, TREND = int(os.environ.get("TID_SEEDS", 6)), (.10, -.06, -.01)
    jobs = [("one law, SSG", SSG, None, None), ("one law, LRR", LRR, None, None), ("one law, SSG, trend", SSG, None, TREND), ("one law, LRR, trend", LRR, None, TREND),
            ("SSG, LRR under rotation", SSG, LRR, None), ("LRR, SSG under rotation", LRR, SSG, None), ("SSG, LRR under rotation, trend", SSG, LRR, TREND), ("LRR, SSG under rotation, trend", LRR, SSG, TREND)]
    with ProcessPoolExecutor(4) as ex:
        res = list(ex.map(two, [(l, o, 300 + s, sl) for _, l, o, sl in jobs for s in range(n)]))
    print(f"T-ROT on made-up data, {n} sets each; 'trend' = {TREND}. The final verdict uses the middle and both ends of S k/eps")
    for i, (nm, *_) in enumerate(jobs):
        r = res[i * n:i * n + n]
        w = [q[0] for q in r]
        print(f"   {nm:32s} " + ", ".join(f"{k} {w.count(k)}" for k in sorted(set(w))) + f"; g1 outside its stage-one interval in {sum(q[2] for q in r)}")
        for k in ("mid", "low", "high"):
            first = [b for q in r for b in q[1][k]]
            print(f"      {k:4s}: no failure in {sum(not q[1][k] for q in r)}/{n}" + (f"; e.g. {first[0]}" if first else ""))
