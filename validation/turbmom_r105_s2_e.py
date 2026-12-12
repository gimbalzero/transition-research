"""Result 105, stage 2, run E: the Principle and k-omega 2006 wall-jet jobs (sigma path, scorecard FULL configuration:
grid G0, dx_frac 0.005, x_end 6e5) at the default (picard 50, ptol 1e-8) and at picard 1000, ptol 1e-9
(reports/turbmom_results/R105.md, "Frozen readings for E"). Writes turbmom_r105_s2_e.json. Log: stdout.
"""
import os
from multiprocessing import Pool

import numpy as np

import turbmom_r105_common as C


def run(args):
    return C.sigma_wj(*args)


if __name__ == "__main__":
    jobs = [("principle", False), ("principle", True), ("komega", False), ("komega", True)]
    with Pool(max(1, min(int(os.environ.get("TURBMOM_PROCS", 4)), 4))) as p:
        res = p.map(run, jobs)
    print("Result 105 stage 2, run E: Principle and k-omega 2006 wall jet, sigma path, scorecard FULL configuration")
    print("step population: steps with x >= 1e5; converged run: >= 99% with r < 1e-8, every other step r < 1e-5")
    out = {}
    for (m, c), a in zip(jobs, res):
        out[f"{m}_{'cap1000' if c else 'default'}"] = a
        print(f"run {m}, {'picard 1000, ptol 1e-9' if c else 'default (picard 50, ptol 1e-8)'}")
        print(f"  steps in population iters {a['n_steps']}; fraction with r < 1e-8 {a['frac']:.4f}; max r dvel {a['maxr']:.2e}; "
              f"steps at the cap iters {a['cap_hits']} (largest count iters {a['it_max']})")
        print(f"  converged run: {'yes' if a['converged'] else 'no'}")
        print(f"  S {a['S']:.5f}; local S " + ", ".join(f"[{lo/1e5:g},{hi/1e5:g}]e5 {C.fmt(s)}" for (lo, hi), s in zip(C.WINDOWS, a["S_loc"])))
        print(f"  y_m/y_1/2 node {a['ym_node']:.5f}, interpolated {a['ym_interp']:.5f}")
        d = np.array(a["deh"])
        print(f"  de/y_1/2 over {a['n_rec']} records (one per step; all in the json): final {d[-1]:.4f}; records x >= 0.75 x_end "
              f"{a['de_late'][0]:.4f} to {a['de_late'][1]:.4f}; state of the run: {a['state']}")
    print("Frozen readings for E (per model):")
    for m in ("principle", "komega"):
        d, c = out[f"{m}_default"], out[f"{m}_cap1000"]
        ag = C.agree(d["S"], c["S"]) and C.agree(d["ym_interp"], c["ym_interp"])
        print(f"  {m}: default converged run {'yes' if d['converged'] else 'no'}; picard-1000 converged run "
              f"{'yes' if c['converged'] else 'no'}; S and interpolated y_m agree within 2% {'yes' if ag else 'no'}; "
              f"node/interpolated y_m default {d['ym_node']:.5f}/{d['ym_interp']:.5f}, picard 1000 {c['ym_node']:.5f}/{c['ym_interp']:.5f}")
        stays = (not d["converged"]) or (not ag)
        print(f"    wall-jet rows {'stay NOT CONVERGED' if stays else 'pass the E readings (default converged and within 2% of picard 1000)'}")
    C.save_json(C.ROOT / "validation" / "turbmom_r105_s2_e.json", out)
