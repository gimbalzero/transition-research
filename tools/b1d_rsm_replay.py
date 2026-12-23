#!/usr/bin/env python3
"""Residual replay of parts of the SSG/LRR-omega column that are already written: each is solved again at the commit its
record names, to measure what the record cannot show. A check, not a new attempt: it writes to its own directory and
list, both labelled "residual replay", and cannot replace a record.

    python tools/b1d_rsm_replay.py --checkout DIR --record FILE --save DIR --list FILE

Printed and listed, per part, and nothing else: whether the replay's rows equal the sealed record's in every field
(provenance and times lie outside the rows), the number of converged (accepted and check) solves, the largest scaled
node residual over them, and the number of non-positive omega^(-1/2) or normal-stress node values over every state.
No value, status, error text or row comparison is shown. Residual: |R| / (|J| |q|) per node and equation
(validation/turbmom_b1d_ssglrr_node_residual.py); 1e-6 or more is reported, stated before the first part
(baseline_rsm.md section 22).

The permission of the launch is asked for as in the runner (R.require_permission), with its own file (B1D_SCORED_RUN)
naming this checkout, its commit and the directory of --save. The solves go through tools/b1d_rsm_saved.py, so that a
restart repeats none of the finished ones.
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

HERE = Path(__file__).resolve().parent
RUNNERS = {"tools/b1d_rsm_rows.py": "b1d_rsm_rows", "tools/b1d_rsm_other.py": "b1d_rsm_other",
           "tools/b1d_rsm_walls.py": "b1d_rsm_walls", "tools/b1d_rsm_walls_add.py": "b1d_rsm_walls_add",
           "tools/b1d_rsm_layers.py": "b1d_rsm_layers"}
tally = dict(solves=0, residual=0.0, bad=0, zero=0.0)

SYMMETRY_WORDING = """**Symmetry-zero components.** These are fixed by the case's inputs, never by a computed value:
- plane flows with no spanwise wall velocity: U_z, R_xz, R_yz;
- cylindrical flows with no frame rotation, no azimuthal drive and no azimuthal wall velocity: U_θ, R_rθ, R_θz;
- cylindrical flows with no axial drive and no axial wall velocity: U_z, R_rz, R_θz;
- every other case, the rotating pipe included, and the sink and supersonic solvers: none.

