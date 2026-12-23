#!/usr/bin/env python3
"""The second code's guards on k and eps in the free stream (b1d_ke_second.py: K_FLOOR, E_FLOOR, W_FLOOR, fractions of
the edge values; the model page states no such floor): the free mixing layer r = 0.3 again with all three scaled.
    python validation/turbmom_b1d_ke_second_floors.py FACTOR      (0 removes them)
Off-row; no target is compared."""
import os
import sys
import warnings

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from turbmom import b1d_ke_second as ke  # noqa: E402


def main():
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    factor = float(sys.argv[1])
    ke.K_FLOOR, ke.E_FLOOR, ke.W_FLOOR = (factor * x for x in (ke.K_FLOOR, ke.E_FLOOR, ke.W_FLOOR))
    r = ke.solve_free()
    print(f"floors x{factor:g} (K {ke.K_FLOOR:g}, E {ke.E_FLOOR:g}, W {ke.W_FLOOR:g}): S={r['S']:.7g} "
          f"settled={r['settled']} points on the floors {r['guard_points']}", flush=True)
    for mult, (good, s) in r["starts"].items():
        print(f"  start x{mult:g}: S={s:.7g} settled={good}", flush=True)


if __name__ == "__main__":
    main()
