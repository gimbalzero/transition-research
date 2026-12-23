"""Stops a screen whose solve comes within 2% of a scored row, under whatever name the row is written.  For every screen that isn't a scored run.

    guard = RowGuard("B1")                                      # prints one line per solve; pass log=... for another writer
    with guard.solve("plane", Re_tau=5186) as s:                # compared at once, before the solve: search points and coarse grids too
        sol = ...                                               # one solve
        s.result(Re_tau=5186, Re_b=ub * 5186)                   # compared again with what came out; s.failed("why") if nothing did
    guard.close()                                               # NEVER LEAVE IT OUT.  Totals; raises after a stop (close(dropped="why") says what
                                                                # became of it), after a comparison that broke off, and for a forgotten `with`
    guard.check("plane", Re_tau=5186)                           # far from every row?  True, False, or None: can't tell.  Announces no solve
    RowGuard("fit", declared={19: "calibration channel, Re_tau 1000"})      # a twin known in advance: logged each time, not stopped

THREE WAYS TO LEAVE LESS TO YOURSELF
    guard.run(solve, case, lambda got: dict(Re_b=...), own_term=True)       # a solver's own case (dict with "flow"): the numbers are worked out here
    guard.case(case, own_term=True)                                         # the same as a `with` block
    f = guard.each("plane", lambda Re_tau: (u, dict(Re_b=...)), "Re_tau")   # f goes to a root finder: every point it tries is compared

WHAT THE WORDS MEAN
  clear            every row of the same equations could be compared, and none is near.  "GIVEN expect ...": only if the outcome lies in that range.
  CAN'T TELL YET   a row's number is known only after the solve.  The solve then runs, on the row if it is one, and is stopped afterwards.
                   expect=dict(Re_b=(lo, hi)) narrows it down; an outcome outside the range is reported and compared all the same.
  own_term         does the LAW have a term of its own for what sets this flow apart from the plain channel (pipe or annulus shape, rotation,
                   curvature)?  Without one it gives the channel's answer under another name, so the solve is compared as a channel too.  Say
                   own_term=True or False; run(), case() and each() insist.  Unsaid counts as False, but numbers that are missing for the
                   comparison (Re_tau; plane_Re_b, the bulk number of that channel) then only print CAN'T TELL and are counted at close().
                   s.result(..., profile=(eta, U_plus)) with Re_tau given works plane_Re_b out: eta = y/R from 0 to 1.
                   A pipe law with a real pipe term that is stopped as "plane": say own_term=True, don't leave Re_tau out.
  "forced_channel" a plane channel whose force depends on height; stress(eta) is the total stress over that at the wall, eta = y/h.  See `apart`.

WHAT IT DOESN'T DO.  It prevents accidents, not intent.  A solve that never calls it, or a script that catches NearRow and keeps the number, isn't
seen while it runs; close() shows the stop.  A solve reported as failed() is never compared with what it came out with; close() counts those.
A number printed before s.result() is out before it is compared.  Forked workers and threads are counted; workers started by spawn or forkserver
make a guard of their own and must close it.  failed() after a comparison that broke off clears it: say it only for a solve that gave nothing.  A plane
gap that will turn out to have a stress-free wall can read "clear" before the solve; it is compared afterwards.  limit=0 switches the guard off in all but name.
Compressible flow: the density changes the equations themselves, so it is no channel under another name except at small Mach number.

A row is named by its flow and its number, counted from 0 in the "wall" list of reports/turbmom_ops/b1d/frozen_inputs.json.  Only that file is read:
no target, no score.  check_not_a_row in src/turbmom/b1d_ssglrr.py is weaker: it knows one flow name, and called for Couette flow with Re_tau it finds no
shared input and passes in silence.  Here a number that is missing stops the run.  Of the closed flow nothing is printed but the words "closed flow", and it can't be declared.  Free shear flows are not covered.
"""
import json
import math
import os
import sys
import tempfile
import weakref
from pathlib import Path

ROWS = Path(__file__).resolve().parents[1] / "reports/turbmom_ops/b1d/frozen_inputs.json"
LIMIT = 0.02
CLOSED = "closed flow"

# The problems and their numbers.  h half height, H full gap, R radius, U_b bulk velocity.
PROBLEMS = {
    "plane": ("Re_tau", "Re_b"),                   # plane channel, or the open channel of depth h: u_tau h/nu, U_b h/nu
    "pipe": ("Re_b",),                             # 2 U_b R/nu
    "couette": ("Re_c",),                          # (half the wall-speed difference) h/nu
    "annulus": ("alpha", "R_b"),                   # radius ratio, U_b H/nu
    "couette_poiseuille": ("Re_d", "G", "Re_q"),   # also stress_ratio: smaller wall stress over the larger; dU H/nu, -(dp/dx) H/(rho dU^2), U_b H/nu;  dU wall-speed difference
    "cp_stress_free_wall": ("Re",),                # as the row's own number (case cp_cheng of the solver)
    "rotating_channel": ("Re_b", "Ro"),            # U_b h/nu, 2 Omega h/U_b
    "rotating_pipe": ("Re_b", "N"),                # 2 U_b R/nu, wall speed/U_b
    "curved_channel": ("Re_b", "R"),               # U_b H/nu, centre radius/H
    "rough_pipe": ("Re_b", "ks_over_R"),
    "rough_channel": ("Re_tau", "ks_over_h"),
    "compressible_channel": ("M_b", "Re_b"),       # 2 U_b h/nu_w: twice the plane channel's
    "compressible_pipe": ("M_b", "Re_b"),          # 2 U_b R/nu_w
    "sink": ("K",),
    "cylinder": ("a_plus", "delta_over_a"),        # axial flow on one convex cylinder, stress-free outer edge: no row has it
    "forced_channel": ("Re_tau",),                 # plane channel with a body force that depends on height; stress=... in solve()
    "boundary_layer": ("Re_theta",),               # in a uniform stream: no row has it (the rows' boundary layers are the sink flows)
    CLOSED: None,                                  # numbers under the row's own names
}

