#!/usr/bin/env python3
"""Score the 1-D benchmark (B1D): answers in, tables out.

    python tools/b1d_score.py answers.json [--md tables.md] [--json tables.json]

The rules are reports/turbmom_ops/b1d/SPEC.md (sections 3 to 9 and 13); the answers format and the readings taken
where SPEC is open are reports/turbmom_ops/b1d/scoring.md.  Targets and bands come from the two frozen row files.
Nothing here runs a solver.  A status word in the answers is never used: it is compared with the status worked out
from the raw numbers, and a disagreement stops the run.  No rule depends on a column's name.

Exit status: 0 tables written, 2 answers refused.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
B1D = ROOT / "reports" / "turbmom_ops" / "b1d"
ROW_FILES = (B1D / "rows.json", B1D / "rows_f7_f5t.json")
FORMAT = "b1d-answers-1"

FAMILIES = ("F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8")
FAMILY_NAMES = {"F1": "pressure-driven", "F2": "shear-driven", "F3": "rotation, curvature", "F4": "transpiration",
                "F5": "roughness", "F6": "supersonic", "F7": "free shear", "F8": "accelerating layer"}
STATES = ("turbulent", "laminar", "unconverged", "cannot run")           # a start of one solve
ROW_STATES = ("turbulent", "laminar", "not unique", "unconverged", "cannot run")
SINGLE_CODE_FORBIDDEN = ("channel", "pipe", "couette")                    # SPEC section 8: every model is covered
N_MAX = 25600
AMBIENT_LEVELS = 9                                                        # levels j = 0..8, or 0 to 8 reductions
DOMAIN_MAX = {"free": 5, "sink": 2}                                       # the first domain and its doublings
EPS = 1e-9                                                                # rounding slack on "inside" and "within"
REFERENCES = {"S-A": "S-A (with f_t2)", "k-omega-2006": "k-omega 2006", "SST": "SST 1994"}   # SPEC section 7
NO_FORM = "no defined form"
F7_LABEL = "calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known"
NO_DATA_CLASSES = "heated, stratified, Ekman, oscillating, Taylor-Couette"
REPORTED_ELSEWHERE = "homogeneous shear, strain and rotation, isotropic decay"


DEAN = "no Dean cells: the reference averages over them, so a miss may come from them as well as from the rule"


class Refused(ValueError):
    """the answers cannot be scored."""


# ---------------------------------------------------------------------------------------------------------------- rows

def load_rows(paths=ROW_FILES):
    """{row_id: row} of the frozen files, in file order, with `scored` and `flow_kind` set."""
    rows = {}
    for path in paths:
        for row in json.loads(Path(path).read_text(encoding="utf-8"))["rows"]:
            row = dict(row)
            row.setdefault("scored", True)
            row["flow_kind"] = "free" if row["family"] == "F7" else "sink" if row["flow"] == "sink_flow" else "wall"
            if row["row_id"] in rows:
                raise Refused(f"row id {row['row_id']} appears twice in the row files")
            rows[row["row_id"]] = row
    return rows


def is_absolute(row):
    return row["value_unit"].startswith("absolute")


def step2_limit(row, value):
    """the largest change SPEC section 4 step 2 allows at `value`, in the units of the value."""
    w = row["w"]
    if is_absolute(row):
        return min(1e-3 * abs(row["value_centre"]), w / 5)
    return (1e-3 if w is None else min(1e-3, w / 5)) * abs(value)


def solve_names(row):
    """Delta U+ needs a smooth and a rough solution (SPEC section 4); every other row needs one."""
    return ("smooth", "rough") if row["quantity"] == "dU+" else ("main",)


def inputs_of(row):
    return {k: v for k, v in row["case_inputs"].items() if k != "note"}


# -------------------------------------------------------------------------------------------------------------- reading

def _no_constant(name):
    raise Refused(f"non-finite value {name} in the answers")


def _no_duplicate_keys(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise Refused(f"duplicate key {k!r} in the answers")
        out[k] = v
    return out


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def read_answers(path, data=None):
    try:
        data = Path(path).read_bytes() if data is None else data
        return json.loads(data.decode("utf-8"), parse_constant=_no_constant,
                          object_pairs_hook=_no_duplicate_keys)
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        raise Refused(f"the answers are not JSON: {e}") from None


def _check_finite(obj, where):
    if isinstance(obj, float) and not math.isfinite(obj):
        raise Refused(f"non-finite value at {where}")
    if isinstance(obj, dict):
        for k, v in obj.items():
            _check_finite(v, f"{where}.{k}")
    if isinstance(obj, list):
        for i, v in enumerate(obj):
            _check_finite(v, f"{where}[{i}]")


def _keys(obj, where, required, optional=()):
    if not isinstance(obj, dict):
        raise Refused(f"{where}: an object is expected")
    missing = [k for k in required if k not in obj]
    unknown = [k for k in obj if k not in required and k not in optional]
    if missing:
        raise Refused(f"{where}: missing {', '.join(missing)}")
    if unknown:
        raise Refused(f"{where}: unknown key {', '.join(unknown)}")


def _number(x, where):
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        raise Refused(f"{where}: a number is expected, got {x!r}")
    return x


def _same(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return math.isclose(a, b, rel_tol=1e-12, abs_tol=0.0)
    return a == b


# ------------------------------------------------------------------------------------------------------------ statuses

def _within(diff, limit):
    return abs(diff) <= limit * (1 + EPS)


def _sequence_item(item, row, siblings, where):
    """[(value, limit)] of one entry of an ambient or domain sequence."""
    if row["flow_kind"] == "free":
        v = _number(item, where)
        return [(v, step2_limit(row, v))]
    _keys(item, where, ("Re_theta", "H"))                 # SPEC section 4: Re_theta and H stop changing
    return [(_number(item[q], where), step2_limit(siblings[q], item[q])) for q in ("Re_theta", "H")]


def _changes_ok(seq, row, siblings, where, strict):
    """True/False per successive pair of a sequence: the change is inside the step-2 limit."""
    items = [_sequence_item(x, row, siblings, f"{where}[{i}]") for i, x in enumerate(seq)]
    ok = []
    for a, b in zip(items, items[1:]):
        if strict:                                         # "by less than the step-2 limit" (free shear)
            ok.append(all(abs(vb - va) < lim * (1 - EPS) for (va, _), (vb, lim) in zip(a, b)))
        else:
            ok.append(all(_within(vb - va, lim) for (va, _), (vb, lim) in zip(a, b)))
    return ok


def check_ambient_null(start, where):
    """a sink model whose ambient is fixed says why, and what it is: no ambient k or omega (SPEC section 4)."""
    a = start.get("ambient_null")
    if a is None:
        raise Refused(f"{where}: ambient_sequence null needs ambient_null with a reason")
    _keys(a, f"{where}.ambient_null", ("reason", "k", "omega"))
    if not (isinstance(a["reason"], str) and a["reason"].strip()):
        raise Refused(f"{where}.ambient_null.reason: say why there is no ambient sequence")
    for q in ("k", "omega"):
        if a[q] is not None and _number(a[q], f"{where}.ambient_null.{q}") != 0:
            raise Refused(f"{where}.ambient_null: a non-zero ambient {q} needs the ambient sequence of SPEC section 4")


def check_reaches(n, where):
    """doubling from the starting grid must arrive at N_MAX (both counted in intervals, as in the solver)."""
    times, rest = divmod(N_MAX, n)
    if rest or times & (times - 1):
        raise Refused(f"{where}: a grid of {n} intervals cannot reach {N_MAX} by doubling, so SPEC's finest grid "
                      "cannot be tried")


def domain_settled(start, row, siblings, where):
    """True: the last doubling changes nothing.  False: every allowed doubling was made and it still does.  A
    sequence that stops earlier, or goes on after it settled, is not the procedure and is refused."""
    most = DOMAIN_MAX[row["flow_kind"]]
    seq = start.get("domain_sequence")
    if not isinstance(seq, list) or not 2 <= len(seq) <= most:
        raise Refused(f"{where}.domain_sequence: 2 to {most} entries are expected")
    ok = _changes_ok(seq, row, siblings, f"{where}.domain_sequence", strict=False)
    if any(ok[:-1]):
        raise Refused(f"{where}.domain_sequence goes on after it had settled")
    if not ok[-1] and len(seq) < most:
        raise Refused(f"{where}.domain_sequence stops before it settled and before its allowed repeats")
    return ok[-1]


def start_state(start, row, siblings, where):
    """(state, value or None, reason) of one start of one solve, from its raw numbers.  A procedure left
    unfinished is refused: it is not a result of the model."""
    kind = row["flow_kind"]
    base = ("start", "status", "iteration_converged")
    numbers = ("grids", "values", "value_tight", "tol", "tol_tight", "nut_max")
    special = ("ambient_sequence", "domain_sequence") if kind != "wall" else ()
    special += ("ambient_null",) if kind == "sink" else ()
    _keys(start, where, base, numbers + special + ("cannot_run", "grid", "attempts"))
    if start["status"] not in STATES:
        raise Refused(f"{where}: unknown status {start['status']!r}")
    if not isinstance(start["iteration_converged"], bool):
        raise Refused(f"{where}.iteration_converged: true or false is expected")
    values = start.get("values")
    if values is not None:
        if not isinstance(values, list) or len(values) != 2:
            raise Refused(f"{where}.values: two values are expected, on n and 2n points")
        for v in values:
            _number(v, f"{where}.values")
    value = values[1] if values else None
    if start.get("ambient_null") is not None:              # whatever became of the start
        check_ambient_null(start, where)

    def done(state, reason=""):
        if state != start["status"]:
            raise Refused(f"{where}: the answers say {start['status']!r}, the numbers give {state!r}"
                          + (f" ({reason})" if reason else ""))
        return state, value, reason

    def need(*names):
        for k in names:
            if start.get(k) is None:
                raise Refused(f"{where}: missing {k}")

    why_not = start.get("cannot_run")
    if why_not is not None:
        if why_not != NO_FORM:
            raise Refused(f"{where}.cannot_run: only 'no defined form'; an ambient sequence that does not settle is "
                          "worked out from ambient_sequence")
        value = None
        return done("cannot run", why_not)
    if not start["iteration_converged"]:
        grid, attempts = start.get("grid"), start.get("attempts")
        if type(grid) is int and 0 < grid <= N_MAX:
            check_reaches(grid, where)
        if not (type(grid) is int and 0 < grid <= N_MAX and isinstance(attempts, list) and attempts
                and all(isinstance(a, str) and a for a in attempts)):
            raise Refused(f"{where}: an iteration that did not converge is recorded with grid (intervals, up to "
                          f"{N_MAX}) and attempts (what was tried, a list of strings)")
        return done("unconverged", f"the iteration did not converge on {grid} intervals; tried: {', '.join(attempts)}")

    if kind != "wall":
        if "ambient_sequence" not in start:
            raise Refused(f"{where}: ambient_sequence is required for this row")
        seq = start["ambient_sequence"]
        if seq is None:
            if kind == "free":
                raise Refused(f"{where}: free shear has an ambient sequence for every model")
            check_ambient_null(start, where)
        else:
            if start.get("ambient_null") is not None:
                raise Refused(f"{where}: ambient_null goes with ambient_sequence null only")
            if not isinstance(seq, list) or not 2 <= len(seq) <= AMBIENT_LEVELS:
                raise Refused(f"{where}.ambient_sequence: 2 to {AMBIENT_LEVELS} entries are expected")
            ok = _changes_ok(seq, row, siblings, f"{where}.ambient_sequence", strict=kind == "free")
            if any(ok[:-1]):
                raise Refused(f"{where}.ambient_sequence goes on after it had settled")
            if not ok[-1]:
                if len(seq) < AMBIENT_LEVELS:
                    raise Refused(f"{where}.ambient_sequence stops before it settled and before level 8")
                value = None
                return done("cannot run", "the ambient sequence does not settle")

    # free shear: the domain is settled before steps 2 and 3 are applied on it (SPEC section 4)
    if kind == "free" and not domain_settled(start, row, siblings, where):
        return done("unconverged", "doubling the domain still changes the result after every allowed repeat")

    need("grids", "values", "nut_max")
    grids = start["grids"]
    if not (isinstance(grids, list) and len(grids) == 2 and all(type(n) is int and n > 0 for n in grids)):
        raise Refused(f"{where}.grids: two positive integers are expected")
    if grids[1] != 2 * grids[0]:
        raise Refused(f"{where}.grids: step 2 is on n and 2n points")
    if grids[1] > N_MAX:
        raise Refused(f"{where}.grids: the finest grid is {N_MAX} intervals")
    check_reaches(grids[1], where)
    nut = _number(start["nut_max"], f"{where}.nut_max")
    lim = step2_limit(row, value)
    if not _within(values[1] - values[0], lim):
        if grids[1] < N_MAX:
            raise Refused(f"{where}: step 2 is not met on {grids[1]} intervals and the doubling stopped below {N_MAX}")
        return done("unconverged", f"step 2 is not met on the finest grid, {N_MAX} intervals")

    need("value_tight", "tol", "tol_tight")
    tight, tol, tol_tight = (_number(start[k], f"{where}.{k}") for k in ("value_tight", "tol", "tol_tight"))
    if not 0 < tol_tight <= tol / 10 * (1 + EPS):
        raise Refused(f"{where}: step 3 needs a tolerance tenfold tighter than {tol}")
    if not abs(tight - values[1]) < lim / 10 * (1 - EPS):
        return done("unconverged", "step 3: the tighter tolerance changes the value by a tenth of the limit or more")
    if kind == "sink" and not domain_settled(start, row, siblings, where):
        return done("unconverged", "doubling the domain changes the result")
    if nut < (1e-4 if kind == "free" else 1.0):
        return done("laminar")
    return done("turbulent")


def solve_state(starts, row, value_pair):
    """SPEC section 4 step 4 for one solve: two (state, value, reason) triples."""
    states = [s[0] for s in starts]
    if "unconverged" in states:                            # "whatever the other start gives"
        return "unconverged"
    if "cannot run" in states:
        return "cannot run"
    if states == ["laminar", "laminar"]:
        return "laminar"
    if "laminar" in states:
        return "not unique"
    a, b = value_pair
    return "turbulent" if _within(b - a, step2_limit(row, a)) else "not unique"


def row_state(answer, row, siblings, where):
    """(state, value, printed values of both starts, reasons, no defined form) of one answered row."""
    names = solve_names(row)
    _keys(answer["solves"], f"{where}.solves", names)
    per_solve, raw, no_form = {}, {}, False
    for name in names:
        solve = answer["solves"][name]
        _keys(solve, f"{where}.solves.{name}", ("starts",))
        starts = solve["starts"]
        if not (isinstance(starts, list) and len(starts) == 2 and
                [s.get("start") if isinstance(s, dict) else None for s in starts] == [1, 2]):
            raise Refused(f"{where}.solves.{name}: two starts are expected, start 1 and start 2 in that order")
        got = [start_state(s, row, siblings, f"{where}.solves.{name}.start{i + 1}") for i, s in enumerate(starts)]
        declared = [s.get("cannot_run") == NO_FORM for s in starts]
        if any(declared) and not all(declared):
            raise Refused(f"{where}.solves.{name}: {NO_FORM!r} is declared by both starts or by neither")
        no_form = no_form or all(declared)
        per_solve[name] = (solve_state(got, row, [g[1] for g in got]), got)
        raw[name] = starts

    reasons = [f"{name} start {i + 1}: {g[2]}" for name, (_, got) in per_solve.items()
               for i, g in enumerate(got) if g[2]]
    states = [s for s, _ in per_solve.values()]

    def combine(i, k=None):
        """the row's number from start i: value on grid k, or at the tighter tolerance (k None)."""
        def one(name):
            s = raw[name][i]
            return s["value_tight"] if k is None else s["values"][k]
        return one("main") if names == ("main",) else one("smooth") - one("rough")

    both = []
    for i in range(2):
        have = all(per_solve[n][1][i][1] is not None for n in names)
        both.append(combine(i, 1) if have else None)

    if no_form:                                            # the rule has no form here: nothing else can decide
        return "cannot run", None, both, reasons, no_form
    for state in ("unconverged", "cannot run", "not unique", "laminar"):
        if state in states:
            return state, None, both, reasons, no_form

    if names != ("main",):                                 # the scored difference meets steps 2 to 4 as well
        lim = step2_limit(row, row["value_centre"])
        for i in range(2):
            if not _within(combine(i, 1) - combine(i, 0), lim):
                if min(raw[n][i]["grids"][1] for n in names) < N_MAX:
                    raise Refused(f"{where}: Delta U+ differs between the two grids by more than the limit and the "
                                  f"doubling stopped below {N_MAX}")
                return "unconverged", None, both, reasons + ["step 2: Delta U+ differs between the grids"], no_form
            if not abs(combine(i) - combine(i, 1)) < lim / 10 * (1 - EPS):
                return "unconverged", None, both, reasons + ["step 3: Delta U+ moves at the tighter tolerance"], no_form
        if not _within(both[1] - both[0], lim):
            return "not unique", None, both, reasons + ["the two starts give different Delta U+"], no_form
    return "turbulent", both[0], both, reasons, no_form


