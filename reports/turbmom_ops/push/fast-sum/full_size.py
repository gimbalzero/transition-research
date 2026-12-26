"""One core, the size of the count at Re_tau 180: 64 heights (32 over the half, both signs: 2048 pairs), one age, everything included. Random numbers, time only. usage: full_size.py <checkout with v2_bench.py>"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, time
import numpy as np
sys.path.insert(0, os.path.join(sys.argv[1], "src"))
from turbmom.pair_sum_bench import RatioNet, ratio_channel
for r in (28, 36) if len(sys.argv) < 3 else (int(sys.argv[2]),):
    ch = ratio_channel(RatioNet(n=14, r=r), 38, 1 / 180, threads=1); g = np.random.default_rng(0); z = lambda: (g.normal(size=(2, ch.nw, ch.n, ch.n)) + 0j); C, G, U = z(), z(), np.linspace(0, .5, ch.nh); ch.fade(0 * C)
    def best(f): out = []; [out.append(-time.perf_counter() + (f(), time.perf_counter())[1]) for _ in range(4)]; return min(out)
    a, b = best(lambda: ch.partners(C, G, U)), best(lambda: ch.fade(C)); print(f"14 waves a side, {r} points, {2 * ch.nh} heights, {ch.n} unknowns a block: partner sum {a:.2f} s an age ({a / (2 * ch.nh**2) * 1e3:.2f} ms a pair), fading {b:.2f} s an age", flush=True)