For these components, on every converged solve of every part, the node-residual and Newton-correction tests are replaced by one test: their largest absolute value is at most 1e-12 of the largest velocity (for a velocity) or of the largest normal stress (for a stress). A larger value means "not solved, or symmetry broken"; the part is then reported and judged. Every other component keeps the 1e-6 line and, above it, both conditions of the first reading, unchanged."""


def symmetry_zero(case):
    """the columns that are zero by the case's inputs (SYMMETRY_WORDING); columns: 0, 1 velocities, 2-4 normal stresses,
    5-7 shear stresses. Plane: U_x, U_z, ..., R_xy, R_xz, R_yz. Cylindrical: U_theta, U_z, ..., R_r-theta, R_rz,
    R_theta-z. `case` None (sink and supersonic): none."""
    if case is None:
        return ()
    constrained = None if case.constraint is None else case.constraint[1]
    if case.geom != "cyl":
        return (1, 6, 7) if case.Ulo[1] == 0 and case.Uhi[1] == 0 else ()
    if case.omega == 0 and case.K == 0 and case.drive != "K" and case.Ulo[0] == 0 and case.Uhi[0] == 0:
        return (0, 5, 7)
    if case.f == 0 and constrained != 1 and case.Ulo[1] == 0 and case.Uhi[1] == 0:
        return (1, 6, 7)
    return ()


def node_residual(prob, q):
    sc = prob.scales() if hasattr(prob, "scales") else prob.scale(q)
    r = prob.residual(q)
    size = (abs(prob.jacobian(q, r, sc)) @ np.abs(q).ravel()).reshape(q.shape)
    top = size.max(axis=0)
    used = (size > 1e-12 * top) & (top > 0)
    with np.errstate(all="ignore"):
        rel = np.where(used, np.abs(r) / size, 0.0)
    zero = symmetry_zero(getattr(prob, "case", None))
    if zero:                                                   # their own test instead of the residual's
        family = {j: np.abs(q[:, :2]).max() if j < 2 else np.abs(q[:, 2:5]).max() for j in zero}
        tally["zero"] = max(tally["zero"], max(float(np.abs(q[:, j]).max() / family[j]) for j in zero))
        rel[:, list(zero)] = 0.0
    return float(rel.max())


def measure(cls, name, normal, s, solve):
    real = getattr(cls, name)

    def wrapped(self, *a, **kw):
        out = real(self, *a, **kw)
        q = out[0] if solve else out
        tally["bad"] += int(np.sum(~(np.c_[q[:, normal], q[:, s]] > 0)))
        if solve and out[1]["converged"]:
            tally["solves"] += 1
            tally["residual"] = max(tally["residual"], node_residual(self, q))
        return out

    setattr(cls, name, wrapped)


def instrument(checkout, R):
    m = R.load(checkout, "b1d_ssglrr")
    layers = R.load(checkout, "b1d_ssglrr_layers")
    measure(m.Solver, "_limit", [2, 3, 4], m.S, False)
    for name in ("solve", "march"):
        measure(m.Solver, name, [2, 3, 4], m.S, True)
        measure(layers.Problem, name, [1, 2, 3], 5, True)
    for cls in (layers.Sink, layers.Compressible):
        measure(cls, "limit", [1, 2, 3], 5, False)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for name in ("checkout", "record", "save", "list"):
        ap.add_argument(f"--{name}", required=True)
    args = ap.parse_args(argv)
    checkout = Path(args.checkout).resolve()
    record = json.loads(Path(args.record).read_text(encoding="utf-8"))
    index = int(Path(args.record).stem.split("_")[-1])
    sys.path.insert(0, str(checkout / "tools"))
    saved = importlib.util.spec_from_file_location("b1d_rsm_saved", HERE / "b1d_rsm_saved.py")
    W = importlib.util.module_from_spec(saved)
    saved.loader.exec_module(W)
    name = RUNNERS[record["provenance"]["script"]]
    W.install(checkout, Path(args.save).resolve())
    R = importlib.import_module("b1d_run_rows")
    runner = importlib.import_module(name)
    T = importlib.import_module("b1d_rsm_rows")
    if not Path(runner.__file__).resolve().is_relative_to(checkout):
        raise SystemExit("refused: the runner does not come from the checkout")
    if name != "b1d_rsm_rows":
        runner.install()
    head = T.provenance()
    for key in ("commit", "source_sha256", "tool_sha256"):
        if head[key] != record["provenance"][key]:
            raise SystemExit(f"refused: the checkout's {key} is not the record's")
    rows = T.the_rows(True)
    case, group = T.cases(rows)[index]
    ids = [r["row_id"] for r in group]
    if sorted(ids) != sorted(record["rows"]):
        raise SystemExit("refused: the part's rows are not the record's")
    R.require_permission(SimpleNamespace(out=str(Path(args.save).resolve())), [T.MODEL], ids, rows)
    instrument(checkout, R)
    result = dict(label="residual replay", runner=name, part=index, commit=head["commit"][:8])
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            solved = T.solve_case(case, group, log=None)

        def text(x):
            return json.dumps(json.loads(json.dumps(x)), sort_keys=True)

        result["identical"] = "yes" if text(solved) == text(record["rows"]) else "no"
    except Exception as exc:                                       # the class only: a message may hold values
        result["identical"] = f"not finished ({type(exc).__name__})"
    result.update(converged_solves=tally["solves"], largest_node_residual=float(f"{tally['residual']:.1e}"),
                  nonpositive_nodes=tally["bad"], symmetry_zero_largest=float(f"{tally['zero']:.1e}"),
                  symmetry_reading=True)
    with open(args.list, "a", encoding="utf-8") as out:
        out.write(json.dumps(result, sort_keys=True) + "\n")
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