def signed_error(row, value):
    c = row["value_centre"]
    return value - c if is_absolute(row) else (value - c) / abs(c)


def inside(err, row, factor=1.0):
    return abs(err) <= factor * row["w"] * (1 + EPS)                    # w is in the units of the error


# ------------------------------------------------------------------------------------------------------------- answers

SIDE_WHERE = {
    "inertial_frame": lambda r: r["flow"] in ("rotating_channel", "rotating_pipe"),
    "rotation_curvature": lambda r: r["family"] == "F3",
    "wilcox_transpiration": lambda r: r["family"] == "F4",
    "ambient_sensitivity": lambda r: True,
    "profile": lambda r: True,
}


def check_side(side, row, where):
    _keys(side, where, (), tuple(SIDE_WHERE))
    for key, val in side.items():
        if not SIDE_WHERE[key](row):
            raise Refused(f"{where}.{key}: SPEC has no such column on row {row['row_id']}")
        if key == "ambient_sensitivity":
            if not isinstance(val, dict):
                raise Refused(f"{where}.{key}: an object of named numbers is expected")
            for k, v in val.items():
                _number(v, f"{where}.{key}.{k}")
        elif key == "profile":
            if not isinstance(val, list):
                raise Refused(f"{where}.{key}: a list is expected")
            for i, p in enumerate(val):
                _keys(p, f"{where}.{key}[{i}]", ("wall", "window", "rms"))
                if not (isinstance(p["wall"], str) and isinstance(p["window"], str)):
                    raise Refused(f"{where}.{key}[{i}]: wall and window are strings")
                _number(p["rms"], f"{where}.{key}[{i}].rms")
                for t in row.get("t2") or []:
                    if t["wall"] == p["wall"] and (t.get(p["window"]) or {}).get("skipped"):
                        raise Refused(f"{where}.{key}[{i}]: the {p['window']} window is skipped for this wall")
        else:
            _number(val, f"{where}.{key}")


