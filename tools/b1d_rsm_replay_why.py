#!/usr/bin/env python3
"""The accepted solves of a replayed part whose node residual is above 1e-6 (baseline_rsm.md section 22): which solve,
where, how large the term is there, what one full Newton step would still change node by node, and by what percentage the
row's quantity moves if the solve is continued. The reading was fixed on the page before this was run. No value of a
quantity, profile or friction is printed.

    python tools/b1d_rsm_replay_why.py --checkout DIR --record FILE --save DIR --list FILE

Same checkout, permission file and saved solves as the replay (tools/b1d_rsm_replay.py). Wall flows; with the runner
of the sink and supersonic parts, look_layers.
"""
from __future__ import annotations

import argparse
import contextlib
import importlib
import importlib.util
import io
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.sparse import bmat, csc_matrix
from scipy.sparse.linalg import splu

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("b1d_rsm_replay_tool", HERE / "b1d_rsm_replay.py")
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)
NAMES = ("U", "W", "R11", "R22", "R33", "R12", "R13", "R23", "s")
LINE = 1e-6
found, context = [], dict(start=None, flow=None)


def jacobian(sol, q):
    """central differences, the same colouring as the solver's."""
    n, nv = sol.n, q.shape[1]
    h = 1e-6 * np.maximum(np.abs(q), sol.scales())
    data = np.zeros((n, 5, nv, nv))
    for color in range(5):
        cells = np.arange(color, n, 5)
        for v in range(nv):
            up, dn = q.copy(), q.copy()
            up[cells, v] += h[cells, v]
            dn[cells, v] -= h[cells, v]
            dr = 0.5 * (sol.residual(up) - sol.residual(dn))
            for off in (-2, -1, 0, 1, 2):
                rows = cells - off
                ok = (rows >= 0) & (rows < n)
                data[rows[ok], off + 2, :, v] = dr[rows[ok]] / h[cells[ok], v][:, None]
    i = np.arange(n)[:, None, None, None]
    off = np.arange(-2, 3)[None, :, None, None]
    rows = np.broadcast_to(i * nv + np.arange(nv)[None, None, :, None], data.shape)
    cols = np.broadcast_to((i + off) * nv + np.arange(nv)[None, None, None, :], data.shape)
    ok = (cols >= 0) & (cols < n * nv) & (data != 0)
    return csc_matrix((data[ok], (rows[ok], cols[ok])), shape=(n * nv, n * nv))


def newton_step(sol, q):
    """(dq, step of the driving value): the full, unlimited Newton step, the constraint bordered in."""
    J = jacobian(sol, q)
    r = sol.residual(q)
    empty = np.asarray(abs(J).sum(axis=1)).ravel() == 0          # an unknown the flow does not have
    J = J - csc_matrix((empty.astype(float), (np.arange(q.size), np.arange(q.size))), shape=J.shape)
    if sol.case.constraint is None:
        return (-splu(J.tocsc()).solve(r.ravel())).reshape(q.shape), 0.0
    value, grad = sol.measure(q)
    col = sol.drive_column(q, r).ravel()
    A = bmat([[J, col[:, None]], [csc_matrix(grad.ravel()[None, :]), None]]).tocsc()
    full = splu(A).solve(-np.r_[r.ravel(), value - sol.case.constraint[2]])
    return full[:-1].reshape(q.shape), float(full[-1])


