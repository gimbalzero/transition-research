"""B1D wall solver, part D: a second look at every solve above the criterion in parts B and C.  It never replaces the
first measure or its criterion (turbmom_b1d_residual_b); written before it ran.  Disclosure: an uncommitted check had
already seen, for four accepted-grid sink solves, a free-stream node, glob <= 2.2e-6 and a shift <= 4.2e-8; a trial of this
script on one channel case (four SST finer-grid solves) gave glob <= 4.2e-6, shift <= 8.3e-6 and, at y+ 71, none of the
labels below except (other), so the label `argument` was added.

For each solve with rel > 1e-4 (replayed exactly as in part B and C):
  glob      the residual over that equation's largest term anywhere in the field (turbmom_b1d_residual_common);
  corr      the held-row correction J^-1 R, measured as b1d.newton_correction measures it, with J formed here by central
            differences whose step for k, omega (or omega^(-1/2)) and nu~ is 1e-7 of the largest magnitude among the
            node and its two neighbours, never of the field's maximum (u, w, theta keep the solver's step);
  shift     how far that one full correction moves each scored quantity of the part, in units of its step-2 limit
            (rough channel: the change of the velocity whose difference is scored);
  rel after the first measure at the corrected state.
Reading, fixed now and for information only: "harmless" when glob <= 1e-4 and shift <= 0.01.
For SST finer grids and the rotating side solves, where the node is (x, wall distance, y+) and what is unbalanced there:
each term over the largest one, and every label that applies at the node or its two neighbours:
  blend       SST F1 between 0.01 and 0.99, or changing by more than 0.01 across the three nodes
  limiter     the stress limiter, the production limiter or the floor of CD_komega is not the same at the three nodes
  argument    which branch of a min or max inside the F1 argument is taken is not the same at the three nodes
  freestream  k at the node below 1e-8 of the field's maximum
  roundoff    |R| below 1e4 eps times the sizes subtracted from each other to make it
  (other)     none of these
No value of a row is printed.

ADDED AFTER THE RULING (judge/b1d_class_logs_ke_residual_d.md, B1 to B3), with the criterion, the two limits and every
number above unchanged:
  invalid   on EVERY converged solve of the replayed parts, above the criterion or not: interior nodes with k <= 0 or
            the omega variable (phi, or omega on rough walls) <= 0.  Such a solve is no solution of the model; its line
            reads "INVALID STATE" where the word of the measures stood, and keeps that word beside it.  Totals are
            printed for every kind, also when zero.
  w         a side solve with a w equation prints max|w| / max|u|.  Where w is zero to rounding (ratio below 1e-12) the
            relative measure of the w equation is 0/0 and undefined; the old word and count stay.
"""
import math
import re
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
import numpy as np  # noqa: E402
import scipy.sparse as sp  # noqa: E402
from scipy.sparse.linalg import splu  # noqa: E402

import turbmom_b1d_residual_b as B  # noqa: E402
import turbmom_b1d_residual_c as C  # noqa: E402
from turbmom import b1d, b1d_rows_map as rows_map  # noqa: E402
from turbmom_b1d_residual_common import EPS, local_residual, terms, worst  # noqa: E402
from turbmom_b1d_solver_common import solver_tag  # noqa: E402

FOUND = []
CHECKED = []                              # every converged solve: what the test added after the ruling saw
CASE = {}
W_IS_ZERO = 1e-12
KINDS = ("accepted", "check", "finer", "side", "coarse", "gap mean")


def invalid_nodes(sol):
    """interior nodes where k or the omega variable is not positive (the models that have them)."""
    F = sol.F
    if "k" not in F:
        return 0
    return int(np.sum((F["k"][1:-1] <= 0) | (F["p"][1:-1] <= 0)))