SECTION8 = ("laminar", "manufactured")                                    # SPEC section 8, checks 1 and 2


def check_section8(sec, flows, where):
    if not isinstance(sec, dict):
        raise Refused(f"{where}: an object of flows is expected")
    for flow, checks in sec.items():
        if flow not in flows:
            raise Refused(f"{where}: unknown flow {flow!r}")
        _keys(checks, f"{where}.{flow}", SECTION8)
        for name in SECTION8:
            c = checks[name]
            _keys(c, f"{where}.{flow}.{name}", ("result", "log"))
            if c["result"] not in ("pass", "fail", "not done"):
                raise Refused(f"{where}.{flow}.{name}.result: pass, fail or not done")
            if not (isinstance(c["log"], str) and c["log"]) and not (c["result"] == "not done" and c["log"] is None):
                raise Refused(f"{where}.{flow}.{name}.log: the path of the log")
    return sec


def passed_section8(sec, flow):
    return flow in sec and all(sec[flow][name]["result"] == "pass" for name in SECTION8)


def evaluate(doc, rows):
    """columns and {(row_id, column): result} of an answers document."""
    _check_finite(doc, "answers")
    _keys(doc, "answers", ("format", "columns", "answers"), ("invented",))
    if doc["format"] != FORMAT:
        raise Refused(f"answers.format must be {FORMAT!r}")
    if not isinstance(doc["columns"], dict) or not doc["columns"]:
        raise Refused("answers.columns: at least one column")
    keys = {k for r in rows.values() for k in r["cal"]}
    columns = {}
    for name, col in doc["columns"].items():
        _keys(col, f"columns.{name}", ("cal_key", "reference"), ("wilcox_rough_condition", "section8"))
        if col["reference"] is not None and col["reference"] not in list(REFERENCES):
            raise Refused(f"columns.{name}.reference: null or one of {list(REFERENCES)}")
        if col["cal_key"] is not None and col["cal_key"] not in sorted(keys):
            raise Refused(f"columns.{name}.cal_key: null or one of {sorted(keys)}")
        columns[name] = dict(cal_key=col["cal_key"], reference=col["reference"], wilcox=bool(col.get("wilcox_rough_condition", False)),
                             section8=check_section8(col.get("section8", {}), {r["flow"] for r in rows.values()},
                                                     f"columns.{name}.section8"),
                             provenance=[])

    sink = {}
    for r in rows.values():
        if r["flow_kind"] == "sink":
            sink.setdefault(r["case_inputs"]["K"], {})[r["quantity"]] = r

    results, single, second = {}, {}, {}
    if not isinstance(doc["answers"], list):
        raise Refused("answers.answers: a list is expected")
    for i, a in enumerate(doc["answers"]):
        where = f"answers[{i}]"
        _keys(a, where, ("row_id", "column", "inputs", "status", "single_code", "provenance", "solves"),
              ("second_code", "side"))
        rid, col = a["row_id"], a["column"]
        if not (isinstance(rid, str) and isinstance(col, str)):
            raise Refused(f"{where}: row_id and column are strings")
        if rid not in rows:
            raise Refused(f"{where}: unknown row id {rid!r}")
        if col not in columns:
            raise Refused(f"{where}: column {col!r} is not declared")
        where = f"{rid} [{col}]"
        if (rid, col) in results:
            raise Refused(f"{where}: duplicate answer")
        row = rows[rid]
        want = inputs_of(row)
        got = a["inputs"]
        if not isinstance(got, dict) or set(got) != set(want) or any(not _same(got[k], want[k]) for k in want):
            raise Refused(f"{where}: the inputs differ from the frozen ones: {got} against {want}")
        _keys(a["provenance"], f"{where}.provenance", ("commit", "script"))
        if not all(isinstance(v, str) and v for v in a["provenance"].values()):
            raise Refused(f"{where}.provenance: commit and script are non-empty strings")
        if a["provenance"] not in columns[col]["provenance"]:
            columns[col]["provenance"].append(a["provenance"])
        if a["status"] not in ROW_STATES:
            raise Refused(f"{where}: unknown status {a['status']!r}")

        siblings = sink.get(row["case_inputs"]["K"]) if row["flow_kind"] == "sink" else None
        state, value, both, reasons, no_form = row_state(a, row, siblings, where)
        if state != a["status"]:
            raise Refused(f"{where}: the answers say {a['status']!r}, the numbers give {state!r}"
                          + (f" ({'; '.join(reasons)})" if reasons else ""))

        if not isinstance(a["single_code"], bool):
            raise Refused(f"{where}.single_code: true or false is expected")
        if a["single_code"] and row["flow"] in SINGLE_CODE_FORBIDDEN:
            raise Refused(f"{where}: SPEC section 8 requires a second code on the {row['flow']}")
        if single.setdefault((row["flow"], col), a["single_code"]) != a["single_code"]:
            raise Refused(f"{where}: single_code differs between rows of the flow {row['flow']}")
        if not a["single_code"] and "second_code" in a:
            _keys(a["second_code"], f"{where}.second_code", ("max_rel_difference",))
            d = _number(a["second_code"]["max_rel_difference"], f"{where}.second_code")
            if second.setdefault((row["flow"], col), d) != d:
                raise Refused(f"{where}: second_code differs between rows of the flow {row['flow']}; it is the check "
                              "of the flow and column pair")
        elif not a["single_code"] and state != "cannot run":            # no solution, nothing to compare
            raise Refused(f"{where}: second_code is required unless the pair is single-code")
        side = a.get("side", {})
        check_side(side, row, f"{where}.side")

        res = dict(state=state, value=value, starts=both, reasons=reasons, error=None, near=False,
                   no_form=no_form, worked_out=None,
                   single_code=a["single_code"], side=side, straddle=False,
                   ambient=sorted({t["ambient_null"]["reason"] for v in a["solves"].values() for t in v["starts"]
                                   if t.get("ambient_null") is not None}))
        if state != "turbulent":
            res["status"] = state
        else:
            res["error"] = signed_error(row, value)
            if not row["scored"]:
                res["status"] = "reported"
            else:
                res["status"] = "pass" if inside(res["error"], row) else "fail"
                res["near"] = res["status"] == "fail" and inside(res["error"], row, 2.0)
                res["straddle"] = inside(res["error"], row) != inside(signed_error(row, both[1]), row)
        results[rid, col] = res

    # SPEC section 8, "before a row is scored"
    agrees = lambda d: abs(d) <= 1e-3 * (1 + EPS)
    covered = {flow for (flow, col), d in second.items()
               if agrees(d) and passed_section8(columns[col]["section8"], flow)}
    for (rid, col), res in results.items():
        if res["no_form"]:                                 # checks that cannot exist cannot be passed: it fails
            res["reasons"] = res["reasons"] or [NO_FORM]
            continue
        flow, why = rows[rid]["flow"], []
        if not passed_section8(columns[col]["section8"], flow):
            why.append("check not passed: checks 1 and 2 of SPEC section 8 for this flow and column")
        if (flow, col) in second and not agrees(second[flow, col]):
            why.append("codes disagree: by more than 0.1% (SPEC section 8)")
        if flow not in covered:
            why.append("check not passed: no column that passed checks 1 and 2 has an agreeing second code on this "
                       "flow (SPEC section 8)")
        if why:
            res.update(worked_out=res["status"], status="not run", value=None, error=None, near=False,
                       straddle=False, reasons=why + res["reasons"])
    return columns, results