# Row file -> problem, by flow and names of the inputs (as src/turbmom/b1d_rows_map.py builds the cases).
ROW_KINDS = {
    ("channel", "Re_tau"): ("plane", lambda c: dict(Re_tau=c["Re_tau"])),
    ("open_channel", "Re_b"): ("plane", lambda c: dict(Re_b=c["Re_b"])),
    ("pipe", "Re_b"): ("pipe", lambda c: dict(Re_b=c["Re_b"])),
    ("pipe", "Re_D"): ("pipe", lambda c: dict(Re_b=c["Re_D"])),
    ("couette", "Re_c"): ("couette", lambda c: dict(Re_c=c["Re_c"])),
    ("annulus_axial", "R_b alpha"): ("annulus", lambda c: dict(alpha=c["alpha"], R_b=c["R_b"])),
    ("couette_poiseuille", "Uw_delta_over_nu minus_dP_dx_delta_over_rhoUw2"):      # one wall moves; delta = h
        ("couette_poiseuille", lambda c: dict(Re_d=2 * c["Uw_delta_over_nu"], G=2 * c["minus_dP_dx_delta_over_rhoUw2"])),
    ("couette_poiseuille", "Re_q Re_w"): ("couette_poiseuille", lambda c: dict(Re_d=c["Re_w"], Re_q=c["Re_q"])),
    ("couette_poiseuille", "P Re_Uw_h_over_nu"):                                   # both walls move, at +-Uw: dU = 2 Uw, H = 2 h
        ("couette_poiseuille", lambda c: dict(Re_d=4 * c["Re_Uw_h_over_nu"], G=c["P"] / 2)),
    ("couette_poiseuille", "Re"): ("cp_stress_free_wall", lambda c: dict(Re=c["Re"])),
    ("rotating_channel", "Re_b Ro"): ("rotating_channel", lambda c: dict(Re_b=c["Re_b"], Ro=c["Ro"])),
    ("rotating_pipe", "N Re_b"): ("rotating_pipe", lambda c: dict(Re_b=c["Re_b"], N=c["N"])),
    ("curved_channel", "Re_b r_c_over_H"): ("curved_channel", lambda c: dict(Re_b=c["Re_b"], R=c["r_c_over_H"])),
    ("rough_wall", "Re_D r_over_k"): ("rough_pipe", lambda c: dict(Re_b=c["Re_D"], ks_over_R=1 / c["r_over_k"])),
    ("rough_wall", "Re_tau k_over_H k_s_over_k"): ("rough_channel", lambda c: dict(Re_tau=c["Re_tau"], ks_over_h=c["k_over_H"] * c["k_s_over_k"])),
    ("rough_wall_transitional", "Re_tau k_s_over_delta"): ("rough_channel", lambda c: dict(Re_tau=c["Re_tau"], ks_over_h=c["k_s_over_delta"])),
    ("compressible_channel", "M_b Re_b"): ("compressible_channel", lambda c: dict(M_b=c["M_b"], Re_b=c["Re_b"])),
    ("compressible_pipe", "M_b Re_b"): ("compressible_pipe", lambda c: dict(M_b=c["M_b"], Re_b=c["Re_b"])),
    ("sink_flow", "K"): ("sink", lambda c: dict(K=c["K"])),
}

# TWINS: (problem, when it is the same as, the simpler problem, its numbers).  Applied to solves and to rows alike.  The small limits are choices.
SMALL = 0.02
TWINS = (
    ("rotating_channel", lambda c: abs(c["Ro"]) <= SMALL, "plane", lambda c: _take(c, Re_b=1, Re_tau=1)),
    ("rotating_pipe", lambda c: abs(c["N"]) <= SMALL, "pipe", lambda c: _take(c, Re_b=1)),
    ("compressible_channel", lambda c: c["M_b"] <= SMALL, "plane", lambda c: _take(c, Re_b=0.5, Re_tau=1)),
    ("compressible_pipe", lambda c: c["M_b"] <= SMALL, "pipe", lambda c: _take(c, Re_b=1)),
    ("annulus", lambda c: c["alpha"] >= 0.98, "plane", lambda c: dict(_take(c, Re_tau=1), **({"Re_b": c["R_b"] / 2} if "R_b" in c else {}))),
    ("cylinder", lambda c: c["delta_over_a"] <= SMALL, "plane", lambda c: {"Re_tau": c["a_plus"] * c["delta_over_a"], **_take(c, Re_b=1)}),
    ("curved_channel", lambda c: c["R"] >= 1 / SMALL, "plane", lambda c: _take(c, Re_b=0.5, Re_tau=1)),
    ("rough_channel", lambda c: c["ks_over_h"] * c["Re_tau"] <= 5, "plane", lambda c: _take(c, Re_tau=1, Re_b=1)),      # k_s+ <= 5: smooth
    ("rough_pipe", lambda c: c["ks_over_R"] * 0.0994 * abs(c["Re_b"])**0.875 <= 5, "pipe", lambda c: _take(c, Re_b=1)),
    ("annulus", lambda c: c["alpha"] <= SMALL, "pipe", lambda c: {"Re_b": 2 * c["R_b"]} if "R_b" in c else {}),      # a thin rod in a pipe (R_b on the gap, Re_b on the diameter)
    # G is the difference of the wall stresses over rho dU^2; plain Couette flow has wall stresses of about 5e-4 rho dU^2: 1e-5 is 2% of it
    ("couette_poiseuille", lambda c: abs(c["G"]) <= 1e-5, "couette", lambda c: {"Re_c": c["Re_d"] / 4} if "Re_d" in c else {}),
    ("couette_poiseuille", lambda c: abs(c["stress_ratio"]) <= SMALL, "cp_stress_free_wall", lambda c: _stress_free(c)),
    ("couette_poiseuille", lambda c: c["Re_d"] == 0 or abs(c["Re_d"]) <= SMALL * abs(c.get("Re_q", 0)), "plane", lambda c: dict(_take(c, Re_tau=1), **({"Re_b": c["Re_q"] / 2} if "Re_q" in c else {}))),
)


