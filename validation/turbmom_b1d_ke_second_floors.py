#!/usr/bin/env python3
"""The second code's guards on k and eps in the free stream (b1d_ke_second.py: K_FLOOR, E_FLOOR, W_FLOOR, fractions of
the edge values; the model page states no such floor): the free mixing layer r = 0.3 again with all three scaled by 0.1,
0.01 and 0 (removed), one process each.  As they stand: turbmom_b1d_ke_second_free.log.  A case that does not settle or
finds no solution is printed as such.  Off-row; no target is compared."""
import os
import sys
import warnings
from multiprocessing import Pool

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from turbmom import b1d_ke_second as ke  # noqa: E402

FACTORS = (0.1, 0.01, 0.0)


def case(factor):
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    base = (ke.K_FLOOR, ke.E_FLOOR, ke.W_FLOOR)
    ke.K_FLOOR, ke.E_FLOOR, ke.W_FLOOR = (factor * x for x in base)
    head = f"floors x{factor:g} (K {ke.K_FLOOR:g}, E {ke.E_FLOOR:g}, W {ke.W_FLOOR:g}): "
    try:
        r = ke.solve_free()
    except TypeError:                                   # solve_free has no state to go on from: no converged level
        return [head + "no solution found"]
    out = [head + f"S={r['S']:.5g} settled={r['settled']} points on the floors {r['guard_points']}"]
    return out + [f"  start x{mult:g}: S={s:.5g} settled={good}" for mult, (good, s) in r["starts"].items()]


def main():
    print("# Launder-Sharma second code, mixing layer r = 0.3: the free-stream floors scaled down", flush=True)
    with Pool(3) as pool:
        for lines in pool.map(case, FACTORS, chunksize=1):
            print("\n".join(lines), flush=True)


if __name__ == "__main__":
    main()