# -------------------------------------------------------------------------------------------------------------- scores

def fitted_class(row, cal_key):
    """'fitted', 'not fitted', 'not known' or 'no label', from the label stored in the row."""
    label = row["cal"].get(cal_key) if cal_key else None
    if label is None:
        return "no label"
    if label.startswith("cal"):
        return "fitted"
    if label.startswith("not a calibration row"):
        return "not fitted"
    return "not known"


def _mean(xs):
    return sum(xs) / len(xs)


def tally(rows, ids, column, results):
    """rows passed at w/2, w and 2w among the scored rows `ids` of one column."""
    out = dict(rows=len(ids), run=0, half=0, pass_=0, double=0)
    for rid in ids:
        r = results.get((rid, column))
        if r is None or r["status"] == "not run":
            continue
        out["run"] += 1
        if r["status"] in ("pass", "fail"):
            out["half"] += inside(r["error"], rows[rid], 0.5)
            out["pass_"] += r["status"] == "pass"
            out["double"] += inside(r["error"], rows[rid], 2.0)
    return out


def scores(rows, columns, results):
    scored = [r for r in rows.values() if r["scored"]]
    tree = {}
    for r in scored:
        tree.setdefault(r["family"], {}).setdefault(r["flow"], []).append(r["row_id"])
    flows, families, passed, fitted = {}, {}, {}, {}
    for col, meta in columns.items():
        for fam in (f for f in FAMILIES if f in tree):
            vals = []
            for flow, ids in tree[fam].items():
                t = tally(rows, ids, col, results)
                complete = t["run"] == t["rows"]
                sc = t["pass_"] / t["rows"] if complete else None
                flows[fam, flow, col] = dict(score=sc, run=t["run"], rows=t["rows"], passed=t["pass_"],
                                             single_code=any((i, col) in results and results[i, col]["single_code"]
                                                             for i in ids))
                vals.append(sc)
            ids = [i for v in tree[fam].values() for i in v]
            families[fam, col] = dict(score=None if None in vals else _mean(vals),
                                      single_code=any(flows[fam, f, col]["single_code"] for f in tree[fam]))
            passed[fam, col] = tally(rows, ids, col, results)
            groups = {}
            for i in ids:
                groups.setdefault(fitted_class(rows[i], meta["cal_key"]), []).append(i)
            fitted[fam, col] = {g: tally(rows, v, col, results) for g, v in groups.items()}
        passed["all", col] = tally(rows, [r["row_id"] for r in scored], col, results)

    entering = [f for f in FAMILIES if f in tree and all(families[f, c]["score"] is not None for c in columns)]
    headline = {}
    for name, fams in (("with F7", entering), ("without F7", [f for f in entering if f != "F7"])):
        ok = bool(fams) and (name == "without F7" or "F7" in fams)
        left_out = [f for f in FAMILIES if f in tree and f not in entering and (name == "with F7" or f != "F7")]
        headline[name] = dict(
            families=fams if ok else [], left_out=left_out,
            label=label_of(name == "with F7" and "F7" in fams and "F5" in fams),
            columns={c: dict(score=_mean([families[f, c]["score"] for f in fams]) if ok else None,
                             single_code=any(families[f, c]["single_code"] for f in fams) if ok else False)
                     for c in columns})
    return dict(tree=tree, flows=flows, families=families, passed=passed, fitted=fitted, headline=headline)