# A solver's case (src/turbmom/b1d.py, b1d_v1.py: dict with "flow") -> problem and numbers.  cp_kkh, cp_cpqs: as in ROW_KINDS.
_rough = lambda c: c["ks_over_delta"] if "ks_over_delta" in c else c["k_over_H"] * c["ks_over_k"]
CASES = {
    "channel": ("plane", lambda c: dict(Re_tau=c["Re_tau"])),
    "open_channel": ("plane", lambda c: dict(Re_b=c["Re_b"])),
    "pipe": ("pipe", lambda c: dict(Re_b=c["Re_b"])),
    "couette": ("couette", lambda c: dict(Re_c=c["Re_c"])),
    "annulus": ("annulus", lambda c: dict(alpha=c["alpha"], R_b=c["R_b"])),
    "cp_kkh": ("couette_poiseuille", lambda c: dict(Re_d=2 * c["Re_w"], G=2 * c["P"])),
    "cp_flowrate": ("couette_poiseuille", lambda c: dict(Re_d=c["Re_w"], Re_q=c["Re_q"])),
    "cp_cpqs": ("couette_poiseuille", lambda c: dict(Re_d=4 * c["Re"], G=c["P"] / 2)),
    "cp_cheng": ("cp_stress_free_wall", lambda c: dict(Re=c["Re"])),
    "rotating_channel": ("rotating_channel", lambda c: dict(Re_b=c["Re_b"], Ro=c["Ro"])),
    "rotating_pipe": ("rotating_pipe", lambda c: dict(Re_b=c["Re_b"], N=c["N"])),
    "curved_channel": ("curved_channel", lambda c: dict(Re_b=c["Re_b"], R=c["R"])),
    "rough_channel": ("rough_channel", lambda c: dict(Re_tau=c["Re_tau"], ks_over_h=_rough(c))),
    "rough_pipe": ("rough_pipe", lambda c: dict(Re_b=c["Re_D"], ks_over_R=1 / c["r_over_k"])),
    "compressible_channel": ("compressible_channel", lambda c: dict(M_b=c["M"], Re_b=c["Re_b"])),
    "compressible_pipe": ("compressible_pipe", lambda c: dict(M_b=c["M"], Re_b=c["Re_b"])),
    "sink": ("sink", lambda c: dict(K=c["K"])),
}
# What a law without a term of its own makes of a flow: the simpler problem and its numbers (Re_b of a plane channel: U_b h/nu).
# Exact for the pipe at equal Re_tau, the rotating channel and the rotating pipe; for annulus and curved channel (Re_b on the gap) near enough to stop.
_plane = lambda **f: lambda c: {k: v for k, v in (("Re_tau", c.get("Re_tau")), ("Re_b", next((c[n] * x for n, x in f.items() if n in c), None))) if v is not None}
UNAWARE = {
    "pipe": (("plane", _plane(plane_Re_b=1)),),
    "annulus": (("plane", _plane(R_b=0.5)),),
    "rotating_channel": (("plane", _plane(Re_b=1)),),
    "rotating_pipe": (("pipe", lambda c: _take(c, Re_b=1)), ("plane", _plane(plane_Re_b=1))),
    "curved_channel": (("plane", _plane(Re_b=0.5)),),
}
WHOLE = ("cylinder", "boundary_layer")             # no row has them, so nothing else would notice a missing number
SIGNED = {"couette": ("Re_c",), "rotating_channel": ("Ro",), "rotating_pipe": ("N",)}      # the mirror image is the same flow


def usual(problem, numbers):
    """the same flow with the signs of the row file: mirrored, or seen by an observer on the other wall"""
    c = dict(numbers)
    for k in SIGNED.get(problem, ()):
        if k in c:
            c[k] = abs(c[k])
    if problem == "couette_poiseuille":
        if c.get("Re_d", 0) < 0:                   # the stream counted the other way
            c.update({k: -c[k] for k in ("Re_d", "G", "Re_q") if k in c})
        if c.get("G", 0) < 0 and "Re_d" in c:      # against the gradient for one observer is with it for one on the other wall
            c["G"] = -c["G"]
            if "Re_q" in c:
                c["Re_q"] = c["Re_d"] - c["Re_q"]
    return c


