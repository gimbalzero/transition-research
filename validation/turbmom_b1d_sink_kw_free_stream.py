"""B1D, a finding for the judge: the k-omega sink-flow part at K = 2.75e-06 (rows Re_theta and H), solve by solve.

The part is solved as scored run 1 solved it (b1d_rows_map.run_case with the frozen solver, from the record's inputs).
Each line says whether the record rests on the solve (kept, a check) or the outer-edge iteration passed it by.
Also the interior nodes where phi = omega^(-1/2) (the solved variable, clipped at 1e-60 in the equations) or k is not
positive.  For every solve on the grids of the accepted pair (200 and 400 intervals), and for every finer solve above part B's
criterion: the scaled residual of turbmom_b1d_residual_common (rel, glob) and where it sits, the eddy viscosity there
and its largest value, the reader's newton_correction, and what one full correction (part D's, and the reader's) does to
Re_theta and H, in units of their step-2 limits.  Then the margins of the tests behind the record's status.
The output depends on the machine class, so there is one log per class.  No value of a row is printed.
"""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
import numpy as np  # noqa: E402

import turbmom_b1d_residual_b as B  # noqa: E402
import turbmom_b1d_residual_d as D  # noqa: E402
from turbmom import b1d, b1d_rows_map as rows_map  # noqa: E402
from turbmom_b1d_residual_common import local_residual, worst  # noqa: E402
from turbmom_b1d_solver_common import solver_tag  # noqa: E402

MODEL, INDEX, PAIR = "kw", 81, (200, 400)
SOLVES, KEPT = [], set()                     # KEPT: id of each solve the solver measures, i.e. one a record rests on
MEASURE = b1d.CaseRun._measure


def kept(run, name, sol):
    KEPT.add(id(sol))
    return MEASURE(run, name, sol)


def measured(su, model, n, mult=1.0, tol=1e-8, guess=None):
    sol = B.SOLVE(su, model, n, mult, tol, guess)
    row = dict(n=n, start=1 if mult == 1.0 else 2, tol=tol, kinf=su.kinf, x1=su.x1, converged=sol.converged, sol=sol)
    SOLVES.append(row)
    if not sol.converged:
        return sol
    res = local_residual(sol)
    name, rel, _, node, d, _ = worst(res)
    rel = max(rel, res["constraint"])
    phi, k_in = sol.F["p"][1:-1], sol.F["k"][1:-1]          # interior nodes; p is phi = omega^(-1/2) on a smooth wall
    row.update(rel=rel, name=name, node=node, glob=res[name][4], bad_phi=int(np.sum(phi <= 0)), phi_min=phi.min(),
               bad_k=int(np.sum(k_in <= 0)), rel_phi=res["p"][0])
    if n > PAIR[1] and rel <= B.CRITERION:
        return sol
    rho, mu, mut = sol.fields()
    ratio, k = mut / mu, sol.F["k"]
    tau = abs(sol.wall_tau("u")[0])
    yplus = lambda i: sol.prob.d[i] * math.sqrt(tau * rho[i]) / mu[i]
    top = int(np.argmax(ratio))
    corr, moved = D.correction(sol)
    theirs, moved_theirs = b1d.newton_correction(sol, corrected=True)
    row.update(yplus=yplus(node), nut_here=ratio[node], nut_max=ratio[top], top_yplus=yplus(top), nut_edge=ratio[-1],
               k_here=k[node] / np.max(k), k_edge=k[-1] / np.max(k), corr=theirs,
               shift=math.inf if moved is None else D.shifts(sol, moved, False),
               shift_theirs=math.inf if moved_theirs is None else D.shifts(sol, moved_theirs, False))
    return sol