def label_of(whole):
    return "1-D" if whole else "wall-bounded 1-D"


def complete_1d(rows, results, cols):
    """every F7 and transitional-roughness scored row is run for every column of `cols`."""
    ids = [r["row_id"] for r in rows.values()
           if r["scored"] and (r["family"] == "F7" or r["flow"] == "rough_wall_transitional")]
    return all((i, c) in results and results[i, c]["status"] != "not run" for i in ids for c in cols)


# --------------------------------------------------------------------------------------------------------------- notes

def second_route(row):
    """SPEC section 11 item 5: how a centre was checked, for the rows that stand on the transcription alone."""
    if row["flow"] in ("annulus_axial", "sink_flow") or row["row_id"].startswith(("cp_corenflos", "cp_cheng")):
        return "no second route"
    if row["flow"] in ("channel", "couette") or row["quantity_group"] == "rough_channel.dU":
        return "second route does not test the scored number"
    return ""


def wide(row):
    return row["w"] is not None and row["w"] > 0.25 * (abs(row["value_centre"]) if is_absolute(row) else 1.0)


def narrow(row):
    return row["w"] is not None and row["w"] < 0.002 * (abs(row["value_centre"]) if is_absolute(row) else 1.0)


def notes_for(rows, ids):
    """the notes of SPEC sections 3, 5, 9 and 13 that apply to a table over the rows `ids`."""
    sel = [rows[i] for i in ids]
    wall_all = [r for r in rows.values() if r["family"] != "F7" and r["flow"] != "rough_wall_transitional"]
    have = lambda test: any(test(r) for r in sel)
    out = []
    seen = sum(bool(r["seen"]["seen"]) for r in wall_all)
    other = [r for r in rows.values() if r not in wall_all]
    every = all(r["seen"]["seen"] for r in other)
    out.append(f"Not blind: our code had touched the data of {seen} of the {len(wall_all)} wall-bounded rows before "
               "the benchmark existed" + (", and every F7 and transitional row was seen" if every else "")
               + ". Neither the rows nor the bands were set blind, and the band rule moved known results, mostly in "
               "favour of the reference models.")
    out.append("Not comparable with scores from SU2 or from benchmark v7.")
    out.append(f"Classes with no data here: {NO_DATA_CLASSES}. Reported, never scored: round wake, mixing layer "
               f"r = 0.9, {REPORTED_ELSEWHERE}.")
    flagged = [r["row_id"] for r in sel if wide(r)]
    if flagged:
        out.append(f"Band wider than 25% of its centre (flagged): {', '.join(flagged)}.")
    thin = [r["row_id"] for r in sel if narrow(r)]
    if thin:
        out.append(f"Warning, band narrower than 0.2% (the solver check is 0.1%): {', '.join(thin)}.")
    if have(lambda r: r in wall_all):
        floor = sum(r["w_set"] == "w_iii" for r in wall_all)
        out.append(f"{floor} of the {len(wall_all)} wall-bounded bands are the chosen floor, not a measured "
                   "uncertainty.")
        out.append("Results may be called converged 1-D scores on the wall-bounded 1-D rows.")
    self_ = [f"{r['row_id']} {100 * r['w']:.1f}%" for r in sel if r in wall_all and r["w_set"] == "w_c"]
    if self_:
        out.append(f"Bands set by the source against itself: {', '.join(self_)}. The two moving-wall rows catch large "
                   "errors only.")
    if have(lambda r: r["row_id"].endswith(".CP2") and r["row_id"].startswith("cp_kkh")):
        out.append("Couette-Poiseuille KKH CP2: its two walls are not independent tests. A rule that obeys the force "
                   "balance passes both only if its fixed wall lands between 0 and +0.91%.")
    if have(lambda r: r["row_id"].startswith("superpipe")):
        out.append("Superpipe: the source states ± with no level, so the figure is doubled (2.2% on lambda). Rows 18f "
                   "and 21f (±5.5%) separate models poorly, and their independent evidence lies on the low side only.")
    if have(lambda r: r["row_id"] in ("open_channel.Ub.Re3009", "open_channel.Ub.Re6010")):
        out.append("Open channel at Re_tau 3009 and 6010: 0.3% is probably too tight, because independent simulations "
                   "at lower Re_tau differ from this source by 0.5 to 1.2%.")
    marks = [second_route(r) for r in sel]
    if any(marks):
        allm = [second_route(r) for r in wall_all]
        none = allm.count("no second route")
        out.append(f"{none} centres have no second route and {len([m for m in allm if m]) - none} more are checked "
                   "only indirectly; they stand on the transcription alone and are marked so. The open channel centre "
                   "at Re_tau 994 and the supersonic channel centres are themselves profile integrals.")
    if have(lambda r: r["flow"] == "curved_channel"):
        out.append("Curved channel: one-dimensional in r, with no Dean cells. The reference averages over them, so a "
                   "miss may come from the missing cells as well as from the rule.")
    if have(lambda r: r["flow"] == "rough_wall" and r["quantity"] == "lambda"):
        out.append("Wilcox's roughness condition is stated up to k_s+ of about 400; the Nikuradse rows go to about "
                   "3000. A result of that condition there is an extrapolation.")
    if have(lambda r: r["family"] == "F7"):
        out.append(f"F7: {F7_LABEL}. A pass means inside the scatter of measured spreading rates, not accuracy and "
                   "not prediction. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order "
                   "them. The bands and the jet averaging window were not set blind. The similarity forms drop terms "
                   "that the measured flows keep.")
    if have(lambda r: r["flow"] == "rough_wall_transitional"):
        out.append("Transitional roughness: the rows test the shape of the transition for a given k_s, not drag from "
                   "geometry. The two Barros bands (0.15) equal our own digitisation error, and their half-height "
                   "comes from the facility's description. The graphite row at Re_tau 90 also tests the smooth "
                   "channel near relaminarisation. k_s/delta is 0.145 to 0.222 on three rows.")
    out.append("Calibration labels of the 108 wall-bounded rows and of F7 follow different standards; they are to be "
               "reconciled before any count is compared across families.")
    return out


