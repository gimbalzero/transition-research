"""B1D 1-D solver, curved channel: the finer grids of SPEC section 4 and the plain-mean side value of section 6, on
the verification case and the off-row sweep cases (none is a row).  Limit 0.1 % relative, as the sweep.

For each case, model and start: every grid from 200 to at least 3200 intervals with its value (failed: the iteration
did not converge there) and the labels.  gap_mean is the same solve with the plain gap mean as u_b on the grid of the
accepted pair; it is never scored.
"""
import json
from multiprocessing import Pool

import numpy as np

from turbmom_b1d_solver_common import ROOT, solver_tag
from turbmom import b1d

QUANTITIES = ("Cf_convex", "Cf_concave")
DIR = ROOT / "reports/turbmom_ops/b1d"


def job(args):
    label, case, model = args
    np.seterr(all="ignore")
    lim = {q: (lambda v: 1e-3 * abs(v)) for q in QUANTITIES}
    lines = []
    for start, mult in ((1, 1.0), (2, 10.0)):
        finer = {}
        rec = b1d.records(case, model, mult, lim, finer=finer)
        for q in QUANTITIES:
            r = rec[q]["main"]
            got = finer.get(q, {}).get("main")
            if got is None:
                lines.append(f"{label} {model:4s} {q:10s} start {start}: cannot run")
                continue
            values = " ".join(f"{n}:{'failed' if v is None else format(v, '.6g')}"
                              for n, v in zip(got["grids"], got["values"]))
            accepted = r["grids"][1] if "grids" in r else None
            tags = "; ".join(got["labels"]) or ("-" if accepted else "no accepted pair")
            lines.append(f"{label} {model:4s} {q:10s} start {start}: {values} | {tags}")
            if start == 1 and accepted:
                side = b1d.CaseRun(dict(case, bulk="gap"), model, mult)
                out = side.level(accepted)
                text = (f"{out[q]:.6g} r-weighted {r['values'][1]:.6g}" if side.ok else "failed")
                lines.append(f"{label} {model:4s} {q:10s} gap_mean at {accepted}: {text}")
    return lines


def main():
    ver = json.loads((DIR / "solver_cases.json").read_text())["cases"]["curved_channel"]
    sweep = json.loads((DIR / "solver_sweep_cases.json").read_text())["flows"]["curved_channel"]
    jobs = [(f"{name} Re_b={c['Re_b']:g} R={c['R']:g}", c, m)
            for name, c in [("verification", ver)] + [(f"sweep{i:2d}", c) for i, c in enumerate(sweep)]
            for m in ("sa", "kw", "sst")]
    print("B1D curved channel: every grid to at least 3200 with its value and label; plain-mean side value" + solver_tag())
    with Pool(3) as pool:
        for lines in pool.imap(job, jobs, chunksize=1):
            print("\n".join(lines), flush=True)


if __name__ == "__main__":
    main()
