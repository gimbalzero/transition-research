"""Result 105, stage 2, run D (lambda_E replay): cap 40 on (G0, dx 0.005) with lambda_E(x) prescribed from the
reference-scheme run's records (turbmom_r105_s2_g0.json), linear in x between records, in place of the edge-length
feedback (reports/turbmom_results/R105.md). Parent clarification (Q1, reading (ii)): one point is prepended at x = 0
holding the reference run's own starting value (0.118 de of the inflow, walljet.march's start value); the guard
lambda_E <= W/2 is not applied to the prescribed history. Writes turbmom_r105_s2_d.json. Log: stdout.
"""
import sys

import numpy as np

import turbmom_r105_common as C

if __name__ == "__main__":
    g0 = C.load_json("turbmom_r105_s2_g0.json") if (C.ROOT / "validation" / "turbmom_r105_s2_g0.json").exists() else None
    print("Result 105 stage 2, run D, G0, dx 0.005, cap 40, lambda_E(x) prescribed from the reference-scheme run")
    if g0 is None or g0.get("reference") is None:
        print("no reference scheme (stage 1): stage 2 is not run")
        sys.exit(0)
    y = C.grid(None)
    lam0 = 0.118 * C.walljet.edge(y, C.inflow(y), 0.01)[0]       # the reference run's own starting value
    lh = (np.array([0.0] + g0["lamE_ref"]["x"]), np.array([lam0] + g0["lamE_ref"]["lamE"]))
    print(f"prepended point x = 0, lambda_E {lam0:.4f} (the reference run's starting value)")
    print(f"reference scheme: {g0['reference']}; lambda_E records {len(lh[0])}, x {lh[0][0]:.1f} to {lh[0][-1]:.1f}")
    (a, _), = C.pool([dict(N=None, dx=0.005, scheme="cap40", lamE_hist=lh, label="D cap 40, lambda_E prescribed")])
    for line in C.report(a):
        print(line)
    C.save_json(C.ROOT / "validation" / "turbmom_r105_s2_d.json", dict(reference=g0["reference"], D=a))