# ------------------------------------------------------------------------------------------------------------- tables

def build(doc, rows=None, answers_sha=None):
    """the whole result as plain data.  `answers_sha`: of the answers file; without a file, of the document."""
    rows = rows or load_rows()
    columns, results = evaluate(doc, rows)
    s = scores(rows, columns, results)
    cols = list(columns)
    whole = complete_1d(rows, results, cols)
    scored_ids = [r["row_id"] for r in rows.values() if r["scored"]]

    def row_out(rid, col):
        row, r = rows[rid], results.get((rid, col))
        out = dict(row_id=rid, family=row["family"], flow=row["flow"], centre=row["value_centre"], band=row["w"],
                   band_unit="U+" if is_absolute(row) else "fraction of the centre",
                   fitted=fitted_class(row, columns[col]["cal_key"]), cal_label=row["cal"].get(columns[col]["cal_key"]))
        marks = []
        if r is None:
            out.update(status="not run", value=None, starts=[None, None], error=None, near=False, single_code=False,
                       side={}, reasons=["no answer given"], worked_out=None)
        else:
            out.update({k: r[k] for k in ("status", "value", "starts", "error", "near", "single_code", "side",
                                          "reasons", "worked_out")})
            if r["straddle"]:
                marks.append("the two starts fall on different sides of the band")
        if out["near"]:
            marks.append("near")
        if out["single_code"]:
            marks.append("single-code")
        if out["fitted"] == "fitted":
            marks.append("fitted")
        if wide(row):
            marks.append("wide band")
        if narrow(row):
            marks.append("narrow band: warning")
        if second_route(row):
            marks.append(second_route(row))
        if row["flow"] == "curved_channel":
            marks.append(DEAN)
        if r is not None:
            marks += [f"no ambient sequence: {why}" for why in r["ambient"]]
        if columns[col]["wilcox"] and row["parameters"].get("k_s_plus", 0) > 400:
            marks.append("extrapolation of the roughness condition")
        marks += row.get("limits", [])
        out["marks"] = marks
        return out

    def note_block(ids):
        return notes_for(rows, ids)

    per_column = {c: dict(label=label_of(complete_1d(rows, results, [c])),
                          rows=[row_out(i, c) for i in scored_ids],
                          reported=[row_out(r["row_id"], c) for r in rows.values() if not r["scored"]])
                  for c in cols}
    fams = [f for f in FAMILIES if f in s["tree"]]
    return dict(
        invented=bool(doc.get("invented", False)), label=label_of(whole), columns=columns,
        left_out=s["headline"]["with F7"]["left_out"],
        reference_absent=[v for k, v in REFERENCES.items() if k not in {c["reference"] for c in columns.values()}],
        sha256={**{p.name: sha256(p.read_bytes()) for p in ROW_FILES},
                "answers": answers_sha or sha256(json.dumps(doc, sort_keys=True).encode()),
                Path(__file__).name: sha256(Path(__file__).read_bytes())},
        headline=s["headline"],
        families={f: {c: s["families"][f, c] for c in cols} for f in fams},
        flows={f: {flow: {c: s["flows"][f, flow, c] for c in cols} for flow in s["tree"][f]} for f in fams},
        rows_passed={k: {c: _plain(s["passed"][k, c]) for c in cols} for k in fams + ["all"]},
        fitted={f: {c: {g: _plain(t) for g, t in s["fitted"][f, c].items()} for c in cols} for f in fams},
        rows=per_column,
        notes=note_block(list(rows)), notes_scored=note_block(scored_ids))