def jacobian(P, F, g):
    """b1d.Problem.jacobian with central differences; only the step of k, p and nt differs (see the top)."""
    n, nv = P.n, P.nv
    idx = np.arange(n)
    rows, cols, vals = [], [], []
    for v, name in enumerate(P.names):
        f = F[name]
        typ = max(np.max(np.abs(f)), 1.0 if name in ("u", "w", "th") else 1e-12)
        if name in ("k", "p", "nt"):
            a = np.abs(f)
            near = np.maximum(a, np.maximum(np.r_[a[1:], a[-1]], np.r_[a[0], a[:-1]]))
            h = 1e-7 * near + 1e-30
        else:
            h = 1e-7 * (np.abs(f) + 1e-3 * typ + 1e-30)
        for c in range(5):
            sel = idx[c::5]
            f1, f2 = f.copy(), f.copy()
            f1[sel] += h[sel]
            f2[sel] -= h[sel]
            hh = f1 - f2
            dR = P.residual(dict(F, **{name: f1}), g) - P.residual(dict(F, **{name: f2}), g)
            for off in (-2, -1, 0, 1, 2):
                i = sel + off
                ok = (i >= 0) & (i < n)
                i, j = i[ok], sel[ok]
                for w in range(nv):
                    rows.append(i * nv + w)
                    cols.append(j * nv + v)
                    vals.append(dR[i, w] / hh[j])
    N = n * nv
    cons = P.constraints(F, g)
    for q, gn in enumerate(P.gnames):
        hg = 1e-7 * (abs(g[gn]) + 1e-6)
        col = (P.residual(F, dict(g, **{gn: g[gn] + hg})) - P.residual(F, dict(g, **{gn: g[gn] - hg}))).ravel() / (2 * hg)
        nz = np.nonzero(col)[0]
        rows.append(nz)
        cols.append(np.full(nz.size, N + q))
        vals.append(col[nz])
    for p, (_, der) in enumerate(cons):
        for name, dv in der.items():
            if name in P.gnames:
                rows.append(np.array([N + p]))
                cols.append(np.array([N + P.gnames.index(name)]))
                vals.append(np.array([dv]))
            else:
                rows.append(np.full(n, N + p))
                cols.append(idx * nv + P.names.index(name))
                vals.append(dv)
    M = N + len(P.gnames)
    J = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(M, M))
    return J, np.array([c for c, _ in cons])


def correction(sol):
    P = sol.prob
    n, nv = P.n, P.nv
    F, g = {k: v.copy() for k, v in sol.F.items()}, dict(sol.g)
    R = P.residual(F, g)
    J, cons = jacobian(P, F, g)
    try:
        delta = splu((-J).tocsc()).solve(np.r_[R.ravel(), cons])
    except RuntimeError:
        return math.inf, None
    diag, big = J.diagonal(), 0.0
    for v, name in enumerate(P.names):
        value = np.where(diag[v: n * nv: nv] != -1.0, np.abs(delta[v: n * nv: nv]) / b1d.node_scale(P, F, name), 0.0)
        big = max(big, float(np.max(value)))
        F[name] = F[name] + delta[v: n * nv: nv]
    for q, gn in enumerate(P.gnames):
        g[gn] = g[gn] + delta[n * nv + q]
    return big, b1d.Solution(P, F, g, sol.converged, sol.iterations, sol.tol, dict(sol.extra))


def shifts(sol, moved, inertial):
    case, group = CASE["case"], CASE["group"]
    lim = rows_map.limits(group)
    if case["flow"] == "rough_channel":
        a, b = b1d.velocity_measure(case, sol), b1d.velocity_measure(case, moved)
        return max(abs(a - b) / lim[rows_map.quantity_key(r)](CASE["scored"][rows_map.quantity_key(r)]) for r in group)
    a, b = b1d.outputs(case, sol, inertial), b1d.outputs(case, moved, inertial)
    return max(abs(a[q] - b[q]) / lim[q](a[q]) for q in (rows_map.quantity_key(r) for r in group))


