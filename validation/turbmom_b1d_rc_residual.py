"""S-A-RC / SST-VRC: do the solves the solver calls converged satisfy their equations?  OFF the rows.

"The change is small" can pass while an equation is unsolved, where k is smaller than the finite-difference step
(turbmom_b1d_residual_a on the frozen solver).  Cases: a rotating channel at moderate (Ro 1.0) and strong (Ro 2.2)
rotation, a rotating pipe and a curved channel; both columns, both starts, grids 200 to 3200, each continued from the one
before, tolerance 1e-7 as in the side run.  Grids finer than 3200 and the tighter-tolerance check solves are not looked
at.  Per converged solve: the residual of every equation at the solution, without any Jacobian
(turbmom_b1d_residual_common, a verbatim copy of the file at dc4995f, with the correction's own extra term added to the
production term): `rel` over the largest term at that node, `glob` over the equation's largest term anywhere; and
`shift`, how far one full correction with a node-relative step (the Jacobian of turbmom_b1d_residual_d) moves a scored
quantity, in units of its step-2 limit.

CRITERION, fixed before this script was run, taken unchanged from parts B and D of the frozen solver's check:
  a converged solve is solved when rel <= 1e-4 and shift <= 0.01;
  one with rel > 1e-4 is harmless only if glob <= 1e-4 and shift <= 0.01;
  PASS when every converged solve is solved or harmless.  A grid that does not converge is listed and not judged.
No value of a row is printed and no row is solved.  The node of the worst residual is not printed, and the unknown only
where rel > 1e-4: at round-off level both differ from one processor to another.

ADDED AFTER THE RULING (judge/b1d_class_logs_ke_residual_d.md, B1 and B3; the construction, words and limits of
turbmom_b1d_residual_d), with the criterion and every number above unchanged:
  invalid   on EVERY converged solve: interior nodes with k <= 0 or the omega variable (phi) <= 0.  Such a solve is no
            solution of the model; its line reads "INVALID STATE" where the word of the measures stood, and keeps that
            word beside it.  Totals are printed, also when zero.
  w         a solve above the criterion that has a w equation prints max|w| / max|u|.  Where w is zero to rounding
            (ratio below 1e-12) the relative measure of the w equation is 0/0 and undefined; the old word and count stay.
Also asked (a count, no word): interior nodes with nu~ < 0 on every converged S-A solve.  For an S-A solve above the
criterion in nt: how large nu~ is at that node against its largest value, and its distance from the wall.

THE TEXT OF A 0/0 LINE (judge/b1d_rc_residual.md, C1 to C5; no criterion, limit, word or count changes).  Only where
max|w| / max|u| < 1e-12 and w is the worst equation: its rel and glob are not printed, the same line gives rel, glob and
the word for the OTHER equations under the same limits, and corr, shift, the ratio and the old word stay.  The largest
values of the summary cover defined measures only and say how many w measures were left out.  The raw rel and glob left
out are written to turbmom_b1d_rc_residual_raw.<class>.txt beside this script, one file per processor class.
"""
import math
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np  # noqa: E402
import scipy.sparse as sp  # noqa: E402
from scipy.sparse.linalg import splu  # noqa: E402

import turbmom_b1d_residual_common as common  # noqa: E402
from turbmom import b1d, b1d_rc, b1d_rows_map as rows_map  # noqa: E402
from turbmom_b1d_rc_common import CASES, assert_not_a_row  # noqa: E402
from turbmom_b1d_rc_runcase import stand_ins  # noqa: E402
from turbmom_b1d_solver_common import solver_tag  # noqa: E402

sys.path.insert(0, str(ROOT / "tools"))
from verify_logs import machine_class  # noqa: E402

RAW = "validation/turbmom_b1d_rc_residual_raw.{}.txt"

MINE = dict(channel_moderate=CASES["rotating_channel"], channel_strong=dict(CASES["rotating_channel"], Ro=2.2),
            pipe=CASES["rotating_pipe"], curved=CASES["curved_channel"])
for _c in MINE.values():
    assert_not_a_row(_c)
GRIDS = (200, 400, 800, 1600, 3200)
PRODUCTION = dict(nt=1, k=1, p=2)                      # where the production term stands in common.terms
TERMS = common.terms


def terms_rc(P, F, g):
    """common.terms of the base model, with what the correction adds put into the production term."""
    out = TERMS(P, F, g)
    extra = P.residual(F, g) - b1d_rc._Problem.residual(P, F, g)
    for name, i in PRODUCTION.items():
        if name in out:
            T, gross, fixed, flux = out[name]
            add = np.where(fixed, 0.0, extra[:, P.names.index(name)])
            T = T[:i] + [T[i] + add] + T[i + 1:]
            out[name] = (T, gross + np.abs(add), fixed, flux)
    return out


common.terms = terms_rc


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


W_IS_ZERO = 1e-12


def invalid_nodes(sol):
    """interior nodes where k or the omega variable is not positive (the models that have them)."""
    F = sol.F
    if "k" not in F:
        return 0
    return int(np.sum((F["k"][1:-1] <= 0) | (F["p"][1:-1] <= 0)))


def negative_nt(sol):
    """interior nodes with nu~ < 0 (S-A only; None otherwise)."""
    return int(np.sum(sol.F["nt"][1:-1] < 0)) if "nt" in sol.F else None


def word_for(rel, glob, shift):
    """the word of the frozen criterion."""
    if rel <= 1e-4 and shift <= 0.01:
        return "solved"
    return "harmless" if glob <= 1e-4 and shift <= 0.01 else "NOT HARMLESS"