def _plain(t):
    return dict(rows=t["rows"], run=t["run"], passed_half_w=t["half"], passed_w=t["pass_"], passed_2w=t["double"])


def _score(x, single=False):
    if x is None:
        return "—"
    return f"{100 * x:.1f}%" + (" (single-code)" if single else "")


def _num(x):
    return "—" if x is None else f"{x:.6g}"


def _err(x, unit):
    if x is None:
        return "—"
    return f"{x:+.3f} U+" if unit == "U+" else f"{100 * x:+.2f}%"


def _band(x, unit):
    if x is None:
        return "none"
    return f"{x:.3f} U+" if unit == "U+" else f"{100 * x:.2f}%"


def _table(head, body):
    line = lambda r: "| " + " | ".join(c.replace("|", "\\|").replace("\n", " ") for c in r) + " |"
    return [line(head), "|" + "---|" * len(head)] + [line(r) for r in body]


def partial(left_out):
    return f", partial: {', '.join(left_out)} left out" if left_out else ""


def _side(side):
    parts = []
    for k, v in side.items():
        if k == "profile":
            parts.append("profile RMS " + ", ".join(f"{p['wall']} {p['window']} {p['rms']:.4g}" for p in v))
        elif k == "ambient_sensitivity":
            parts.append("ambient sensitivity " + ", ".join(f"{n} {x:.4g}" for n, x in v.items()))
        else:
            parts.append(f"{k.replace('_', ' ')} {v:.6g} (not scored)")
    return "; ".join(parts)