def place(sol, name, i):
    P, F, g = sol.prob, sol.F, sol.g
    T, gross, _, _ = terms(P, F, g)[name]
    r = P.residual(F, g)[i, P.names.index(name)]
    big = max(abs(t[i]) for t in T)
    tau = sol.wall_tau(P.su.mom[0])
    near = 0 if (P.su.bc[0] in ("wall", "free")) and (P.x[i] - P.su.x0 <= P.su.x1 - P.x[i] or P.su.bc[1] not in ("wall", "free")) else 1
    rho, mu = P.properties(F, g)
    yplus = P.d[i] * math.sqrt(abs(tau[near]) * rho[i]) / mu[i]
    three = [j for j in (i - 1, i, i + 1) if 0 <= j < P.n]
    labels = []
    if P.model == "sst":
        S, W = P.rates(F)
        mut, aux = P.eddy(F, rho, mu, S, W)
        F1, k, om = aux["F1"], F["k"], aux["om"]
        if 0.01 < F1[i] < 0.99 or np.ptp(F1[three]) > 0.01:
            labels.append("blend")
        stress = mut < rho * k / om * (1 - 1e-12)
        prod = mut * W**2 > 20 * b1d.BSTAR * rho * om * k
        floor = 2 * rho * b1d.SW2 * aux["kdw"] / om <= 1e-20
        if any(len(set(m[three].tolist())) > 1 for m in (stress, prod, floor)):
            labels.append("limiter")
        d = np.maximum(P.d, 1e-30)
        sk = np.sqrt(np.maximum(k, 0.0)) / (b1d.BSTAR * om * d)
        vs = 500 * mu / rho / (d**2 * om)
        CD = np.maximum(2 * rho * b1d.SW2 * aux["kdw"] / om, 1e-20)
        inner = sk > vs
        outer = np.maximum(sk, vs) > 4 * rho * b1d.SW2 * k / (CD * d**2)
        if any(len(set(m[three].tolist())) > 1 for m in (inner, outer)):
            labels.append("argument")
    if "k" in F and F["k"][i] < 1e-8 * np.max(F["k"]):
        labels.append("freestream")
    if abs(r) < 1e4 * EPS * gross[i]:
        labels.append("roundoff")
    parts = " ".join(f"{t[i] / big:+.3f}" for t in T) if big > 0 else "all zero"
    return (f"x {P.x[i]:9.3e} d {P.d[i]:9.3e} y+ {yplus:9.3e} {','.join(labels) or 'other':24s} terms [{parts}] "
            f"R/largest {r / (big + 1e-300):+.1e}")


def measured(su, model, n, mult=1.0, tol=1e-8, guess=None):
    sol = B.SOLVE(su, model, n, mult, tol, guess)
    gap = su.__dict__.get("constraint") == "gapmean"
    if sol.converged:
        CHECKED.append(dict(n=n, tol=tol, start=1 if mult == 1.0 else 2, inertial=B.STATE["inertial"], gap=gap,
                            bad=invalid_nodes(sol), printed=False))
    if sol.converged and not gap:
        res = local_residual(sol)
        name, rel, _, node, _, _ = worst(res)
        if max(rel, res["constraint"]) > B.CRITERION:
            inertial = B.STATE["inertial"]
            corr, moved = correction(sol)
            shift = math.inf if moved is None else shifts(sol, moved, inertial)
            after = math.inf if moved is None else worst(local_residual(moved))[1]
            FOUND.append(dict(n=n, tol=tol, start=1 if mult == 1.0 else 2, inertial=inertial, rel=max(rel, res["constraint"]),
                              name=name, node=node, glob=res[name][4], corr=corr, shift=shift, after=after,
                              place=place(sol, name, node), bad=CHECKED[-1]["bad"],
                              w=(float(np.max(np.abs(sol.F["w"])) / np.max(np.abs(sol.F["u"])))
                                 if inertial and "w" in sol.F and "u" in sol.F else None)))
            CHECKED[-1]["printed"] = True
    return sol


def job(args):
    model, index, own = args
    np.seterr(all="ignore")
    rec = B.record(model, index)
    cases, _ = B.cases_at(rec["provenance"]["commit"])
    case, group = cases[index]
    if own:
        case = dict(case, utau=C.own_start(case, group[0]))
    CASE.update(case=case, group=group, scored={})
    for row in group:                                         # only the size of the limit: rough channel
        q = rows_map.quantity_key(row)
        for st in rec["rows"][row["row_id"]]["solves"].get("rough", {}).get("starts", []):
            if "values" in st and "smooth" in rec["rows"][row["row_id"]]["solves"]:
                smooth = rec["rows"][row["row_id"]]["solves"]["smooth"]["starts"][st["start"] - 1]
                if "values" in smooth:
                    CASE["scored"][q] = smooth["values"][1] - st["values"][1]
    FOUND.clear()
    CHECKED.clear()
    B.measured = measured                                      # solve_part takes the hook from its module
    got = B.solve_part(case, group, model)
    entries = [got[r["row_id"]] for r in group]
    ids = " ".join(r["row_id"] for r in group)
    where = ids + (" [own-wall start]" if own else "")
    found = [dict(x, kind=B.kind(x, entries), model=model, ids=where, sst_place=model == "sst") for x in FOUND]
    seen = [dict(x, kind="gap mean" if x["gap"] else B.kind(x, entries), model=model, ids=where) for x in CHECKED]
    return found, seen


