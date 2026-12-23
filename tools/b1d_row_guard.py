"""Stops a screen whose solve comes within 2% of a scored row, under whatever name the row is written.  For every screen that isn't a scored run.

    guard = RowGuard("B1")                                      # prints one line per solve; pass log=... for another writer
    with guard.solve("plane", Re_tau=5186) as s:                # compared before the solve: search points and coarse grids too
        sol = ...                                               # one solve
        s.result(Re_tau=5186, Re_b=ub * 5186)                   # compared again with what came out; s.failed("why") if nothing did
    guard.close()                                               # totals; raises if a solve was left without either

    RowGuard("fit", declared={19: "calibration channel, Re_tau 1000"})      # a twin known in advance: logged each time, not stopped

A row is named by its flow and its number, counted from 0 in the "wall" list of reports/turbmom_ops/b1d/frozen_inputs.json.  Only that file is read:
no target, no score.  check_not_a_row in src/turbmom/b1d_ssglrr.py is weaker: it knows one flow name, and called for Couette flow with Re_tau it finds no
shared input and passes in silence.  Here a number that is missing stops the run.  Of the closed flow nothing is printed but the words "closed flow", and it can't be declared.  Free shear flows are not covered.
"""
import json
import math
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
    "couette_poiseuille": ("Re_d", "G", "Re_q"),   # dU H/nu, -(dp/dx) H/(rho dU^2), U_b H/nu;  dU wall-speed difference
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
    ("rough_pipe", lambda c: c["ks_over_R"] == 0, "pipe", lambda c: _take(c, Re_b=1)),
    ("couette_poiseuille", lambda c: c["G"] == 0, "couette", lambda c: {"Re_c": c["Re_d"] / 4} if "Re_d" in c else {}),
    ("couette_poiseuille", lambda c: c["Re_d"] == 0, "plane", lambda c: dict(_take(c, Re_tau=1), **({"Re_b": c["Re_q"] / 2} if "Re_q" in c else {}))),
)


class NearRow(RuntimeError):
    """a solve within the limit of a scored row"""


class Incomplete(RuntimeError):
    """a solve that can't be compared with every row of its equations"""


def _take(c, **factors):
    return {k: f * c[k] for k, f in factors.items() if k in c}


def faces(problem, numbers):
    """the problem itself and every simpler one it is the same as"""
    out = [(problem, numbers)]
    for name, same, simpler, convert in TWINS:
        if name == problem:
            try:
                hit = same(numbers)
            except KeyError:                 # the number that decides isn't known yet (or not for this row): no twin claimed
                continue
            if hit:
                out.append((simpler, convert(numbers)))
    return out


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
        self.screen, self.rows, self.limit, self.log = screen, read_rows(rows), limit, log
        self.declared, self.count, self.failures, self.hits, self.open = dict(declared or {}), 0, 0, {}, 0
        names = {i: flow for i, flow, _ in self.rows if i is not None}
        for i, why in self.declared.items():
            if i not in names:
                raise ValueError(f"row {i} can't be declared")
            if not str(why).strip():
                raise ValueError(f"row {i}: say which calibration flow is its twin")
            self.log(f"row guard, {screen}: DECLARED IN ADVANCE: {names[i]} row {i} is a twin of: {why}")

    def solve(self, problem, **inputs):
        if problem not in PROBLEMS:
            raise ValueError(f"unknown problem {problem!r}; known: {', '.join(PROBLEMS)}")
        return _Solve(self, problem, inputs)

    def _compare(self, problem, numbers, stage):
        secret = problem == CLOSED
        if not numbers or any(not isinstance(v, (int, float)) or not math.isfinite(v) for v in numbers.values()):
            raise Incomplete(CLOSED if secret else f"{problem}: numbers missing or not finite at stage '{stage}'")
        known = PROBLEMS[problem]
        extra = () if secret else set(numbers) - set(known) - {"Re_tau", "Re_b"}
        if extra:
            raise ValueError(f"{problem}: unknown numbers {sorted(extra)}; it takes {', '.join(known)}")
        nearest, near = (math.inf, ""), []
        for i, flow, sides in self.rows:
            best = math.inf
            for name, mine in faces(problem, numbers):
                for other, theirs in sides:
                    if other != name:
                        continue
                    missing = [k for k in theirs if k not in mine]
                    if missing:
                        if stage == "after":
                            raise Incomplete(CLOSED if flow == CLOSED else f"{problem}: give {', '.join(missing)} as {name} to compare with {flow} row {i}")
                        continue
                    best = min(best, max(_off(mine[k], theirs[k]) for k in theirs))
            if best <= self.limit:
                near.append((i, flow, best))
            if flow != CLOSED and best < nearest[0]:
                nearest = (best, f"{flow} row {i}")
        said = CLOSED if secret else f"{problem} " + ", ".join(f"{k} {v:.6g}" for k, v in sorted(numbers.items()))
        stop = []
        for i, flow, off in near:
            if flow == CLOSED:
                stop.append(CLOSED)
            elif i in self.declared:
                self.hits[i] = self.hits.get(i, 0) + 1
                self.log(f"row guard, {self.screen}: {stage} {said}: {100 * off:.2f}% from {flow} row {i}, declared in advance ({self.declared[i]})")
            else:
                stop.append(f"{100 * off:.2f}% from {flow} row {i}")
        if stop:
            text = CLOSED if CLOSED in stop else f"{said}: " + "; ".join(stop)
            self.log(f"row guard, {self.screen}: STOPPED {stage}: {text}")
            raise NearRow(f"{stage} the solve: {text}")
        if not near:
            far = "" if secret else f"; nearest {nearest[1]}, {100 * nearest[0]:.1f}% off" if nearest[1] else "; no comparable row"
            self.log(f"row guard, {self.screen}: {stage} {said}: clear{far}")

    def close(self):
        if self.open:
            raise Incomplete(f"{self.open} solves without a result")
        twins = ", ".join(f"row {i} {n} times" for i, n in sorted(self.hits.items())) or "none"
        self.log(f"row guard, {self.screen}: {self.count} solves compared, {self.failures} of them without a result; declared twins met: {twins}")


class _Solve:
    def __init__(self, guard, problem, inputs):
        self.guard, self.problem, self.inputs, self.done = guard, problem, inputs, False

    def __enter__(self):
        self.guard._compare(self.problem, self.inputs, "before")
        self.guard.count += 1
        self.guard.open += 1
        return self

    def result(self, **numbers):
        """Inputs and outcomes together; an input that is given again with another value counts as the outcome."""
        self._end()
        self.guard._compare(self.problem, {**self.inputs, **numbers}, "after")

    def failed(self, why):
        self._end()
        self.guard.failures += 1
        self.guard.log(f"row guard, {self.guard.screen}: no result: {why}")

    def _end(self):
        if self.done:
            raise Incomplete("one solve, one result: open the guard again for the next")
        self.done = True
        self.guard.open -= 1

    def __exit__(self, kind, exc, tb):
        if self.done:
            return False
        if kind is None:
            raise Incomplete(f"{self.problem}: the solve ended without result() or failed()")
        self.failed(kind.__name__)
        return False
