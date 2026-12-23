"""Are k, omega and n~ positive at every solved node of every accepted and check solve of b1d_free.py, before any clip?

Off the rows: the mixing layer r = 0.3, and jets and wakes with one constant changed (as in the residual check).  Every
accepted solve of both starts is looked at as the solver holds it (U, not the floored omega of the residual).  Printed:
smallest ratios to the ambient value, and counts.  No S, width or length.
"""
import os
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_free as free  # noqa: E402
sys.path.insert(0, str(ROOT / "tools"))
from b1d_free_tag import tag  # noqa: E402
from turbmom import b1d_splu_guard  # noqa: E402

b1d_splu_guard.install(free)       # SuperLU's breakdowns are a singular matrix (judge/b1d_splu_guard_gate.md)
MADE = tag()
CHANGED = {"sa": ("CB1", 0.12), "kw": ("CLIM", 0.92), "sst": ("BE2", 0.09)}
FLOWS = ("mixing_r03", "plane_jet", "round_jet", "plane_wake")          # round wake left out: it is a row unchanged


def solved_nodes(layer):
    return slice(1 if layer.kind == "mixing" else 0, layer.n - 1)          # all but the Dirichlet ambient nodes


def one(job):
    flow, model, mult = job
    if flow != "mixing_r03":
        setattr(free, *CHANGED[model])
    low, count = {}, dict(solves=0, nonpositive=0, floored=0)
    orig = free.FreeRun.solve

    def solve(self, layer, U, g, edge, cold=False):
        ok = orig(self, layer, U, g, edge, cold)
        if ok:
            count["solves"] += 1
            s = solved_nodes(layer)
            if model == "sa":
                fields = {"nu_t": (U["nt"], edge.nt)}
            else:
                nut = layer.eddy(U, layer.central(U["f"]))
                fields = {"k": (U["k"], edge.k), "omega": (U["w"], edge.omega), "nu_t": (nut, edge.nt)}
            for name, (v, ambient) in fields.items():
                low[name] = min(low.get(name, np.inf), float(np.min(v[s]) / ambient))
                count["nonpositive"] += int(np.sum(~(v[s] > 0)))
            if model != "sa":
                count["floored"] += int(np.sum(~(U["w"][s] >= 1e-30)))
        return ok

    free.FreeRun.solve = solve
    free.FreeRun(flow, model, mult, lambda s: 2e-4 * abs(s)).run().refine()
    free.FreeRun.solve = orig
    ratios = ", ".join(f"{n} {v:.2e}" for n, v in low.items()) or "nothing accepted"
    return (f"{flow:11s} {model:3s} start x{mult:<2g}: {count['solves']} accepted solves; non-positive node values "
            f"{count['nonpositive']}; omega nodes under the 1e-30 floor {count['floored']}; smallest/ambient: {ratios}")


def main():
    jobs = [(f, m, mult) for f in FLOWS for m in ("sa", "kw", "sst") for mult in (1.0, 10.0)
            ]
    print("B1D free shear, positivity of accepted states before any clip" + MADE)
    with Pool(int(os.environ.get("B1D_WORKERS", "1"))) as pool:
        for line in pool.imap(one, jobs):
            print(line, flush=True)


if __name__ == "__main__":
    main()
