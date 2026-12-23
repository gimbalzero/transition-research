#!/usr/bin/env python3
"""The second code's guards on k and eps in the free stream (b1d_ke_second.py: K_FLOOR, E_FLOOR, W_FLOOR, fractions of
the edge values; the model page states no such floor): the free mixing layer r = 0.3 again with all three scaled by 0.1,
0.01 and 0 (removed), one process each.  As they stand: turbmom_b1d_ke_second_free.log.  A spreading rate is printed
only where the solve settled or both starts reach the same one to 1e-4: anything else is where the iteration stopped,
not a solution, and depends on the machine ("no value").  Off-row; no target is compared."""
import os
import sys
import warnings
from multiprocessing import Pool

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from turbmom import b1d_ke_second as ke  # noqa: E402

FACTORS = (0.1, 0.01, 0.0)
SAME = 1e-4                                             # relative; both starts on one spreading rate


def case(factor):
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    base = (ke.K_FLOOR, ke.E_FLOOR, ke.W_FLOOR)
    ke.K_FLOOR, ke.E_FLOOR, ke.W_FLOOR = (factor * x for x in base)
    head = f"floors x{factor:g} (K {ke.K_FLOOR:g}, E {ke.E_FLOOR:g}, W {ke.W_FLOOR:g}): "
    try:
        r = ke.solve_free()
    except TypeError:                                   # solve_free has no state to go on from: no converged level
        return [head + "no solution found"]
    rates = [s for _, s in r["starts"].values()]
    agree = len(rates) > 1 and max(rates) - min(rates) <= SAME * abs(min(rates, key=abs))
    if not (r["settled"] or agree):
        out = [head + f"settled={r['settled']}, the two starts agree={agree}: no value"]
    else:
        out = [head + f"S={r['S']:.5g} settled={r['settled']}, the two starts agree={agree}, "
               f"points on the floors {r['guard_points']}"]
    return out + [f"  start x{mult:g}: " + (f"S={s:.5g}" if good or agree else "no value") + f" settled={good}"
                  for mult, (good, s) in r["starts"].items()]


def main():
    print("# Launder-Sharma second code, mixing layer r = 0.3: the free-stream floors scaled down", flush=True)
    with Pool(3) as pool:
        for lines in pool.map(case, FACTORS, chunksize=1):
            print("\n".join(lines), flush=True)


if __name__ == "__main__":
    main()