def look(sol, q, method, tol, outputs):
    r = sol.residual(q)
    size = (abs(sol.jacobian(q, r, sol.scales())) @ np.abs(q).ravel()).reshape(q.shape)
    top = size.max(axis=0)
    used = (size > 1e-12 * top) & (top > 0)
    with np.errstate(all="ignore"):
        rel = np.where(used, np.abs(r) / size, 0.0)
    zero = list(P.symmetry_zero(sol.case))                      # their own test (SYMMETRY_WORDING)
    rel[:, zero] = 0.0
    if rel.max() <= LINE:
        return
    entry = dict(method=method, tol=tol, start=context["start"], cells=sol.n, equations={})
    for j in np.unique(np.nonzero(rel > LINE)[1]):
        bad = np.nonzero(rel[:, j] > LINE)[0]
        i = bad[np.argmax(rel[bad, j])]
        entry["equations"][NAMES[j]] = dict(
            nodes_above=int(bad.size), worst_node=int(i), residual=float("%.1e" % rel[i, j]),
            term_over_column=float("%.1e" % (size[i, j] / top[j])),
            R_over_column=float("%.1e" % (np.abs(r[bad, j]).max() / top[j])))
    dq, _ = newton_step(sol, q)
    with np.errstate(all="ignore"):
        move = np.where(dq == 0, 0.0, np.abs(dq) / np.abs(q))
    entry["newton_dq_over_q"] = {NAMES[j]: [float("%.1e" % move[:, j].max()), int(np.argmax(move[:, j]))]
                                 for j in range(q.shape[1]) if move[:, j].max() > 0}
    move[:, zero] = 0.0
    worst_r = max(e["R_over_column"] for e in entry["equations"].values())
    entry["artefact_by_the_fixed_reading"] = bool(worst_r <= 1e-9 and move.max() <= 1e-6)
    # how large each moving component is at all, over its family: velocities over the larger velocity column, stresses
    # over the largest normal stress (a ratio, not a profile)
    velocity, normal = np.abs(q[:, :2]).max(), np.abs(q[:, 2:5]).max()
    entry["largest_over_its_family"] = {NAMES[j]: float("%.1e" % (np.abs(q[:, j]).max() / (velocity if j < 2 else normal)))
                                        for j in (0, 1, 5, 6, 7)}
    entry["quantity_change_percent"] = continued(sol, q, outputs)
    found.append(entry)


def continued(sol, q, outputs):
    """full Newton steps until no unknown moves by more than 1e-10 (on the solver's own scales); {quantity: percent}."""
    old = None if sol.case.constraint is None else sol.get_drive()
    before = outputs(context["flow"], sol, q)
    x, reached = q.copy(), False
    for _ in range(40):
        dq, drive = newton_step(sol, x)
        x = x + dq
        if old is not None:
            sol.set_drive(sol.get_drive() + drive)
        if not np.all(np.isfinite(x)):
            break
        if np.max(np.abs(dq) / (np.abs(x) + 100 * sol.scales())) < 1e-10:
            reached = True
            break
    after = outputs(context["flow"], sol, x) if reached else None
    positive = reached and bool(np.all(x[:, [2, 3, 4, 8]] > 0))
    if old is not None:
        sol.set_drive(old)
    if not reached:
        return "1e-10 not reached"
    out = {k: float("%.1e" % (100 * (after[k] / before[k] - 1))) for k in before}
    return out if positive else dict(out, note="the continued state has a non-positive node")


