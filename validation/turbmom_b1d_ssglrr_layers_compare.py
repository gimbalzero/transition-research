"""SSG/LRR-omega sink flow and supersonic channel and pipe: first code against the second code written from the TMR
text, at off-row inputs. Pass line 0.1% (SPEC section 8).

Run:  python validation/turbmom_b1d_ssglrr_layers_compare.py
The first code goes through its row procedure (b1d_ssglrr_layer_rows.start_run, start 1; the finest grid's value, 3200
cells). The second code's supersonic values are the extrapolated ones of its committed log
(turbmom_b1d_ssglrr_tmr_supersonic.log); its sink flow is solved here on 200 and 400 cells and extrapolated at second
order (on 800 cells it did not converge). Each result line starts with the flow's name in the row files.
"""
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
from turbmom import b1d_ssglrr_layer_rows as R  # noqa: E402
from turbmom.b1d_ssglrr_tmr_sim import sink  # noqa: E402

LIM = lambda v: 2e-4 * abs(v)  # noqa: E731
K = 2e-6
SUPER = (("compressible_channel", "channel", dict(M=2.0, Re_b=10000, Pr=0.72, utau=0.062)),
         ("compressible_pipe", "pipe", dict(M=2.2, Re_b=8000, Pr=0.71, utau=0.065)))


def first(case, keys):
    records, finer = R.start_run(case, 1, {k: LIM for k in keys})[:2]
    return {k: finer[k]["values"][-1] for k in keys}


def main():
    np.seterr(all="ignore")
    with open(os.path.join(HERE, "turbmom_b1d_ssglrr_tmr_supersonic.log")) as fh:
        text = fh.read()
    worst = 0.0
    for flow, name, inputs in SUPER:
        block = text.split("== compressible %s:" % name)[1]
        other = float(re.search(r"extrapolated  Cf ([0-9.]+)", block).group(1))
        mine = first(dict(inputs, flow=flow), ("Cf",))["Cf"]
        diff = abs(mine / other - 1)
        worst = max(worst, diff)
        print("%s Cf first %.7g second %.7g difference %.1e" % (flow, mine, other, diff), flush=True)
    case = dict(flow="sink", K=K, utau=math.sqrt(K * 500 * 2.45), delta=10 * K * 500)
    mine = first(case, ("Re_theta", "H"))
    two = [sink(n=n, K=K) for n in (200, 400)]
    for n, (status, out, info) in zip((200, 400), two):
        print("second code sink, %d cells: %s, %s; reductions %d, domain change %s" % (
            n, status, "no value" if out is None else " ".join("%s %.7g" % kv for kv in out.items()),
            info["reductions"], "-" if info["domain change"] is None else "%.1e" % info["domain change"]), flush=True)
    if all(s == "ok" for s, _, _ in two):
        for k in ("Re_theta", "H"):
            a, b = two[0][1][k], two[1][1][k]
            other = b + (b - a) / 3
            diff = abs(mine[k] / other - 1)
            worst = max(worst, diff)
            print("sink_flow %s first %.7g second %.7g difference %.1e" % (k, mine[k], other, diff))
    else:
        print("sink_flow not compared")
    print("largest difference %.1e (pass line 1.0e-03)" % worst)


if __name__ == "__main__":
    main()
