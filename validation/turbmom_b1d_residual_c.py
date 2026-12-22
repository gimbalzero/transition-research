"""B1D wall solver, part C: the six Couette-Poiseuille rows solved from each wall's own starting friction velocity.

The scored runs gave both walls the scored wall's value on these rows (b1d_rows_map.start_guess; SPEC section 4 step 4
asks for each wall's own).  Own values: CPQS, the other wall's u_tau = u_tau,FPG sqrt(|tau_APG / tau_FPG|) with the
ratio of the source files (the rows' parameters); Corenflos intermediate type, u_tau,moving = u_tau,fixed times the
ratio of the case table (data/couette_poiseuille_corenflos/corenflos_cases.dat).  Printed per row, model and start: the
status by the scorer's rules, then and as recorded; the difference of the value from the recorded one in units of the
step-2 limit; and the largest scaled residual (criterion 1e-4, as in part B).  No value of a row is printed.
"""
import math
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
import numpy as np  # noqa: E402

import turbmom_b1d_residual_b as B  # noqa: E402
from turbmom import b1d_rows_map as rows_map  # noqa: E402
from turbmom_b1d_solver_common import check_row, solver_tag, start_state  # noqa: E402

TARGETS = ["cp_cpqs.Retau_fpg.C3000a", "cp_cpqs.Retau_fpg.C6000a", "cp_cpqs.Retau_fpg.C6000b",
           "cp_cpqs.Retau_fpg.C12000a", "cp_cpqs.Retau_fpg.C12000b", "cp_corenflos.Retau_fixed.intermediate_type"]


def own_start(case, row):
    if case["flow"] == "cp_cpqs":
        u = case["utau"]
        u = u[0] if isinstance(u, (list, tuple)) else u
        return [u, u * math.sqrt(abs(row["parameters"]["tau_APG_over_tau_FPG"]))]
    table = (ROOT / "data" / "couette_poiseuille_corenflos" / "corenflos_cases.dat").read_text()
    moving, fixed = (float(v) for v in next(x for x in table.splitlines()
                                            if x.startswith("intermediate_type")).split()[-2:])
    return [case["utau"][1] * moving / fixed, case["utau"][1]]


def job(args):
    rid, model = args
    np.seterr(all="ignore")
    cases, _ = B.cases_at(B.record(model, 0)["provenance"]["commit"])
    index = next(i for i, (_, g) in enumerate(cases) if rid in [r["row_id"] for r in g])
    case, group = cases[index]
    row = next(r for r in group if r["row_id"] == rid)
    rec = B.record(model, index)["rows"][rid]
    mine = dict(case, utau=own_start(case, row))
    B.SEEN.clear()
    got = B.solve_part(mine, group, model)[rid]
    q = rows_map.quantity_key(row)
    stand = check_row(mine, q)
    lim = rows_map.limits(group)[q]
    lines = []
    for s, entry in got["solves"].items():
        for i, new in enumerate(entry["starts"]):
            old = rec["solves"][s]["starts"][i]
            words = [start_state(x, stand, {q: stand})[0] for x in (new, old)]
            if "values" in new and "values" in old:
                diff = f"{abs(new['values'][1] - old['values'][1]) / lim(old['values'][1]):9.3e}"
            else:
                diff = "no pair on one side"
            counted = [x for x in B.SEEN if x["start"] == i + 1 and B.kind(x, [got]) in B.COUNTED]
            top = max((x["rel"] for x in counted), default=math.nan)
            lines.append(f"{rid:44s} {model:3s} start {i + 1} status {words[0]:11s} recorded {words[1]:11s} "
                         f"difference/limit {diff}  residual {top:7.1e}")
    return lines


def main():
    jobs = [(r, m) for r in TARGETS for m in ("sa", "kw", "sst")]
    print("B1D six rows from each wall's own starting value against the recorded run" + solver_tag())
    with Pool(4) as pool:
        for lines in pool.imap(job, jobs, chunksize=1):
            print("\n".join(lines), flush=True)


if __name__ == "__main__":
    main()
