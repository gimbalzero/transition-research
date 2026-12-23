"""What can the calibration list fix in a stress-transport model? reports/turbmom_ops/b1d/v2_stress_plan.md, point 2.
Part 1: algebra on constant sets already committed (screens/tid_stage1.txt); nothing is refitted and no measured stress is read.
Part 2: made-up data only (turbmom_v2_tid_madeup.make), the shear table with and without its fast runs."""
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import turbmom_v2_tid_common as T
from turbmom_v2_tid_madeup import MID, make, scaled

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SEEDS = 8


def committed():
    """name -> (best set, 95% intervals) of T-ID's printed fits"""
    out, name = {}, None
    for ln in open(os.path.join(ROOT, "reports/turbmom_ops/b1d/screens/tid_stage1.txt")):
        m = re.match(r"(\S.*?): (MISFIT|FIXED|OPEN)", ln)
        if m:
            name = m[1]; out[name] = []
        m = re.match(r"   (g\w+) +([\d.]+)   95% +([\d.]+) to +([\d.]+)", ln)
        if m:
            out[name].append([float(m[i]) for i in (2, 3, 4)])
    return {k: np.array(v) for k, v in out.items()}


def fit_one(job):
    law, f, seed, fast, slow = job
    src = make(law, seed, f, fast=fast)
    scaled([], f, keep=True)
    for s in src:
        s["noise"] *= f
    pb = T.Problem(src)
    if slow:
        pb = pb.slow()
    o = T.outcome(pb)
    iv = o["iv"]
    return o["word"], o["chi"], o["factor"] * (iv[:, 1] - iv[:, 0]), [iv[i, 0] - 1e-3 <= law[i] <= iv[i, 1] + 1e-3 for i in range(5)], o["move"].max(1), bool(o["counts"])


if __name__ == "__main__":
    C = committed()
    whole, slow = C["trend 1/Re_lambda"], C["shear numbers below 10 only"]
    print("1. Sets already committed. Rotation measures by algebra; no rotating data")
    print("   set                              g1    g1s    g3s    g4     g5    window lower, upper end (P/eps 1.56)   b12(-1/2)/b12(0)   log layer -uv/k")
    for n, p in [("whole list, 1/Re", whole[:, 0]), ("whole list, 1/Re^2", C["trend 1/Re_lambda^2"][:, 0]), ("whole list, fixed offsets", C["papers differ by a fixed offset only"][:, 0]),
                 ("without the fast runs", slow[:, 0]), ("LRR", T.LRR), ("SSG, linear part", T.SSG)]:
        r = T.rotation(p)
        uv = -T.equilibrium(np.append(p, 0)[:, None, None], np.array([1.]))[2, 0, 0]
        print(f"   {n:28s} " + " ".join(f"{v:6.2f}" for v in p) + f"        {r[0]:+.2f}  {r[1]:+.2f}                           {r[4]:.2f}               {2*uv:.3f}")
    print("   95% intervals: whole list against without the fast runs")
    for i, n in enumerate(T.NAMES):
        a, b = whole[i], slow[i]
        print(f"   {n:4s} {a[1]:.2f} to {a[2]:.2f}   {b[1]:.2f} to {b[2]:.2f}   " + ("overlap" if a[1] <= b[2] and b[1] <= a[2] else "DON'T OVERLAP"))
    a, b = T.rotation(whole[:, 0]), T.rotation(slow[:, 0])
    print(f"   choice of table moves the lower end by {abs(a[0]-b[0]):.2f}, the b12 ratio by {abs(a[4]-b[4]):.2f} (T-ID's frozen limit for 'it matters': {T.COUNT})")
    c = [-2 * T.equilibrium(np.append(q[:, 0], 0)[:, None, None], np.array([1.]))[2, 0, 0] for q in (whole, slow)]
    print(f"   -uv/k in the log layer {c[0]:.3f} against {c[1]:.3f}: kappa at fixed wall constants differs by {100*((c[1]/c[0])**1.5-1):+.0f}% (before the alpha term, which adds to it)")

    print(f"\n2. Made-up data, {SEEDS} sets each, trend 1/Re. Width: median narrowed 95% width over the LRR-SSG difference (1 or more: open)")
    print("   true law; error size; table      g1*    g3*    g4     g5     true value inside   open in   open and moves rotation by 0.15 or more")
    jobs = [(n, law, f, fast, s) for n, law, fast in (("SSG, linear", T.SSG, None), ("LRR", T.LRR, None), ("between", MID, None), ("LRR, fast runs SSG", T.LRR, T.SSG), ("SSG, fast runs LRR", T.SSG, T.LRR))
            for f in (1., 2.) for s in (False, True) if fast is None or s]
    with ProcessPoolExecutor(4) as ex:
        R = list(ex.map(fit_one, [(law, f, 300 + k, fast, s) for _, law, f, fast, s in jobs for k in range(SEEDS)], chunksize=2))
    for i, (n, law, f, fast, s) in enumerate(jobs):
        r = R[i * SEEDS:(i + 1) * SEEDS]
        w = np.median([q[2] for q in r], 0)[1:] / T.GAP[1:]
        opened = sum(bool((q[2][1:] >= T.GAP[1:]).any()) for q in r)
        print(f"   {n:19s} {f:.0f}  {'without fast' if s else 'whole list  '} " + " ".join(f"{v:6.2f}" for v in w) + f"        {np.mean([q[3] for q in r]):.2f}            {opened} of {SEEDS}    {sum(q[5] for q in r)} of {SEEDS}")