def render(result, rows=None):
    """Markdown of a result of build()."""
    rows = rows or load_rows()
    cols = list(result["columns"])
    fams = list(result["families"])
    scored_ids = [r["row_id"] for r in rows.values() if r["scored"]]
    lines = [f"# B1D scores ({result['label']}){partial(result['left_out'])}", ""]
    hashes = "SHA-256: " + "; ".join(f"{k} {v}" for k, v in result["sha256"].items())
    absent = "Reference columns of SPEC section 7 absent: " + (", ".join(result["reference_absent"]) or "none") + "."
    if result["invented"]:
        lines += ["**THE ANSWERS ARE INVENTED. This is a test of the scoring script, not a result for any model.**", ""]
    for c in cols:
        meta = result["columns"][c]
        prov = "; ".join(f"{p['script']} @ {p['commit']}" for p in meta["provenance"]) or "no answers"
        lines.append(f"- Column **{c}**: fitted-row labels {meta['cal_key'] or 'none declared'}; {prov}.")

    def table(title, head, body, ids, label=None):
        lines.extend(["", f"## {title} ({label or result['label']})", ""] + _table(head, body) + [""])
        lines.extend(f"- {n}" for n in notes_for(rows, ids))
        lines.extend(["", absent, "", hashes])

    for name, h in result["headline"].items():
        if h["families"]:
            body = [[c, _score(h["columns"][c]["score"], h["columns"][c]["single_code"]),
                     f"{sum(result['rows_passed'][f][c]['passed_w'] for f in h['families'])} of "
                     f"{sum(result['rows_passed'][f][c]['rows'] for f in h['families'])}"] for c in cols]
            ids = [i for i in scored_ids if rows[i]["family"] in h["families"]]
            table(f"Headline {name}: mean of {', '.join(h['families'])} ({len(h['families'])} of {len(fams)} families)"
                  f"{partial(h['left_out'])}",
                  ["column", "headline", "rows passed in these families"], body, ids, h["label"])
        else:
            why = ("F7 does not enter: not all its rows are run for every column" if name == "with F7"
                   else "no family has all its rows run for every column")
            lines += ["", f"## Headline {name}: not available{partial(h['left_out'])}", "", why + "."]

    body = [[f"{f} {FAMILY_NAMES[f]}" + (f" [{F7_LABEL}]" if f == "F7" else "")]
            + [_score(result["families"][f][c]["score"], result["families"][f][c]["single_code"])
               + f" [{result['rows_passed'][f][c]['passed_w']}/{result['rows_passed'][f][c]['rows']}]" for c in cols]
            for f in fams]
    table("Family scores [rows passed]", ["family"] + cols, body, scored_ids)

    body = []
    for f in fams:
        for flow, per in result["flows"][f].items():
            body.append([f, flow] + [
                _score(per[c]["score"], per[c]["single_code"]) +
                (f" [{per[c]['passed']}/{per[c]['rows']}]" if per[c]["score"] is not None
                 else f" [{per[c]['run']} of {per[c]['rows']} run]") for c in cols])
    table("Flow scores [rows passed]", ["family", "flow"] + cols, body, scored_ids)

    body = []
    for f in fams + ["all"]:
        row = [f]
        for c in cols:
            t = result["rows_passed"][f][c]
            row.append(f"{t['passed_half_w']} / {t['passed_w']} / {t['passed_2w']} of {t['rows']} ({t['run']} run)")
        body.append(row)
    table("Rows passed at w/2 / w / 2w", ["family"] + cols, body, scored_ids)

    body = []
    for f in fams:
        for group in ("fitted", "not fitted", "not known", "no label"):
            if any(group in result["fitted"][f][c] for c in cols):
                row = [f, group]
                for c in cols:
                    t = result["fitted"][f][c].get(group)
                    row.append("—" if t is None else f"{t['passed_w']} of {t['rows']} ({t['run']} run)")
                body.append(row)
    table("Rows passed, fitted rows counted apart", ["family", "rows"] + cols, body, scored_ids)

    body = []
    for f in fams:
        for flow in result["flows"][f]:
            for c in cols:
                sec = result["columns"][c]["section8"].get(flow, {})
                body.append([flow, c] + [f"{sec[n]['result']} ({sec[n]['log'] or 'no log'})" if n in sec
                                         else "not done (no log)" for n in SECTION8])
    table("Solver checks 1 and 2 of SPEC section 8", ["flow", "column", "laminar exact solution",
                                                      "manufactured solution"], body, scored_ids)

    for c in cols:
        per = result["rows"][c]
        for key, title in (("rows", "Scored rows"), ("reported", "Reported rows, never counted")):
            body = []
            for r in per[key]:
                marks = "; ".join(r["marks"] + r["reasons"])
                both = " / ".join(_num(x) for x in r["starts"])
                status = r["status"]
                if r["worked_out"]:
                    status += f" (worked out: {r['worked_out']}, not scored)"
                body.append([r["row_id"], f"{r['centre']:.6g}", _band(r["band"], r["band_unit"]), status,
                             _num(r["value"]), both, _err(r["error"], r["band_unit"]), marks,
                             _side(r["side"]) or "none given"])
            table(f"{title}: {c}", ["row", "centre", "band w", "status", "value", "start 1 / start 2",
                                    "signed error", "marks", "side values and profile errors"],
                  body, [r["row_id"] for r in per[key]], per["label"])
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("answers")
    ap.add_argument("--md", help="write the Markdown tables here (default: stdout)")
    ap.add_argument("--json", help="write the tables as JSON here")
    args = ap.parse_args(argv)
    try:
        data = Path(args.answers).read_bytes()
        result = build(read_answers(args.answers, data), answers_sha=sha256(data))
    except Refused as e:
        print(f"refused: {e}", file=sys.stderr)
        return 2
    md = render(result)
    if args.md:
        Path(args.md).write_text(md, encoding="utf-8")
    else:
        sys.stdout.write(md)
    if args.json:
        Path(args.json).write_text(json.dumps(result, indent=1, ensure_ascii=False, allow_nan=False) + "\n",
                                   encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
