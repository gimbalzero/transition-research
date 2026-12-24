"""Exploration, screen-grade: where the miss of turbmom_v2_smallest_swirls.py comes from.  Probes only; no number here is a proposal.   Page: reports/turbmom_ops/ideas/v2_smallest_swirls.md
h in its own equation multiplied by a factor c (viscosity untouched);  -S at stirring size 0.008;  Ko of the endless range by the exact rule 2.029 c^(1/3)."""
from concurrent.futures import ProcessPoolExecutor

from turbmom_v2_smallest_swirls import Box


def probe(c):
    b = Box(0.008, 40, 8, 8)
    b.geo = [(*g[:3], g[3] * c) for g in b.geo]
    r = b.solve().numbers()
    return c, r["steady"], r["R"], r["S"], 2.029 * c ** (1 / 3)


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex:
        r = list(ex.map(probe, (0.25, 0.5, 1.0, 1.5, 2.0, 4.0)))
    for c, ok, R, S, Ko in r:
        print("factor %.2f: steady %s  R_lambda %.0f  -S %.3f  Ko %.2f" % (c, ok, R, S, Ko))
    print("any factor tried with -S at most 0.63 and Ko at most 1.7:", "yes" if any(S <= 0.63 and Ko <= 1.7 for _, _, _, S, Ko in r) else "no")
