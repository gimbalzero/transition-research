#!/usr/bin/env python3
"""Saved progress for the SSG/LRR-omega runs: every finished solve goes to disk, and a restarted part picks up after the
last one.  The runner and the solvers of the checkout are not changed: their `solve` and `march` are wrapped from outside
in this process, as tools/b1d_run_rows.py's save_solves does for the wall solver.

    python tools/b1d_rsm_saved.py --checkout DIR --save DIR [--runner b1d_rsm_rows] part --index N --out DIR ...

Everything after --runner is the runner's own command line.  A solve is found again by all it is given: the method, the
solver's class, the number of cells, its settings, the starting field, the driving value or globals, and the residual and
scales of that field (which carry the case).  The record names this file and its hash in `provenance.saved_progress`.
A solve cut off in the middle is done again from its start; there is no state saved inside a solve.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import inspect
import os
import pickle
import sys
from pathlib import Path

import numpy as np

count = dict(found=0, solved=0)
on_solve = None                                   # called before each solve that is not on disk (the proof's kill)


def _state(solver):
    """what a solve changes besides returning the field: the driving value, or the global unknowns."""
    case = getattr(solver, "case", None)
    if case is not None:
        return None if case.constraint is None else float(solver.get_drive())
    return solver.g.copy()


def _restore(solver, state):
    if state is None:
        return
    if getattr(solver, "case", None) is not None:
        solver.set_drive(state)
    else:
        solver.g = state.copy()


def _wrap(cls, name, directory, fault):
    real = getattr(cls, name)
    signature = inspect.signature(real)

    def wrapped(self, *args, **kwargs):
        bound = signature.bind(self, *args, **kwargs)
        bound.apply_defaults()
        given = dict(list(bound.arguments.items())[1:])
        if given["q"] is None:
            given["q"] = self.start()
        q = np.array(given["q"], float, order="C")
        key = hashlib.sha256(repr((name, type(self).__name__, self.n,
                                   sorted((k, v) for k, v in given.items() if k != "q"))).encode())
        state = _state(self)
        constraint = getattr(getattr(self, "case", None), "constraint", None)
        with np.errstate(all="ignore"):
            scales = self.scales() if hasattr(self, "scales") else self.scale(q)
            for part in (q, np.asarray(self.residual(q)), np.asarray(scales, float)):
                key.update(part.tobytes())
        key.update(repr((constraint, None if state is None else np.asarray(state).tobytes())).encode())
        path = directory / f"{key.hexdigest()}.pkl"
        try:
            if path.exists():
                digest, data = path.read_bytes().split(b"\n", 1)
                if hashlib.sha256(data).hexdigest().encode() != digest:
                    path.unlink()
                    raise fault(f"saved solve {path.name} was damaged; removed, run the part again")
                out, info, after = pickle.loads(data)          # our own file, its hash checked
                _restore(self, after)
                count["found"] += 1
                return out, info
        except OSError as exc:
            raise fault(f"saved solve unreadable: {exc}") from None
        if on_solve:
            on_solve()
        out, info = real(self, **given)
        data = pickle.dumps((out, info, _state(self)))
        try:
            directory.mkdir(parents=True, exist_ok=True)
            tmp = path.with_suffix(".tmp")
            tmp.write_bytes(hashlib.sha256(data).hexdigest().encode() + b"\n" + data)
            os.replace(tmp, path)
        except OSError as exc:
            raise fault(f"solve not saved: {exc}") from None
        count["solved"] += 1
        return out, info

    setattr(cls, name, wrapped)


def install(checkout, directory):
    """wrap the solvers of `checkout`, saving under `directory`."""
    sys.path.insert(0, str(Path(checkout) / "tools"))
    R = importlib.import_module("b1d_run_rows")
    wall = R.load(checkout, "b1d_ssglrr").Solver
    layers = R.load(checkout, "b1d_ssglrr_layers").Problem
    for cls in (wall, layers):
        for name in ("solve", "march"):
            _wrap(cls, name, Path(directory), R.MachineFault)


def stamp():
    return dict(file="tools/b1d_rsm_saved.py", sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--checkout", required=True)
    ap.add_argument("--save", required=True)
    ap.add_argument("--runner", default="b1d_rsm_rows")
    ap.add_argument("rest", nargs=argparse.REMAINDER)
    args = ap.parse_args(argv)
    if args.rest[:1] != ["part"]:
        raise SystemExit("refused: only `part` is run this way (a shard starts its parts in new, unwrapped processes)")
    checkout = Path(args.checkout).resolve()
    install(checkout, Path(args.save).resolve())
    runner = importlib.import_module(args.runner)
    if not Path(runner.__file__).resolve().is_relative_to(checkout):
        raise SystemExit(f"refused: {args.runner} comes from {runner.__file__}, not from the checkout")
    base = importlib.import_module("b1d_rsm_rows")
    if args.runner != "b1d_rsm_rows":
        runner.install()
    before = base.provenance
    base.provenance = lambda: dict(before(), saved_progress=stamp())
    code = base.main(args.rest)
    print(f"saved solves: {count['found']} taken from disk, {count['solved']} solved")
    return code


if __name__ == "__main__":
    sys.exit(main())