def _stress_free(c):
    """the number of the flow with one stress-free wall (cp_cheng of the solver) from Re_d and Re_q: the same for both observers"""
    return {"Re": math.hypot(c["Re_d"] / 4, (c["Re_q"] - c["Re_d"] / 2) / 2)} if {"Re_d", "Re_q"} <= set(c) else {}

# How far a forced channel must be from the plain one before it counts as another flow.
FORCED = 0.04


def apart(stress, Re_tau, n=4000):
    """How far a forced channel is from the plain channel at the same wall stress and Re_tau: the average over the height of |d|/t, with t = 1 - eta
    the plain stress, d = stress(eta) - t, and weight (1 - eta) S(eta).

    Where the 4% comes from.  At fixed Re_tau the bulk velocity is the integral of (1 - eta) S.  CONVENTION, for deciding nearness and never as
    physics: the shear at a height follows the stress there, S ~ t^m, with m = 1 where viscosity carries the stress and 1/2 in the log layer.  The
    bulk velocity then moves by m times this average, so by the guard's 2% at an average between 2% and 4%.  The guard takes the larger: what is
    nearer is also compared as a plain channel.  |d|, so that a force of two signs can't cancel.  S is the textbook two-layer profile (t below
    y+ = 11, sqrt(t)/(0.41 y+) above), no model's result.  A law that is non-local in the stress may need more; the 4% is a convention there.
    The average is finite: |d|/t (1 - eta) S = |d| S falls like |d| sqrt(t) towards the centre, and is |d| t at most at the wall, where d = 0."""
    if not (math.isfinite(Re_tau) and Re_tau > 11):
        raise ValueError("forced_channel: Re_tau must be a number above 11")
    if abs(stress(0.0) - 1) > 1e-6 or abs(stress(1.0)) > 1e-6:
        raise ValueError("forced_channel: stress(0) must be 1 (the total stress over that at the wall) and stress(1) must be 0 (the centre of a symmetric channel)")
    top = bottom = 0.0
    edges = [0.0] + [math.exp(math.log(1 / Re_tau) * (1 - i / n)) for i in range(n + 1)]       # y+ = 1 to the centre, finer at the wall
    for a, b in zip(edges, edges[1:]):
        eta = 0.5 * (a + b)
        t, y = 1 - eta, eta * Re_tau
        S = t if y < 11 else math.sqrt(t) / (0.41 * y)
        d = stress(eta) - t
        if not math.isfinite(d):
            raise ValueError("forced_channel: the stress is not finite")
        top += abs(d) * S * (b - a)
        bottom += t * S * (b - a)
    return top / bottom


class NearRow(Exception):
    """a solve within the limit of a scored row.  No RuntimeError, so that a handler for solver failures doesn't swallow it"""


class Incomplete(RuntimeError):
    """a solve that can't be compared with every row of its equations"""


def _take(c, **factors):
    return {k: f * c[k] for k, f in factors.items() if k in c}


def faces(problem, numbers):
    """the problem itself and every simpler one it is the same as"""
    numbers = usual(problem, numbers)
    out = [(problem, numbers)]
    for name, same, simpler, convert in TWINS:
        if name == problem:
            try:
                hit = same(numbers)
            except KeyError:                 # the number that decides isn't known yet (or not for this row): no twin claimed
                continue
            if hit:
                out.append((simpler, usual(simpler, convert(numbers))))
    return out


def _number(name, v):
    """a finite float from any real number (numpy's included, also an array holding one)"""
    if isinstance(v, (str, bytes, bool)) or v is None:
        raise Incomplete(f"{name} = {v!r} is not a number")
    try:
        v = v.item() if hasattr(v, "item") else v
        v = float(v)
    except (TypeError, ValueError):
        raise Incomplete(f"{name} = {v!r} is not one number") from None
    if not math.isfinite(v):
        raise NotFinite(f"{name} is not finite: the solve gave nothing; failed('why') says so")
    return v


def _leave(path, owner, state):
    """when a guard goes, at the latest as the program ends"""
    if os.getpid() != owner or not os.path.exists(path):               # a forked worker's copy leaves the file to its parent
        return
    if not state["closed"] and os.path.getsize(path):
        print(f"row guard, {state['screen']}: NEVER CLOSED: stops and forgotten comparisons may have passed unseen.  Call close() at the end.", file=sys.stderr)
    os.remove(path)


class NotFinite(Incomplete):
    """the solve gave a number, and it is infinite or not a number: a failed solve, no slip of the script"""


class _Book:
    """what happened, one line each in a temporary file, so that forked workers and threads count too"""

    def __init__(self, screen):
        handle, self.path = tempfile.mkstemp(prefix="row_guard_")
        os.close(handle)
        self.state = dict(closed=False, screen=screen)
        weakref.finalize(self, _leave, self.path, os.getpid(), self.state)

    def add(self, what):
        with open(self.path, "a") as f:
            f.write(what + "\n")

    def count(self, what):
        with open(self.path) as f:
            return sum(ln.rstrip("\n") == what for ln in f)

    def hits(self):
        with open(self.path) as f:
            rows = [int(ln.split()[1]) for ln in f if ln.startswith("hit ")]
        return {i: rows.count(i) for i in sorted(set(rows))}