def main():
    np.seterr(all="ignore")
    rec = B.record(MODEL, INDEX)
    cases, _ = B.cases_at(rec["provenance"]["commit"])
    case, group = cases[INDEX]
    D.CASE.update(case=case, group=group, scored={})
    print(f"B1D k-omega sink flow K = {case['K']:.2e}, part {MODEL} {INDEX}, solve by solve" + solver_tag())
    beside = {}
    b1d.solve, b1d.CaseRun._measure = measured, kept
    try:
        solved = rows_map.run_case(case, group, MODEL, beside=beside)
    finally:
        b1d.solve, b1d.CaseRun._measure = B.SOLVE, MEASURE

    print(f"solves {len(SOLVES)}; not converged {sum(not s['converged'] for s in SOLVES)}")
    for s in SOLVES:
        if not s["converged"]:
            print(f"start {s['start']} n {s['n']:5d} tol {s['tol']:.0e} kinf {s['kinf']:.2e} not converged")
            continue
        if "corr" not in s:
            continue
        # "passed": a step of the outer-edge iteration, replaced by the next solve; no record rests on it
        kind = "passed" if id(s["sol"]) not in KEPT else "check-tight" if s["tol"] < 5e-8 else \
               "check-wide" if s["x1"] > 0.08 else "kept"
        print(f"start {s['start']} n {s['n']:5d} {kind:11s} tol {s['tol']:.0e} kinf {s['kinf']:.2e} edge {s['x1']:.3e}  "
              f"rel {s['rel']:7.1e} glob {s['glob']:7.1e} in {s['name']} node {s['node']:5d} y+ {s['yplus']:8.2e}  "
              f"nut/nu here {s['nut_here']:8.2e} max {s['nut_max']:9.4f} at y+ {s['top_yplus']:8.2e} edge {s['nut_edge']:8.2e}  "
              f"k/kmax here {s['k_here']:7.1e} edge {s['k_edge']:7.1e}  newton {s['corr']:7.1e}  "
              f"shift {s['shift']:7.1e} (reader's correction {s['shift_theirs']:7.1e})  "
              f"interior nodes phi<=0 {s['bad_phi']} k<=0 {s['bad_k']} phi min {s['phi_min']:+.1e}  rel of the phi equation {s['rel_phi']:7.1e}")

    above = [s for s in SOLVES if s["converged"] and s["rel"] > B.CRITERION]
    for n in sorted({s["n"] for s in SOLVES}):
        some = [s for s in above if s["n"] == n]
        print(f"above the criterion on {n:5d} intervals: {len(some):2d} of {sum(s['n'] == n for s in SOLVES):2d}")

    print("solves a record rests on, with phi <= 0 or k <= 0 at an interior node, of those solves:")
    for n in sorted({s["n"] for s in SOLVES}):
        some = [s for s in SOLVES if s["n"] == n and s["converged"] and id(s["sol"]) in KEPT]
        print(f"  {n:5d} intervals: {sum(s['bad_phi'] > 0 or s['bad_k'] > 0 for s in some):2d} of {len(some):2d}  "
              + " ".join(f"start{s['start']}:{s['bad_phi']}({s['phi_min']:+.1e})" for s in some if s["bad_phi"]))

    lim = rows_map.limits(group)
    print("margins, each in units of its step-2 limit (a test is met at <= 1; tighter tolerance at < 0.1)")
    for row in group:
        rid, q = row["row_id"], rows_map.quantity_key(row)
        starts = solved[rid]["main"]["starts"]
        for st in starts:
            v = st["values"][1]
            u = lim[q](v)
            amb = [abs(b[q] - a[q]) / lim[q](b[q]) for a, b in zip(st["ambient_sequence"], st["ambient_sequence"][1:])]
            dom = [abs(b[q] - a[q]) / u for a, b in zip(st["domain_sequence"], st["domain_sequence"][1:])]
            print(f"{rid} start {st['start']} grids {st['grids']}  step 2 {abs(v - st['values'][0]) / u:.3f}  "
                  f"tighter {abs(st['value_tight'] - v) / u:.3f}  ambient {' '.join(f'{x:.3f}' for x in amb)}  "
                  f"domain {' '.join(f'{x:.3f}' for x in dom)}  nut_max {st['nut_max']:.4f}")
        a, b = (st["values"][1] for st in starts)
        print(f"{rid} two starts {abs(b - a) / lim[q](a):.3f}")
        note = beside[rid]
        print(f"{rid} newton_correction {note['newton_correction']['main']:.1e} (held above 1e-05)  "
              f"newton_shift {note['newton_shift']['main']:.1e}")


if __name__ == "__main__":
    main()
