"""Result 105, stage 2, run F (rounding repeat): the reference-scheme run on (G0, dx 0.005) with the inflow scaled by
1 + 1e-13 N(0,1) (numpy default_rng, seeds 1 and 2) (reports/turbmom_results/R105.md).
Writes turbmom_r105_s2_f.json. Log: stdout.
"""
import sys

import turbmom_r105_common as C

if __name__ == "__main__":
    ref = C.load_json("turbmom_r105_s1.json")["reference"]
    print("Result 105 stage 2, run F, G0, dx 0.005, inflow x (1 + 1e-13 N(0,1))")
    if ref is None:
        print("no reference scheme (stage 1): stage 2 is not run")
        sys.exit(0)
    print(f"reference scheme (stage 1): {ref}")
    out = C.pool([dict(N=None, dx=0.005, scheme=ref, seed=s, label=f"F reference {ref}, seed {s}") for s in (1, 2)])
    for a, _ in out:
        for line in C.report(a, records=False):
            print(line)
    C.save_json(C.ROOT / "validation" / "turbmom_r105_s2_f.json", dict(reference=ref, F1=out[0][0], F2=out[1][0]))