def read_rows(path=ROWS):
    """[(number, flow as printed, [(problem, numbers)])]; a row this module can't place stops everything"""
    out = []
    for i, row in enumerate(json.loads(Path(path).read_text())["wall"]):
        flow, c = row["flow"], row["inputs"]
        if flow == "injection_suction":
            out.append((None, CLOSED, [(CLOSED, dict(c))]))
            continue
        kind = ROW_KINDS.get((flow, " ".join(sorted(c))))
        if kind is None:
            raise Incomplete(f"{flow} row {i}: inputs unknown to this module; add them to ROW_KINDS")
        out.append((i, flow, faces(kind[0], kind[1](c))))
    return out


def _off(a, b):
    return abs(a - b) / abs(b) if b else (0.0 if a == 0 else math.inf)


class RowGuard:
    def __init__(self, screen, rows=ROWS, declared=None, limit=LIMIT, log=print):
        self.screen, self.rows, self.limit, self.log, self.book = screen, read_rows(rows), limit * (1 + 1e-9), log, _Book(screen)
        self.declared, self.told = {}, set()
        names = {i: flow for i, flow, _ in self.rows if i is not None}
        for i, why in dict(declared or {}).items():
            if isinstance(i, (str, bool)) or int(i) != i:
                raise ValueError(f"declared: the key {i!r} must be a row's number, an integer")
            if i not in names:
                raise ValueError(f"row {i} can't be declared")
            if not str(why).strip():
                raise ValueError(f"row {i}: say which calibration flow is its twin")
            self.declared[int(i)] = why
            self.log(f"row guard, {screen}: DECLARED IN ADVANCE: {names[i]} row {i} is a twin of: {why}")

    def solve(self, problem, expect=None, own_term=None, stress=None, **inputs):
        """compares now; the block that follows is one solve"""
        if problem not in PROBLEMS:
            raise ValueError(f"unknown problem {problem!r}; known: {', '.join(PROBLEMS)}")
        if (stress is None) == (problem == "forced_channel"):
            raise ValueError("stress(eta) goes with forced_channel, and only with it")
        if own_term not in (None, True, False):
            raise ValueError("own_term is True or False: does the law have a term of its own for this flow?")
        allowed = {*(PROBLEMS[problem] or ()), "Re_tau", "Re_b", "plane_Re_b"}
        if set(expect or {}) - allowed and problem != CLOSED:
            raise ValueError(f"expect: unknown numbers {sorted(set(expect) - allowed)}; {problem} has {', '.join(sorted(allowed))}")
        expect = {k: (_number(k, lo), _number(k, hi)) for k, (lo, hi) in (expect or {}).items()}
        for k, (lo, hi) in expect.items():
            if k in inputs or not lo <= hi:
                raise ValueError(f"expect: {k} is given as an input, or its range is upside down")
        return _Solve(self, problem, inputs, expect, own_term, stress)

    def check(self, problem, **more):
        """is this far from every row?  True, False, or None if a number is missing.  For planning a scan: nothing is announced, counted or stopped"""
        quiet = object.__new__(RowGuard)
        quiet.__dict__.update(self.__dict__, book=_Book("check"), log=lambda line: None, told=set())
        quiet.book.state["closed"] = True
        try:
            quiet.solve(problem, **more)
        except NearRow:
            return False
        return None if quiet.told else True

    @staticmethod
    def _insist(problem, own_term):
        if problem in UNAWARE and own_term is None:
            raise ValueError(f"{problem}: say own_term=True or False: does the law have a term of its own for what sets this flow apart from a channel?")

    def case(self, case, own_term=None, **more):
        """a solve of one of the project's solvers, from its own case: no number is taken from the caller"""
        if case.get("flow") not in CASES:
            raise ValueError(f"case {case.get('flow')!r} is unknown here; known: {', '.join(CASES)}")
        problem, convert = CASES[case["flow"]]
        self._insist(problem, own_term)
        return self.solve(problem, own_term=own_term, **more, **convert(case))

    def run(self, solve, case, outcome, own_term=None, **more):
        """compare, solve(case), compare outcome(what it returned); returns what it returned"""
        with self.case(case, own_term, **more) as s:
            got = solve(case)
            s.result(**outcome(got))
        return got

    def each(self, problem, fn, name, own_term=None, **more):
        """fn(x) -> (value, outcomes), wrapped so that a root finder or a scan over `name` = x can't try a point uncompared"""
        self._insist(problem, own_term)

        def guarded(x):
            with self.solve(problem, own_term=own_term, **more, **{name: _number(name, x)}) as s:
                value, outcomes = fn(x)
                s.result(**outcomes)
            return value
        return guarded

    @staticmethod
    def _ranges(problem, numbers, expect):
        """expect, turned the way `usual` turns the numbers: {number: [(lo, hi), ...]}, more than one where the side isn't known yet"""
        out = {k: [v] for k, v in expect.items()}
        for k in SIGNED.get(problem, ()):
            if k in out and out[k][0][0] < 0:
                lo, hi = out[k][0]
                out[k] = [(0.0 if hi > 0 else -hi, max(-lo, hi))]
        if problem == "couette_poiseuille":
            if "Re_d" in out and out["Re_d"][0][0] < 0:
                del out["Re_d"]                    # of either sign: says nothing
            if "Re_q" in out and "Re_d" not in numbers:
                del out["Re_q"]                    # seen from which wall?  not known
            elif "Re_q" in out:
                d, (lo, hi), G = numbers["Re_d"], out["Re_q"][0], numbers.get("G")
                if d < 0:
                    d, lo, hi, G = -d, -hi, -lo, None if G is None else -G
                here, there = (lo, hi), (d - hi, d - lo)
                out["Re_q"] = [here, there] if G is None else [there] if G < 0 else [here]
        return out

    def _undecided(self, problem, numbers, expect):
        """rows of the same equations that can't be compared yet: every number that is known is within the limit, another is missing"""
        out, expect = {}, self._ranges(problem, numbers, expect)
        near = lambda v, lo, hi: lo - self.limit * abs(v) <= v <= hi + self.limit * abs(v)
        for i, flow, sides in self.rows:
            for name, mine in faces(problem, numbers):
                for other, theirs in sides:
                    gone = [k for k in theirs if k not in mine] if other == name else []
                    if not gone or any(_off(mine[k], theirs[k]) > self.limit for k in theirs if k in mine):
                        continue
                    # a range is for the numbers of the problem itself, not for those of a twin
                    if name == problem and any(k in expect and not any(near(theirs[k], *span) for span in expect[k]) for k in gone):
                        continue
                    out.setdefault((flow, ", ".join(gone)), set()).add(i)
        return out

    def _compare(self, problem, numbers, stage, expect=None, also="", hint="", partial=False):
        """also: said beside the problem's name; hint: said with a stop; partial: missing numbers are said, not refused.  True if all was compared"""
        secret = problem == CLOSED
        if not numbers:
            raise Incomplete(CLOSED if secret else f"{problem}: numbers missing at stage '{stage}'")
        try:
            numbers = {k: _number(k, v) for k, v in numbers.items()}
        except Incomplete as e:
            raise Incomplete(CLOSED if secret else f"{problem}, stage '{stage}': {e}") from None
        known = PROBLEMS[problem]
        extra = () if secret else set(numbers) - set(known) - {"Re_tau", "Re_b"} - ({"stress_ratio"} if problem == "couette_poiseuille" else set())
        if extra:
            raise ValueError(f"{problem}: unknown numbers {sorted(extra)}; it takes {', '.join(known)}")
        if problem in WHOLE and set(known) - set(numbers):
            raise Incomplete(f"{problem}: give {', '.join(known)}")
        nearest, near, missed, lacking = (math.inf, ""), [], {}, []
        if problem == "couette_poiseuille" and stage == "after" and "stress_ratio" not in numbers and {"Re_d", "Re_q"} <= set(numbers) and numbers["Re_d"]:
            free = _stress_free(usual(problem, numbers))["Re"]
            for i, flow, sides in self.rows:
                if i not in self.declared and any(n == "cp_stress_free_wall" and _off(free, t["Re"]) <= self.limit for n, t in sides):
                    lacking.append(f"with a stress-free wall this would be {flow} row {i}: give stress_ratio (the smaller wall stress over the larger, signed)")
        mine_all = faces(problem, numbers)
        if problem == "couette_poiseuille" and "G" not in numbers and {"Re_d", "Re_q"} <= set(numbers):      # from which wall?  not known: both
            mine_all = mine_all + faces(problem, {**numbers, "Re_q": numbers["Re_d"] - numbers["Re_q"]})
        for i, flow, sides in self.rows:
            best = math.inf
            for name, mine in mine_all:
                for other, theirs in sides:
                    if other != name:
                        continue
                    missing = [k for k in theirs if k not in mine]
                    if missing:
                        if stage == "after" and not partial:
                            lacking.append(CLOSED if flow == CLOSED else f"give {', '.join(missing)} as {name} to compare with {flow} row {i}")
                        continue
                    best = min(best, max(_off(mine[k], theirs[k]) for k in theirs))
            if best <= self.limit:
                near.append((i, flow, best))
            if flow != CLOSED and best < nearest[0]:
                nearest = (best, f"{flow} row {i}")
        said = CLOSED if secret else f"{problem} {also}" + ", ".join(f"{k} {v:.6g}" for k, v in sorted(numbers.items()))
        stop = []
        for i, flow, off in near:
            if flow == CLOSED:
                stop.append(CLOSED)
            elif i in self.declared:
                self.book.add(f"hit {i}")
                self.log(f"row guard, {self.screen}: {stage} {said}: {100 * off:.2f}% from {flow} row {i}, declared in advance ({self.declared[i]})")
            else:
                stop.append(f"{100 * off:.2f}% from {flow} row {i}")
        if stop:
            text = CLOSED if CLOSED in stop else f"{said}: " + "; ".join(stop) + hint
            self.book.add("stop")
            self.log(f"row guard, {self.screen}: STOPPED {stage}: {text}")
            raise NearRow(f"{stage} the solve: {text}")
        if lacking:                                # only now: every other row has been compared
            raise Incomplete(CLOSED if secret or CLOSED in lacking else f"{problem}: {lacking[0]}" + (f" (and {len(lacking) - 1} more)" if len(lacking) > 1 else ""))
        missed = self._undecided(problem, numbers, expect or {}) if stage == "before" or partial else {}
        if missed:
            rows = "; ".join(flow if flow == CLOSED else f"{flow} row{'s' if len(n) > 1 else ''} {', '.join(map(str, sorted(n)))} ({gone} unknown)"
                             for (flow, gone), n in missed.items())
            if (problem, also, stage, rows) not in self.told:                  # once for a whole search, not at each of its points
                self.told.add((problem, also, stage, rows))
                self.log(f"row guard, {self.screen}: {stage} {said}: CAN'T TELL{' YET' if stage == 'before' else ''}: {rows}"
                         + ("  (said once for these rows)" if stage == "before" else ""))
        elif not near:
            far = "" if secret else f"; nearest {nearest[1]}, {100 * nearest[0]:.1f}% off" if nearest[1] else "; no comparable row"
            given = ", GIVEN " + ", ".join(f"{k} in {lo:.6g} to {hi:.6g}" for k, (lo, hi) in expect.items()) if expect and stage == "before" else ""
            self.log(f"row guard, {self.screen}: {stage} {said}: clear{given}{far}")
        return not missed

    def close(self, dropped=None):
        """dropped: what became of solves that were stopped, or announced and never run"""
        n, dropped = self.book.count, str(dropped or "").strip()
        self.book.state["closed"] = True
        made, entered, done, failed, stops, unsure = (n(x) for x in ("made", "entered", "done", "failed", "stop", "unsure"))
        if n("broken"):
            raise Incomplete(f"{n('broken')} comparisons broke off (a missing or misspelt number): what those solves gave was never compared")
        if made > entered and not dropped:
            raise Incomplete(f"{made - entered} solves were announced without a `with` block: what they gave was never compared.  To look ahead only, use check(); "
                             "if they were never run, close(dropped='...') says so")
        if entered > done:
            raise Incomplete(f"{entered - done} solves without a result")
        twins = ", ".join(f"row {i} {k} times" for i, k in self.book.hits().items()) or "none"
        self.log(f"row guard, {self.screen}: {done} solves compared, {failed} of them without a result; declared twins met: {twins}"
                 + ("; NOTHING was compared by this guard" if not done and not stops else "")
                 + (f"; {unsure} NOT compared as a channel, own_term not said and numbers missing" if unsure else "")
                 + (f"; {stops} STOPPED near a row: {dropped or 'what became of them is not said'}" if stops else ""))
        if stops and not dropped:
            raise NearRow(f"{stops} solves were stopped near a row: close(dropped='what became of them'), after making sure that nothing they gave is kept")


