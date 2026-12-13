"""Numerics options of the scored solvers (Result 106 convergence audit).  Off by default.

With the module state at its defaults (no cap multipliers, no recorder, no warm start, no parameter override) every
solver runs exactly as before: the hooks below only return the solver's own default, or None.  The audit harness
(validation/turbmom_r106_*.py) sets the state inside each worker process with reset() and reads it with collect().

  cap(name, default)       the loop bound a solver uses: default x MULT[name] (MULT empty: default)
  param(name, default)     a fixed numerical parameter a solver uses (e.g. 'cpflow.freeze'); PARAMS empty: default
  loop(name, cap, tol, ...) a per-call recorder of one iterative loop (None unless recording): the cap and tolerance
                           the solver actually used, the grid it was given (length of its y array, first-cell height),
                           iterations used, solves or steps ending at the cap without meeting the stop test, and the
                           spread of the last 10 iterates of the loop's scored quantity
  take_init(name)          warm start (R106 R5): the state a solver starts from instead of its own initial guess, or
                           None (default: the solver's own start)
  save(name, **state)      keep a solver's final state (to warm-start another run from it)
"""
from collections import deque

import numpy as np

MULT = {}
PARAMS = {}
REC = None
INIT = None
SAVED = None
_CALLS = {}


def reset(mult=None, record=False, init=None, save=False, params=None):
    global MULT, PARAMS, REC, INIT, SAVED
    MULT = dict(mult or {})
    PARAMS = dict(params or {})
    REC = [] if record else None
    INIT = init
    SAVED = {} if save else None
    _CALLS.clear()


def collect():
    return (list(REC) if REC is not None else []), (dict(SAVED) if SAVED is not None else {})


def cap(name, default):
    k = MULT.get(name)
    return default if k is None else int(round(default * k))


def param(name, default):
    return PARAMS.get(name, default)


def take_init(name):
    """Warm-start state for the next call of solver `name` (a list in INIT is consumed in call order; its last entry is
    reused for further calls), or None."""
    if not INIT or name not in INIT:
        return None
    lst = INIT[name]
    i = _CALLS.get(name, 0)
    _CALLS[name] = i + 1
    if isinstance(lst, dict):
        return lst
    return lst[min(i, len(lst) - 1)] if len(lst) else None


def interp(x_new, x_old, f_old):
    """Linear interpolation of a warm-start field onto a solver's own grid."""
    return np.interp(np.asarray(x_new, float), np.asarray(x_old, float), np.asarray(f_old, float))


def save(name, **state):
    if SAVED is None:
        return
    SAVED.setdefault(name, []).append({k: (np.array(v, float).copy() if np.ndim(v) else v) for k, v in state.items()})


class _Loop:
    def __init__(self, name, cap, tol, info):
        self.r = dict(loop=name, cap=int(cap), tol=tol, calls=1, solves=0, at_cap=0, it_max=0, it_sum=0,
                      spread_max=0.0, **info)
        self.q = deque(maxlen=10)

    def value(self, q):
        """one iterate of the loop's scored quantity"""
        self.q.append(float(q))

    def _spread(self):
        if len(self.q) < 2:
            return 0.0
        a = np.array(self.q)
        return float((a.max() - a.min()) / max(abs(a.mean()), 1e-300))

    def end(self, its, hit):
        """one solve (or one marching step) ended after `its` iterations; hit: at the cap without meeting the test"""
        r = self.r
        r["solves"] += 1; r["it_sum"] += int(its); r["it_max"] = max(r["it_max"], int(its))
        if hit:
            r["at_cap"] += 1
            r["spread_max"] = max(r["spread_max"], self._spread())
        r["spread_last"] = self._spread()
        self.q.clear() if self.r.get("per_step") else None

    def done(self, **extra):
        self.r.update(extra)
        REC.append(self.r)


def loop(name, cap, tol, per_step=False, **info):
    """Recorder of one solver call's loop, or None when not recording (the default)."""
    if REC is None:
        return None
    return _Loop(name, cap, tol, dict(info, per_step=bool(per_step)))