def word_of(bad, old):
    return f"INVALID STATE (old measures: {old})" if bad else old


def job(args):
    name, model, mult = args
    np.seterr(all="ignore")
    case = MINE[name]
    group = stand_ins(case["flow"])
    lim = rows_map.limits(group)
    quantities = [rows_map.quantity_key(r) for r in group]
    head = f"{name:16s} {model:3s} x{mult:<4g}"
    lines, judged, seen, raw = [], [], [], []
    with b1d_rc.corrected():
        run = b1d.CaseRun(case, model, mult, 1e-7)
        for n in GRIDS:
            out = run.level(n)
            if not run.ok or out is None:
                lines.append(f"{head} n {n:5d} not converged")
                continue
            res = common.local_residual(run.sol)
            worst = common.worst(res)
            rel = max(worst[1], res["constraint"])
            glob = max(v[4] for k, v in res.items() if k != "constraint")
            big, moved = correction(run.sol)
            if moved is None:
                shift = math.inf
            else:
                a, b = b1d.outputs(case, run.sol, False), b1d.outputs(case, moved, False)
                shift = max(abs(a[q] - b[q]) / lim[q](a[q]) for q in quantities)
            word = word_for(rel, glob, shift)
            F = run.sol.F
            ratio = (float(np.max(np.abs(F["w"])) / np.max(np.abs(F["u"]))) if "w" in F and "u" in F else None)
            zero_w = ratio is not None and ratio < W_IS_ZERO and worst[0] == "w"
            if zero_w:                                   # the w measure is 0/0: what is defined is the other equations'
                others = [v for k, v in res.items() if k not in ("constraint", "w")]
                rel_o = max(max(v[0] for v in others), res["constraint"])
                glob_o = max(v[4] for v in others)
                judged.append((word, rel_o, glob_o, shift, 1))
                raw.append(f"{head} n {n:5d} w rel {rel:8.1e} glob {glob:8.1e}")
            else:
                judged.append((word, rel, glob, shift, 0))
            bad, neg = invalid_nodes(run.sol), negative_nt(run.sol)
            seen.append((model, bad, neg, word))
            where = f" in {worst[0]}" if rel > 1e-4 else ""     # below that, which unknown is worst is round-off
            if zero_w:
                lines.append(f"{head} n {n:5d} w zero to rounding (max|w|/max|u| {ratio:.1e}), its measure undefined; "
                             f"other equations rel {rel_o:8.1e} glob {glob_o:8.1e} {word_for(rel_o, glob_o, shift)}; "
                             f"corr {big:8.1e} shift/limit {shift:8.1e}; old word {word_of(bad, word)}")
            else:
                lines.append(f"{head} n {n:5d} rel {rel:8.1e}{where} glob {glob:8.1e} corr {big:8.1e} "
                             f"shift/limit {shift:8.1e} {word_of(bad, word)}")
                if rel > 1e-4 and ratio is not None:
                    lines.append(f"      max|w|/max|u| {ratio:.1e}")
            if rel > 1e-4 and worst[0] == "nt":
                i = worst[3]
                lines.append(f"      nu~ at the node / max|nu~| {F['nt'][i] / np.max(np.abs(F['nt'])):.1e}, wall distance "
                             f"{run.sol.prob.d[i]:.2f}, interior nodes with nu~ < 0: {neg}")
    return lines, judged, seen, raw


def main():
    jobs = [(c, m, mult) for c in MINE for m in b1d_rc.MODELS for mult in (1.0, 10.0)]
    print("S-A-RC / SST-VRC off the rows: equation residual of converged solves" + solver_tag("b1d_rc"))
    for name, case in MINE.items():
        print(f"{name:16s} {case}")
    every, seen, raw = [], [], []
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 3) as pool:
        for lines, judged, checked, left in pool.imap(job, jobs, chunksize=1):
            seen += checked
            raw += left
            print("\n".join(lines), flush=True)
            every += judged
    for word in ("solved", "harmless", "NOT HARMLESS"):
        some = [x for x in every if x[0] == word]
        print(f"{word:13s} {len(some):3d}" + (f"  largest rel {max(x[1] for x in some):8.1e}  glob "
              f"{max(x[2] for x in some):8.1e}  shift/limit {max(x[3] for x in some):8.1e}  w measures left out "
              f"{sum(x[4] for x in some)}" if some else ""))
    Path(ROOT / RAW.format(machine_class() or "unknown")).write_text(
        "raw rel and glob of the 0/0 w measures of turbmom_b1d_rc_residual.py, this processor class\n"
        + "".join(x + "\n" for x in raw))
    print("raw values of the measures left out: " + RAW.format("<class>"))
    print("added after the ruling: converged solves with k <= 0 or the omega variable <= 0 at an interior node")
    for model in b1d_rc.MODELS:
        some = [x for x in seen if x[0] == model]
        print(f"  {model:3s} {sum(bool(x[1]) for x in some):4d} of {len(some)}")
    print(f"  invalid among the solves called harmless: {sum(bool(x[1]) and x[3] == 'harmless' for x in seen)}")
    some = [x for x in seen if x[2] is not None]
    print(f"S-A solves with nu~ < 0 at an interior node: {sum(x[2] > 0 for x in some)} of {len(some)}, nodes "
          f"{sum(x[2] for x in some)}")
    print("PASS" if every and not any(x[0] == "NOT HARMLESS" for x in every) else "FAIL")


if __name__ == "__main__":
    main()
