"""Test 2b of 'does it stay alive': as turbmom_v2_alive_shear, from stronger starts (kinetic energy 0.1 and 1), viscosity 1/100, to S t = 40.
Marks B1 to B3, pushed before this was computed: reports/turbmom_ops/pieces/wall/alive_test.md.  Screen-grade; averages only, no data read."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_alive_shear import run

SAVE = os.environ.get("ALIVE_SAVE")                                          # a directory: progress of every case is kept there and picked up again
def case(j): return run(j, save=os.path.join(SAVE, "_".join(map(str, j)) + ".npz") if SAVE else None)

if __name__ == "__main__":
    J = [(n, K, .01, .05, 10 if n == "eighth" else 0, E, 20) for K in (3.0, 2.5) for n in ("seventh", "eighth", "none") for E in (.1, 1.0)]
    with ProcessPoolExecutor(4) as pool: res = {j: r for j, r in zip(J, pool.map(case, J, chunksize=1))}
    mean = lambda o, a, z, f: f(o[(o[:, 0] >= a) & (o[:, 0] < z)]).mean()
    cross = lambda o: o[:, 2] + o[:, 3]
    print("cross-flow energy <vv>+<ww>, S t 20-30 and 30-40; over that without exchange, 30-40")
    for j, (_, o, start, low, err) in res.items():
        head = f"{j[0]:8s} net {j[1]:.1f}  start energy {j[5]:<4} | "
        if o is None: print(head + err + f" | lowest eigenvalue {low:.1e}: no word"); continue
        a, z = mean(o, 20, 30, cross), mean(o, 30, 40, cross); base = mean(res[("none", j[1], .01, .05, 0, j[5], 20)][1], 30, 40, cross)
        w = "alive" if z >= .9 * a and z >= 10 * base else "dead" if z < .5 * a or z < 3 * base else "undecided"
        if low < -1e-3: w = f"no word (it would read {w})"
        q = [mean(o, 30, 40, lambda s, i=i: s[:, i]) for i in (1, 2, 3, 4)]; k = sum(q[:3])
        E = o[:, 1:4].sum(1) / 2; miss = (E[-1] - E[0] - np.trapezoid(-o[:, 4] - o[:, 5], o[:, 0]) + o[-1, 6]) / np.trapezoid(-o[:, 4], o[:, 0])
        print(head + f"{a:.3e} {z:.3e} {z / base:8.1f} | {w} | k {k / 2:.2e}, -uv/k {-2 * q[3] / k:.3f}, shares {q[0]/k:.2f} {q[1]/k:.2f} {q[2]/k:.2f} | lowest eigenvalue {low:.1e} | budget miss {miss:.1e}")