def look_layers(prob, q, method, tol, mine):
    """the same reading for the sink and supersonic solvers (no symmetry-zero component)."""
    r = prob.residual(q)
    size = (abs(prob.jacobian(q, r, prob.scale(q))) @ np.abs(q).ravel()).reshape(q.shape)
    top = size.max(axis=0)
    used = (size > 1e-12 * top) & (top > 0)
    with np.errstate(all="ignore"):
        rel = np.where(used, np.abs(r) / size, 0.0)
    if rel.max() <= LINE:
        return
    names = ("u", "R11", "R22", "R33", "R12", "s", "theta")
    entry = dict(method=method, tol=tol, start=context["start"], cells=prob.n, equations={})
    for j in np.unique(np.nonzero(rel > LINE)[1]):
        bad = np.nonzero(rel[:, j] > LINE)[0]
        i = bad[np.argmax(rel[bad, j])]
        entry["equations"][names[j]] = dict(
            nodes_above=int(bad.size), worst_node=int(i), residual=float("%.1e" % rel[i, j]),
            term_over_column=float("%.1e" % (size[i, j] / top[j])),
            R_over_column=float("%.1e" % (np.abs(r[bad, j]).max() / top[j])))

    def full(x, g):
        """one full, unlimited Newton step with central differences: (new field, new globals)."""
        _, x1, g1 = mine.correction(SimpleNamespace(prob=prob, q=x, g=g))
        return x1, g1

    keep = prob.g.copy()
    x1, g1 = full(q, keep)
    dq = x1 - q
    with np.errstate(all="ignore"):
        move = np.where(dq == 0, 0.0, np.abs(dq) / np.abs(q))
    entry["newton_dq_over_q"] = {names[j]: [float("%.1e" % move[:, j].max()), int(np.argmax(move[:, j]))]
                                 for j in range(q.shape[1]) if move[:, j].max() > 0}
    worst_r = max(e["R_over_column"] for e in entry["equations"].values())
    entry["artefact_by_the_fixed_reading"] = bool(worst_r <= 1e-9 and move.max() <= 1e-6)
    before, x, g, reached = mine.outputs(prob, q), q.copy(), keep.copy(), False
    for _ in range(40):
        x1, g1 = full(x, g)
        if x1 is None or not np.all(np.isfinite(x1)):
            break
        step = np.max(np.abs(x1 - x) / (np.abs(x1) + 100 * prob.scale(x1)))
        x, g = x1, g1
        if step < 1e-10:
            reached = True
            break
    if reached:
        prob.g = g
        after = mine.outputs(prob, x)
        entry["quantity_change_percent"] = {k: float("%.1e" % (100 * (after[k] / before[k] - 1))) for k in before}
        if not np.all(x[:, [1, 2, 3, 5]] > 0):
            entry["quantity_change_percent"]["note"] = "the continued state has a non-positive node"
    else:
        entry["quantity_change_percent"] = "1e-10 not reached"
    prob.g = keep
    found.append(entry)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for name in ("checkout", "record", "save", "list"):
        ap.add_argument(f"--{name}", required=True)
    args = ap.parse_args(argv)
    checkout = Path(args.checkout).resolve()
    record = json.loads(Path(args.record).read_text(encoding="utf-8"))
    index = int(Path(args.record).stem.split("_")[-1])
    sys.path.insert(0, str(checkout / "tools"))
    s = importlib.util.spec_from_file_location("b1d_rsm_saved", HERE / "b1d_rsm_saved.py")
    W = importlib.util.module_from_spec(s)
    s.loader.exec_module(W)
    name = P.RUNNERS[record["provenance"]["script"]]
    W.install(checkout, Path(args.save).resolve())
    R = importlib.import_module("b1d_run_rows")
    runner = importlib.import_module(name)
    T = importlib.import_module("b1d_rsm_rows")
    if name != "b1d_rsm_rows":
        runner.install()
    head = T.provenance()
    assert all(head[k] == record["provenance"][k] for k in ("commit", "source_sha256", "tool_sha256"))
    rows = T.the_rows(True)
    case, group = T.cases(rows)[index]
    R.require_permission(SimpleNamespace(out=str(Path(args.save).resolve())), [T.MODEL], [r["row_id"] for r in group],
                         rows)
    layers = name == "b1d_rsm_layers"
    m = R.load(checkout, "b1d_ssglrr_layers" if layers else "b1d_ssglrr")
    mine = R.load(checkout, "b1d_ssglrr_layer_rows" if layers else "b1d_ssglrr_rows")
    real_start = mine.start_run

    def start_run(*a, **kw):
        flow, factor = (a[0]["flow"], a[1]) if layers else (a[0], a[2])
        context.update(start=1 if factor == 1 else 2, flow=flow)
        return real_start(*a, **kw)

    mine.start_run = start_run
    for method in ("solve", "march"):
        cls = m.Problem if layers else m.Solver
        real = getattr(cls, method)

        def wrapped(self, q=None, *a, _real=real, _method=method, **kw):
            out, info = _real(self, q, *a, **kw)
            if info["converged"]:
                if layers:
                    look_layers(self, out, _method, kw.get("tol", 1e-9), mine)
                else:
                    look(self, out, _method, kw.get("tol", 1e-9), mine.outputs)
            return out, info

        setattr(cls, method, wrapped)
    with contextlib.redirect_stdout(io.StringIO()):
        T.solve_case(case, group, log=None)
    pairs = sorted({n for row in record["rows"].values() for st in row["solves"]["main"]["starts"]
                    for n in st.get("grids", [])})
    for e in found:
        e["role"] = ("the record rests on it" if e["method"] == "solve" and e["tol"] == 1e-7 and e["cells"] in pairs
                     else "a check or a state on the way")
    result = dict(label="residual replay diagnosis", runner=name, part=index, commit=head["commit"][:8],
                  accepted_pair_cells=pairs, solves_above_the_line=found)
    with open(args.list, "a", encoding="utf-8") as out:
        out.write(json.dumps(result, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
