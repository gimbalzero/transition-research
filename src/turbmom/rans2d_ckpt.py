"""Exact checkpoint and resume for rans2d / rans2d_curv runs (owner decision 2026-12-15: long runs resume from their
own checkpoint, through tools/run_resumable.sh).

A run is a solver plus a list of stages. Each stage is (pre, args, post):
    pre(s, drv)        changes settings or the state before the stage's solve (not repeated on a mid-solve resume);
    args(drv)          the keyword arguments of s.solve for this stage, or None for no solve;
    post(s, drv, n)    reads the result (n = iterations returned) into the driver dict drv.
`drv` is a plain dict of driver variables (picklable). The checkpoint file holds the pickled solver (every array of
the iteration state: u, v, p, turbulence scalars, relaxed nu_t, face fluxes, inflow slots, body force, history), the
driver dict, the index of the stage in progress, and, inside a solve, the outer iteration index and the Anderson
history. rans2d_curv's reused LU factor (SuperLU cannot be pickled) is stored as the matrix it factorised and is
refactorised on load; the factorisation is deterministic, so the resumed arithmetic is the uninterrupted one. The
file is written atomically (temporary file, then os.replace) every `every` seconds of wall time inside a solve and at
every stage boundary. When it is written does not touch the arithmetic. Solver.solve(ckpt=None) is the unchanged
code path; this module is only used through that option.

Usage:
    ck = Checkpoint(path)                     # resumes from path if RESUME=1 and the file exists; saves if CKPT=1
    s, drv = run_stages(make_solver, stages, ck)
The bit-identity of interrupted-plus-resumed and uninterrupted runs is checked in
validation/turbmom_sep_resume_check.py.
"""
import os
import pickle
import sys
import time


def _dump_solver(s):
    lu = getattr(s, "_lu", None)
    if getattr(s, "linsolve", None) is not None:
        raise ValueError("rans2d_ckpt: a solver with a custom linsolve (rans2d_fast) has hidden factor state")
    s._lu = None
    try:
        return pickle.dumps((s, lu is not None), protocol=pickle.HIGHEST_PROTOCOL)
    finally:
        s._lu = lu


def _load_solver(blob):
    s, had_lu = pickle.loads(blob)
    if had_lu:
        s._lu = s._factor(s._lu_A)
    return s


class Checkpoint:
    def __init__(self, path, every=300.0, save=None, resume=None):
        self.path = path
        self.every = float(every)
        self.save_on = (os.environ.get("CKPT") == "1") if save is None else save
        resume = (os.environ.get("RESUME") == "1") if resume is None else resume
        self.loaded = None
        if resume and os.path.exists(path):
            with open(path, "rb") as f:
                self.loaded = pickle.load(f)
        self.stage, self.drv, self.pending = 0, {}, None
        self._last = time.time()

    # ---- file
    def _write(self, s, solve_state):
        if not self.save_on:
            return
        d = dict(stage=self.stage, drv=self.drv, solver=_dump_solver(s), solve=solve_state)
        tmp = self.path + ".tmp"
        os.makedirs(os.path.dirname(os.path.abspath(self.path)), exist_ok=True)
        with open(tmp, "wb") as f:
            pickle.dump(d, f, protocol=pickle.HIGHEST_PROTOCOL)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, self.path)
        self._last = time.time()

    # ---- hooks called by Solver.solve(ckpt=self)
    def enter(self, s):
        r, self.pending = self.pending, None
        return r

    def due(self, it):
        return time.time() - self._last >= self.every

    def tick(self, s, it, Xh, Fh):
        if self.due(it):
            self._write(s, (it, list(Xh), list(Fh)))

    # ---- stage boundary
    def boundary(self, s):
        self._write(s, None)


def run_stages(make_solver, stages, ck, log=sys.stderr):
    """Run the stages from the start, or from the checkpoint ck.loaded. Returns (solver, drv)."""
    if ck.loaded is not None:
        d = ck.loaded
        s, ck.drv, k0 = _load_solver(d["solver"]), d["drv"], d["stage"]
        ck.pending = d["solve"]
        where = f"stage {k0}" + (f", outer iteration {d['solve'][0]}" if d["solve"] is not None else ", start")
        print(f"resumed from {ck.path} at {where}", file=log, flush=True)
    else:
        s, ck.drv, k0 = make_solver(), {}, 0
    for k in range(k0, len(stages)):
        pre, args, post = stages[k]
        ck.stage = k
        if ck.pending is None:
            pre(s, ck.drv)
        kw = args(ck.drv)
        n = s.solve(**kw, ckpt=ck) if kw is not None else 0
        ck.pending = None
        post(s, ck.drv, n)
        ck.stage = k + 1
        ck.boundary(s)
    return s, ck.drv