class _Solve:
    def __init__(self, guard, problem, inputs, expect, own_term, stress):
        self.guard, self.problem, self.expect, self.own_term, self.stress = guard, problem, expect, own_term, stress
        self.entered = self.done = self.broken = False
        self.inputs = inputs
        self._sides(inputs, "before")
        guard.book.add("made")

    def _sides(self, numbers, stage):
        g, p = self.guard, self.problem
        if p == "forced_channel":
            if "Re_tau" not in numbers:
                raise Incomplete("forced_channel: give Re_tau")
            if stage == "before":
                self.distance = apart(self.stress, _number("Re_tau", numbers["Re_tau"]))
                verdict = "also compared as a plain channel" if self.distance < FORCED else "another flow: no comparable row"
                g.log(f"row guard, {g.screen}: forced channel Re_tau {numbers['Re_tau']:.6g}: {100 * self.distance:.1f}% from the plain channel's stress "
                      f"(weighted average, limit {100 * FORCED:.0f}%, a convention): {verdict}")
            if self.distance < FORCED:
                g._compare("plane", numbers, stage, self.expect)
            return
        g._compare(p, {k: v for k, v in numbers.items() if k != "plane_Re_b"}, stage, {k: v for k, v in self.expect.items() if k != "plane_Re_b"},
                   also="(as such) " if p in UNAWARE and self.own_term is not True else "")
        if p in ("plane", "pipe"):
            self._plausible(p, numbers, stage)
        if "plane_Re_b" in numbers:
            self._plausible("plane", {**numbers, "Re_b": numbers["plane_Re_b"]}, stage, "plane_Re_b")
        if p not in UNAWARE or self.own_term is True:
            return
        why = f".  Compared as a {{}} because own_term is {'not said' if self.own_term is None else 'False'}; if the law has a term of its own for the {p}, say own_term=True"
        numbers = usual(p, {k: _number(k, v) for k, v in numbers.items()})
        whole = True
        for simpler, convert in UNAWARE[p]:
            c = convert(numbers)
            lacks = [k for k in (("Re_b",) if simpler == "pipe" else ("Re_tau", "Re_b")) if k not in c]
            if lacks and stage == "after" and self.own_term is False:
                raise Incomplete(f"{p}: a law without a term of its own is the {simpler}'s: give Re_tau, and plane_Re_b (U_b h/nu of that channel) or profile=(eta, U_plus)")
            wide = {"Re_b": self.expect["plane_Re_b"]} if "plane_Re_b" in self.expect else {}
            whole &= bool(c) and g._compare(simpler, c, stage, wide, also=f"(the {p} for a law without a term of its own) ", hint=why.format(simpler), partial=True)
            if not c:
                g.log(f"row guard, {g.screen}: {stage} {p}: CAN'T TELL as a {simpler}: give Re_tau and plane_Re_b, or say own_term=True")
        if not whole and stage == "after":
            g.book.add("unsure")

    def _plausible(self, problem, numbers, stage, name="Re_b"):
        """Is Re_b/Re_tau a bulk velocity at all?  At most laminar flow's (Re_tau/3 in a channel, Re_tau/4 in a pipe: turbulence only slows the bulk at a
        given wall stress), with 2.5 for laws that push the other way; at least half of laminar flow's or 4, whichever is less (very rough walls).
        And a bulk number on the wrong length (full height for half, radius for diameter): what it should have been is compared, too."""
        scale, laminar = {"plane": (1, 3), "pipe": (2, 4)}[problem]
        if not {"Re_tau", "Re_b"} <= set(numbers):
            return
        Rt, Rb = _number("Re_tau", numbers["Re_tau"]), _number(name, numbers["Re_b"])
        U = Rb / scale / Rt if Rt > 0 else math.nan
        if not min(0.5 * Rt / laminar, 4.0) <= U <= 2.5 * Rt / laminar:
            raise Incomplete(f"{problem}: {name} {Rb:.6g} at Re_tau {Rt:.6g} is a bulk velocity of {U:.3g} friction velocities, which no such flow has: "
                             f"{name} is U_b times {'the half height' if problem == 'plane' else 'the diameter'} over nu")
        if Rt < 100 or name != "Re_b":
            return
        ratio = U / (math.log(Rt) / 0.41 + 5 - (1 if problem == "plane" else 1.5) / 0.41)         # against the log law's U_b+
        for f in (2.0, 0.5):
            if abs(ratio / f - 1) < 0.3:
                self.guard.log(f"row guard, {self.guard.screen}: {stage} {self.problem}: Re_b/Re_tau is about {f:g} times what a turbulent flow has: is Re_b on "
                               f"{'the half height' if self.problem == 'plane' else 'the diameter'}?  Re_b {Rb / f:.6g} is compared as well")
                self.guard._compare(self.problem, dict(Re_tau=Rt, Re_b=Rb / f), stage, also="(Re_b on the other length) ")

    def __enter__(self):
        if self.entered:
            raise Incomplete("one solve, one block: open the guard again for the next")
        self.entered = True
        self.guard.book.add("entered")
        return self

    @staticmethod
    def _bulk_of(profile, Re_tau):
        """U_b h/nu of the plane channel with this velocity profile"""
        eta, U = ([_number("profile", v) for v in column] for column in profile)
        if Re_tau is None or len(eta) != len(U) or len(eta) < 10 or not 0 <= eta[0] <= 0.05 or not 0.95 <= eta[-1] <= 1 + 1e-9 or any(b <= a for a, b in zip(eta, eta[1:])):
            raise Incomplete("profile=(eta, U_plus): eta = y/R rising from 0 at the wall to 1, U_plus beside it, and Re_tau given")
        eta, U = ([0.0] if eta[0] > 0 else []) + eta + [1.0], ([0.0] if eta[0] > 0 else []) + U + [U[-1]]        # cell centres: up to wall and axis
        return float(_number("Re_tau", Re_tau)) * sum(0.5 * (U[i] + U[i + 1]) * (eta[i + 1] - eta[i]) for i in range(len(eta) - 1))

    def result(self, profile=None, **numbers):
        """Inputs and outcomes together; an input that is given again with another value counts as the outcome."""
        self._ready()
        g = self.guard
        self.broken = True                         # until every row has been compared
        try:
            self._compared(g, profile, numbers)
        except NotFinite:                          # the solver diverged: this ends as a failed solve
            self.broken = False
            raise

    def _compared(self, g, profile, numbers):
        if profile is not None:
            numbers["plane_Re_b"] = self._bulk_of(profile, numbers.get("Re_tau", self.inputs.get("Re_tau")))
        numbers = {k: _number(f"{self.problem}: {k}", v) for k, v in numbers.items()} if self.problem != CLOSED else numbers
        for k, v in numbers.items():
            if k in self.expect and not self.expect[k][0] <= v <= self.expect[k][1]:
                g.log(f"row guard, {g.screen}: {self.problem}: {k} came out as {v:.6g}, OUTSIDE the stated range {self.expect[k][0]:.6g} to {self.expect[k][1]:.6g}")
            if self.problem != CLOSED and k in self.inputs and _off(float(self.inputs[k]), v) > g.limit:
                g.log(f"row guard, {g.screen}: {self.problem}: {k} was given as {self.inputs[k]:.6g} before the solve and came out as {v:.6g}: use expect=, not a guess")
        try:
            self._sides({**self.inputs, **numbers}, "after")
        except NearRow:
            self._end()
            raise
        self._end()

    def failed(self, why):
        self._ready()
        self._end()
        self.guard.book.add("failed")
        self.guard.log(f"row guard, {self.guard.screen}: no result: {why}")

    def _ready(self):
        if not self.entered:
            raise Incomplete("use `with guard.solve(...) as s:`; a result outside such a block isn't counted")
        if self.done:
            raise Incomplete("one solve, one result: open the guard again for the next")

    def _end(self):
        self.done, self.broken = True, False
        self.guard.book.add("done")

    def __exit__(self, kind, exc, tb):
        if self.done:
            return False
        if self.broken:                            # result() was called and couldn't compare
            self._end()
            self.guard.book.add("broken")
            self.guard.log(f"row guard, {self.guard.screen}: {self.problem}: THE COMPARISON BROKE OFF; close() will say so")
            return False
        if kind is None:
            raise Incomplete(f"{self.problem}: the solve ended without result() or failed()")
        self.failed(kind.__name__)
        return False