def main():
    cases, _ = B.cases_at(B.record("sa", 0)["provenance"]["commit"])
    where = {" ".join(r["row_id"] for r in g): i for i, (_, g) in enumerate(cases)}
    text = (ROOT / "validation" / "turbmom_b1d_residual_b.log").read_text()
    jobs = set()
    for line in text.split("coarse grids included:\n")[1].splitlines():
        m = re.match(r"\s*\S+\s+(\S+)\s.* d +\S+ +(.*)$", line)
        jobs.add((m.group(1), where[m.group(2).strip()], False))
    jobs.add(("sst", where["cp_corenflos.Retau_fixed.intermediate_type"], True))
    jobs = sorted(jobs, key=lambda j: (("sa", "kw", "sst").index(j[0]), j[1], j[2]))
    print(f"B1D second look at every solve above {B.CRITERION:.0e} (parts B and C)" + solver_tag())
    every, seen = [], []
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 3) as pool:
        for found, checked in pool.imap(job, jobs, chunksize=1):
            for x in found:
                harmless = x["glob"] <= 1e-4 and x["shift"] <= 0.01
                print(f"{x['model']:3s} {x['kind']:8s} n {x['n']:5d} start {x['start']} {x['name']:2s} node {x['node']:5d} "
                      f"rel {x['rel']:7.1e} glob {x['glob']:7.1e} corr {x['corr']:7.1e} shift/limit {x['shift']:7.1e} rel after "
                      f"{x['after']:7.1e} {word(x['bad'], harmless)}  {x['ids']}", flush=True)
                if x["kind"] == "side" or (x["kind"] == "finer" and x["model"] == "sst"):
                    print("      " + x["place"])
                if x["w"] is not None:
                    print(f"      max|w|/max|u| {x['w']:.1e}"
                          + (": w is zero to rounding, the w measure is undefined" if x["w"] < W_IS_ZERO else ""))
                x["harmless"] = harmless
            every += found
            for x in checked:
                if x["bad"] and not x["printed"]:        # below the criterion, so no line above
                    print(f"{x['model']:3s} {x['kind']:8s} n {x['n']:5d} start {x['start']} below the criterion, "
                          f"INVALID STATE  {x['ids']}", flush=True)
            seen += checked
    print(f"solves {len(every)}; harmless {sum(x['harmless'] for x in every)}")
    for k in ("accepted", "check", "finer", "side", "coarse"):
        some = [x for x in every if x["kind"] == k]
        if some:
            print(f"{k:8s} {len(some):4d}  largest glob {max(x['glob'] for x in some):7.1e}  largest shift/limit "
                  f"{max(x['shift'] for x in some):7.1e}  largest corr {max(x['corr'] for x in some):7.1e}  not harmless "
                  f"{sum(not x['harmless'] for x in some)}")
    print("added after the ruling: converged solves with k <= 0 or the omega variable <= 0 at an interior node")
    for k in KINDS:
        some = [x for x in seen if x["kind"] == k]
        print(f"  {k:8s} {sum(bool(x['bad']) for x in some):4d} of {len(some)}")
    print(f"  all      {sum(bool(x['bad']) for x in seen):4d} of {len(seen)}; invalid among the solves called harmless "
          f"above: {sum(bool(x['bad']) and x['harmless'] for x in every)}")
    print("  invalid by intervals: " + (", ".join(f"{n}: {sum(bool(x['bad']) and x['n'] == n for x in seen)}" for n in
                                                  sorted({x["n"] for x in seen if x["bad"]})) or "none"))


def word(bad, harmless):
    old = "harmless" if harmless else "NOT HARMLESS"
    return f"INVALID STATE (old measures: {old})" if bad else old


if __name__ == "__main__":
    main()
