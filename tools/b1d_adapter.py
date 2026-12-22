#!/usr/bin/env python3
"""From the 1-D solvers' records to the answers file of tools/b1d_score.py (reports/turbmom_ops/b1d/adapter.md).

    python tools/b1d_adapter.py --records DIR --model sa [kw sst] --wall-root R1 --free-root R2 -o answers.json

Records are written by tools/b1d_run_rows.py.  The single-code mark, the second code's difference and the checks 1 and
2 of SPEC section 8 are read from the solvers' committed logs under R1 and R2.  Nothing is typed by hand and nothing is
compared here: the status words are the frozen scorer's own, worked out from the raw numbers.  A record or a log that
is missing, malformed or unfinished stops the run; nothing is written then.
"""
from __future__ import annotations

import argparse
import ast
import fcntl
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_score as S  # noqa: E402  (frozen; imported, never edited)

RECORD_FORMAT = "b1d-record-1"
HELD_ABOVE = 1e-5        # a wall solve with a larger Newton correction: neither pass nor fail until the judge reads it
SHIFT_ACCEPTED = 0.1     # "accept": one full correction moves the quantity by less than this share of the step-2 limit
TOOLS = ("tools/b1d_run_rows.py",)                  # hashed into every record with the solver and the row map
DOC_TOOLS = ("tools/b1d_adapter.py", "tools/b1d_publish.py")   # hashed into the answers: a change needs new answers,
                                                               # never a new solve
RUN_LIST = "reports/turbmom_ops/b1d/runs.jsonl"                    # append-only; committed with the results
RULINGS = ROOT / "reports" / "turbmom_ops" / "b1d" / "held_rulings.json"
N_MAX = 25600
AMBIENT_HELD = "ambient solves of an earlier pass not in the correction test"
ACCIDENT = "110057307d49"       # the run that solved frozen rows by mistake before the scored run; its lines are listed
# Optional row-record fields the frozen scorer has no place for.  They are printed beside the answers, never put in them.
BESIDE_KEYS = ("finer_grids",        # {solve: [per start {start, grids, values (None: failed), labels}]}
               "gap_mean",           # curved channel: the value with the plain gap mean as u_b
               "gap_mean_failed",    # ... or why that solve failed
               "residuals",          # free shear: {solve: [per start {start, residual, scaled_residual}]}
               "newton_correction",  # wall: {solve: largest unclipped Newton correction of its converged solves}
               "inertial_failed",    # rotating flows: why the unscored inertial-frame value is missing
               "newton_shift",       # wall: {solve: that correction's change of the quantity, in step-2 limits}
               "failed_checks")      # check solves that failed to iterate, printed with the row
SOURCES = {"wall": ("src/turbmom/b1d.py", "src/turbmom/b1d_rows_map.py"),          # hashed into every record
           "free": ("src/turbmom/b1d_free.py", "src/turbmom/b1d.py")}
MODELS = {"sa": dict(column="S-A", key="S-A", wilcox=False),
          "kw": dict(column="k-omega 2006", key="k-omega-2006", wilcox=True),
          "sst": dict(column="SST", key="SST", wilcox=True)}
# Version 1 of our rule (reports/turbmom_ops/b1d/v1_solver.md).  Its records and checks come from one solver in this
# checkout; the reference models' entries above are untouched.
V1 = "v1"
V1_META = dict(column="principle-c1 (version 1)", key=None, wilcox=False, cal_key="principle-c1")
V1_SOURCES = ("src/turbmom/b1d_v1.py", "src/turbmom/sigma.py")
V1_LOG = "validation/turbmom_b1d_v1_check.log"
V1_BESIDE = "reports/turbmom_ops/b1d/v1_beside_score.json"
V1_HELD_BACK = ("injection_suction",)                        # SPEC section 9: the final check; reads "not run"
V1_CASES = {"channel": ["channel"], "pipe": ["pipe", "pipe_high"], "open_channel": ["open_channel"],
            "annulus_axial": ["annulus"], "couette": ["couette"],
            "couette_poiseuille": ["cp_kkh", "cp_flowrate", "cp_cpqs", "cp_cheng"],
            "rotating_channel": ["rotating_channel"], "rotating_pipe": ["rotating_pipe"],
            "curved_channel": ["curved_channel"], "compressible_channel": ["compressible_channel"],
            "compressible_pipe": ["compressible_pipe"], "sink_flow": ["sink"], "plane_jet": ["plane_jet"],
            "round_jet": ["round_jet"], "plane_wake": ["plane_wake"], "round_wake": ["round_wake"],
            "mixing_layer": ["mixing_r03"], "injection_suction": [], "rough_wall": [], "rough_wall_transitional": []}
V1_SECOND = {f: f"{f}_src" for f in ("plane_jet", "round_jet", "plane_wake", "round_wake")}  # off-row case names
FREE_FLOWS = ("plane_jet", "round_jet", "plane_wake", "round_wake", "mixing_layer")

# flow of the row files -> the solver's verification cases or sweep groups that stand for it
LAMINAR_CASES = {
    "channel": ["channel"], "pipe": ["pipe", "pipe_high"], "open_channel": ["open_channel"],
    "annulus_axial": ["annulus"], "couette": ["couette"],
    "couette_poiseuille": ["cp_kkh", "cp_flowrate", "cp_cpqs", "cp_cheng"],
    "rotating_channel": ["rotating_channel"], "rotating_pipe": ["rotating_pipe"],
    "curved_channel": ["curved_channel"], "injection_suction": ["injection"],
    "rough_wall": ["rough_pipe", "rough_channel"], "rough_wall_transitional": ["rough_centre", "rough_bulk"],
    "compressible_channel": ["compressible_channel"], "compressible_pipe": ["compressible_pipe"],
    "sink_flow": ["sink"], "plane_jet": ["plane_jet"], "round_jet": ["round_jet"], "plane_wake": ["plane_wake"],
    "round_wake": ["round_wake"], "mixing_layer": ["mixing_r0", "mixing_r06", "mixing_r09"]}
SWEEP_GROUPS = dict(LAMINAR_CASES, pipe=["pipe"], rough_wall_transitional=["rough_trans"], sink_flow=["sink"])
SWEEP_LOGS = ("annulus channel compressible_channel compressible_pipe couette cp_cheng cp_cpqs cp_flowrate cp_kkh "
              "curved_channel injection open_channel pipe rotating_channel rotating_pipe rough_channel rough_pipe "
              "rough_trans sink_1 sink_2 sink_3").split()
WALL_LOGS = {k: f"validation/turbmom_b1d_solver_{k}.log" for k in ("laminar", "mms", "compare", "f5t")}
FREE_LOGS = {k: f"validation/turbmom_b1d_solver_free_{k}.log"
             for k in ("exact", "mms", "mms_limiters", "mms3", "serr", "compare")}
# Which manufactured log counts (judge/b1d_solver_free_diffcheck.md section 7): per model and set of fields.
FREE_MMS_COUNTS = {"sa": {"smooth": "mms", "low": "mms_limiters"},
                   "kw": {"smooth": "mms", "low": "mms3", "high": "mms3", "partial": "mms3"},
                   "sst": {"smooth": "mms", "low": "mms_limiters", "high": "mms3"}}
FREE_RULING = "reports/turbmom_ops/judge/b1d_solver_free_diffcheck.md"
# The 21 FAIL lines that report names, and no others: (flow, model, set, quantity).  They stay FAIL and bar no row.
FREE_RULED_FAILS = frozenset(
    [("round_jet", "kw", "smooth", q) for q in ("k", "w")]
    + [("plane_wake", "sst", "high", q) for q in ("f", "S")]
    + [("round_jet", "kw", "low", "k")]
    + [("plane_jet", "kw", "partial", q) for q in ("f", "w")]
    + [("plane_wake", "kw", "partial", q) for q in ("f", "S")] + [("round_wake", "kw", "partial", "S")]
    + [("round_jet", "kw", "partial", q) for q in ("f", "F", "k", "w")]
    + [(flow, "kw", "high", "f") for flow in ("plane_jet", "round_jet", "plane_wake")]
    + [("round_wake", "kw", "high", q) for q in ("f", "k", "w", "S")])
# The report's condition: the k-omega lines of these flows are excused only once a committed log shows the error in S.
FREE_NEEDS_SERR = ("plane_jet", "round_jet", "plane_wake")
WALL_CODE, WALL_SECOND = "src/turbmom/b1d.py", "src/turbmom/b1d_second.py"
FREE_CODE, FREE_SECOND = "src/turbmom/b1d_free.py", "src/turbmom/b1d_second_free.py"
WALL_TAG = (WALL_CODE, "src/turbmom/b1d_rows_map.py")          # every wall log names these
# b1d_free takes these from b1d.py: a free-shear log names their values, not that file's hash, so that a wall-only change
# of b1d.py leaves it standing and a changed constant does not.
FREE_TAG = (FREE_CODE,)
FREE_CONSTANTS = ("BSTAR", "CB1", "CB2", "SIG", "SW2", "BE2", "AL2")
TURB = r"(sa|kw|sst)"


class AdapterError(ValueError):
    """the records or the logs cannot be turned into answers."""


# ---------------------------------------------------------------------------------------------------------------- logs

def read_v1_log(root):
    """{'laminar': {case: [ok]}, 'mms': {case: [ok]}, 'second': {case: [(difference, ok)]}} from version 1's log."""
    lines = read_log(root, V1_LOG)
    lam, mms, second = {}, {}, {}
    fails = 0
    for name, m in matched(lines[1:-1], V1_LOG, [
            ("A", r"A (\S+)\s+.*\s(PASS|FAIL)"), ("B", r"B (\S+)\s+.*\s(PASS|FAIL)"), ("C", r"C \S+\s+.*\s(PASS|FAIL)"),
            ("D", r"D (\S+)\s+\S+\s+first \S+\s+second \S+\s+diff (\S+)\s+(PASS|FAIL)"), ("note", r"note: .*"),
            ("E", r"E .*\s(PASS|FAIL)"), ("F", r"F .*\s(PASS|FAIL)")]):
        if name == "note":
            continue
        word = m.group(m.lastindex)
        fails += word == "FAIL"
        if name == "A":
            lam.setdefault(m.group(1), []).append(word == "PASS")
        elif name == "B":
            mms.setdefault(m.group(1), []).append(word == "PASS")
        elif name == "D":
            second.setdefault(m.group(1), []).append((float(m.group(2)), word == "PASS"))
        elif word == "FAIL":                                   # C (starts, records), E (root search), F (correction)
            raise AdapterError(f"{V1_LOG}: a check of the starts, records or root search failed: {m.group(0)}")
    closed(lines, V1_LOG, r"failed: (\d+)", fails)
    return dict(laminar=lam, mms=mms, second=second)


def v1_section8(logs, flow):
    def check(table):
        groups = [table.get(c, []) for c in V1_CASES[flow]]
        if not groups or any(not g for g in groups):
            return dict(result="not done", log=None)
        return dict(result="pass" if all(all(g) for g in groups) else "fail", log=V1_LOG)

    return dict(laminar=check(logs["laminar"]), manufactured=check(logs["mms"]))


def v1_second_code(logs, flow):
    found = [logs["second"].get(V1_SECOND.get(c, c), []) for c in V1_CASES[flow]]
    if not found or any(not f for f in found):
        return None
    values = [v for f in found for v in f]
    worst = max(d for d, _ in values)
    if not all(passed for _, passed in values) and worst <= 1e-3:
        raise AdapterError(f"{flow} {V1}: a second-code line says FAIL with a difference within 0.1 %")
    return worst


def read_log(root, rel):
    path = Path(root) / rel
    if not path.is_file():
        raise AdapterError(f"log missing: {path}")
    return path.read_text(encoding="utf-8").splitlines()


def constants_of(path):
    """{name: value} of FREE_CONSTANTS as b1d.py assigns them, from its source; nothing of the module is run."""
    known = {"math": math}
    wanted = {*FREE_CONSTANTS, "KAP"}                        # AL2 is worked out from KAP
    for node in ast.parse(Path(path).read_text(encoding="utf-8")).body:
        if not isinstance(node, ast.Assign):
            continue
        names = {n.id for t in node.targets for n in ast.walk(t) if isinstance(n, ast.Name)}
        if names & wanted:
            code = compile(ast.Module(body=[node], type_ignores=[]), str(path), "exec")
            exec(code, {"__builtins__": {}}, known)          # noqa: S102  plain arithmetic of our own file
    try:
        return {n: float(known[n]) for n in FREE_CONSTANTS}
    except KeyError as e:
        raise AdapterError(f"{path}: no constant {e.args[0]}") from None


def tagged(root, rel, *need):
    """the log's lines, if its first line names the solver files that made it and they are the checkout's:
    "<title> [solver <path> sha256:<64 hex>; ...]".  A log made by other code, or one that does not say, is refused.
    A free-shear log also has "b1d.py constants BSTAR=<repr> ... AL2=<repr>" (or "b1d constants"), equal to those of the checkout's b1d.py."""
    lines = read_log(root, rel)
    m = re.fullmatch(r".*\[solver ([^\]]*)\]\s*", lines[0]) if lines else None
    if not m:
        raise AdapterError(f"{rel}: line 1 does not name the solver files and their sha256; the log cannot be matched "
                           "to the code")
    named, constants = {}, None
    for part in m.group(1).split(";"):
        c = re.fullmatch(r"\s*b1d(?:\.py)? constants ((?:[A-Z0-9]+=\S+\s*)+)", part)
        if c:
            constants = dict(x.split("=", 1) for x in c.group(1).split())
            continue
        f = re.fullmatch(r"\s*(src/turbmom/\w+\.py) sha256:([0-9a-f]{64})\s*", part)
        if not f:
            raise AdapterError(f"{rel}: solver tag not understood: {part.strip()!r}")
        named[f.group(1)] = f.group(2)
    if set(need) - set(named):
        raise AdapterError(f"{rel}: the solver tag does not name {', '.join(sorted(set(need) - set(named)))}")
    if FREE_CODE in need:
        now = constants_of(Path(root) / WALL_CODE)
        if constants is None or set(constants) != set(now):
            raise AdapterError(f"{rel}: the solver tag does not give the constants {', '.join(FREE_CONSTANTS)} of b1d.py")
        for name, value in constants.items():
            if value != repr(now[name]):
                raise AdapterError(f"{rel}: made with {name}={value}, b1d.py has {now[name]!r}")
    for path, sha in named.items():
        src = Path(root) / path
        if not src.is_file() or hashlib.sha256(src.read_bytes()).hexdigest() != sha:
            raise AdapterError(f"{rel}: made with another {path} than the checkout has")
    return lines


def closed(lines, rel, pattern, fails):
    """the log's last line is its summary and counts the FAIL lines read: a cut or edited log is refused."""
    m = re.fullmatch(pattern, lines[-1].strip()) if lines else None
    if not m:
        raise AdapterError(f"{rel}: no summary line at the end; the log is unfinished")
    if int(m.group(1)) != fails:
        raise AdapterError(f"{rel}: the summary counts {m.group(1)} failures, {fails} FAIL lines were read")


def matched(lines, rel, rules):
    """(rule name, match) for every line; a line no rule knows stops the run."""
    for i, line in enumerate(lines, 1):
        if not line.strip():
            continue
        for name, rx in rules:
            m = re.fullmatch(rx, line.rstrip())
            if m:
                yield name, m
                break
        else:
            raise AdapterError(f"{rel}:{i}: line not understood: {line!r}")


def free_manufactured(free_root, mms, free_flow):
    """fill mms[(flow, model)] of free shear from the log that counts for each model and set of fields; a set with no
    line leaves the check "not done".  Returns the ruled FAIL lines met, for the published file."""
    serr = (Path(free_root) / FREE_LOGS["serr"]).is_file()
    if serr:
        tagged(free_root, FREE_LOGS["serr"], *FREE_TAG)
    met, sets = [], {}

    def add(log, flow, model, fieldset, quantity, passed, converged=True):
        if FREE_MMS_COUNTS[model].get(fieldset) != log:
            return                                              # an older line for a set counted elsewhere
        if not passed and converged and (flow, model, fieldset, quantity) in FREE_RULED_FAILS \
                and (serr or model != "kw" or flow not in FREE_NEEDS_SERR):
            met.append(dict(flow=flow, model=model, fields=fieldset, quantity=quantity, log=FREE_LOGS[log]))
            passed = True                                       # it does not bar the row; the line stays FAIL
        sets.setdefault((free_flow(flow), model), {}).setdefault(fieldset, []).append(passed)

    rel = FREE_LOGS["mms"]
    lines = tagged(free_root, rel, *FREE_TAG)
    fails = 0
    for _, m in matched(lines[1:-1], rel, [("row", rf"(\S+)\s+{TURB}\s+(\S+)\s+.*\s(PASS|FAIL)")]):
        add("mms", m.group(1), m.group(2), "smooth", m.group(3), m.group(4) == "PASS")
        fails += m.group(4) == "FAIL"
    closed(lines, rel, r"failed: (\d+)", fails)

    rows = {"mms_limiters": r"\s+(\S+)\s+err .*?order\s+\S+\s+(PASS|FAIL)",
            "mms3": r"\s+(\S+)\s+err400\s+.*?order\s+\S+\s+fitted\s+\S+\s+(PASS|FAIL)"}
    heads = {"mms_limiters": rf"(\S+) {TURB} (low|high)\s+limiter fraction.*?(NOT CONVERGED.*)?",
             "mms3": rf"(\S+) {TURB} (low|high|partial)(\s+\(NOT CONVERGED.*\))?"}
    for key in ("mms_limiters", "mms3"):
        rel = FREE_LOGS[key]
        lines = tagged(free_root, rel, *FREE_TAG)
        last = next((i for i, x in enumerate(lines) if x.startswith("failed:")), None)
        if last is None:
            raise AdapterError(f"{rel}: the summary of the pass criterion is missing")
        fails, cur = 0, None
        for name, m in matched(lines[1:last], rel, [("head", heads[key]), ("row", rows[key])]):
            if name == "head":
                cur, converged = (m.group(1), m.group(2), m.group(3)), "NOT CONVERGED" not in m.group(0)
                if not converged and FREE_MMS_COUNTS[cur[1]].get(cur[2]) == key:
                    sets.setdefault((free_flow(cur[0]), cur[1]), {}).setdefault(cur[2], []).append(False)
            elif cur is None:
                raise AdapterError(f"{rel}: a result line before its heading")
            else:
                add(key, *cur, m.group(1), m.group(2) == "PASS", converged)
                fails += m.group(2) == "FAIL"
        closed(lines[: last + 1], rel, r"failed: (\d+)", fails)

    for key, found in sets.items():                             # the mixing cases stand together for their flow
        complete = set(found) == set(FREE_MMS_COUNTS[key[1]])    # a set is missing: not done
        mms[key] = [x for values in found.values() for x in values] if complete else []
    return met


def read_logs(wall_root, free_root=None):
    """{'laminar': {case: [ok]}, 'mms': {(flow or '*', model): [ok]}, 'second': {(case, model): [diff or None]},
    'paths': {...}} from the committed logs of the two solvers."""
    lam, mms, second = {}, {}, {}
    ok = lambda word: word == "PASS"

    rel = WALL_LOGS["laminar"]
    lines = tagged(wall_root, rel, *WALL_TAG)
    fails = 0
    for name, m in matched(lines[1:-1], rel, [
            ("row", r"(\S+)(?: \(inertial side\))?\s+\S+\s+exact\s+\S+\s+computed\s+\S+\s+err\s+\S+\s+(PASS|FAIL)")]):
        lam.setdefault(m.group(1), []).append(ok(m.group(2)))
        fails += not ok(m.group(2))
    closed(lines, rel, r"failed: (\d+)", fails)

    rel = WALL_LOGS["f5t"]
    lines = tagged(wall_root, rel, *WALL_TAG, WALL_SECOND)
    fails = 0
    for name, m in matched(lines[1:-1], rel, [
            ("lam", r"(\S+)\s+lam\s+\|dU\|\s+\S+\s+(PASS|FAIL)"),
            ("code", rf"(\S+)\s+{TURB}\s+first\s+\S+\s+second\s+\S+\s+diff\s+(\S+)\s+(PASS|FAIL)")]):
        word = m.group(2) if name == "lam" else m.group(4)
        fails += not ok(word)
        if name == "lam":
            lam.setdefault(m.group(1), []).append(ok(word))
        else:                                   # both transitional measures stand for the transitional rows
            second.setdefault(("rough_trans", m.group(2)), []).append((float(m.group(3)) * 1e-3, ok(word)))
    closed(lines, rel, r"failed: (\d+)", fails)

    rel = WALL_LOGS["mms"]
    lines = tagged(wall_root, rel, *WALL_TAG)
    fails = 0
    for name, m in matched(lines[1:-1], rel, [("row", rf".*?\s{{2,}}{TURB}\s+\S+\s+.*\s(PASS|FAIL)")]):
        mms.setdefault(("*", m.group(1)), []).append(ok(m.group(2)))
        fails += not ok(m.group(2))
    closed(lines, rel, r"failed: (\d+)", fails)

    rel = WALL_LOGS["compare"]
    lines = tagged(wall_root, rel, *WALL_TAG, WALL_SECOND)
    summaries = (r"failed: (\d+)", r"outputs passed \d+, failed (\d+); case-model pairs not settled \d+")
    summary = next((p for p in summaries if lines and re.fullmatch(p, lines[-1].strip())), None)
    fails = 0
    for name, m in matched(lines[1:-1] if summary else lines[1:], rel, [
            ("row", rf"(\S+)\s+{TURB}\s+\S+\s+first\s+\S+\s+second\s+\S+\s+diff\s+(\S+)\s+(PASS|FAIL)"),
            ("side", rf"\S+ \(inertial side\)\s+{TURB}\s+\S+\s+first\s+\S+\s+second\s+\S+\s+diff\s+\S+\s+(PASS|FAIL)"),
            ("none", rf"\S+\s+{TURB}\s+not settled \((?:first|second|first and second) code\)")]):
        if name == "none":                                    # not compared: it adds no difference and no pass
            continue
        if name == "side":                                    # an unscored side value: no part of the pair's number
            fails += not ok(m.group(2))
            continue
        second.setdefault((m.group(1), m.group(2)), []).append((float(m.group(3)) * 1e-3, ok(m.group(4))))
        fails += not ok(m.group(4))
    if summary:
        closed(lines, rel, summary, fails)

    for group in SWEEP_LOGS:
        rel = f"validation/turbmom_b1d_sweep_{group}.log"
        lines = tagged(wall_root, rel, *WALL_TAG, WALL_SECOND)
        fails = 0
        head = rf"(\S+)\s+\d+\s+{TURB}\s+(?:main|smooth|rough|dU)\s+start [12]:"
        for name, m in matched(lines[1:-1], rel, [
                ("diff", head + r"(?: first .*?second .*?)?\s+diff\s+(\S+)\s+(PASS|FAIL)"),
                ("noref", head + r" first .*?second .*?\s+NOREF")]):
            if name == "diff":
                second.setdefault((m.group(1), m.group(2)), []).append((float(m.group(3)) * 1e-3, ok(m.group(4))))
                fails += not ok(m.group(4))
        closed(lines, rel, r"solves passed \d+, failed (\d+), second code not settled \d+", fails)

    if free_root is None:                                   # wall rows alone: no free-shear log is read
        return dict(laminar=lam, mms=mms, second=second)

    rel = FREE_LOGS["exact"]
    lines = tagged(free_root, rel, *FREE_TAG)
    fails = 0
    for name, m in matched(lines[1:-1], rel, [("row", r"(\S+)\s+err\s+\S+\s+(PASS|FAIL)")]):
        lam.setdefault(m.group(1), []).append(ok(m.group(2)))
        fails += not ok(m.group(2))
    closed(lines, rel, r"failed: (\d+)", fails)

    free_flow = lambda f: "mixing_layer" if f.startswith("mixing") else f

    ruled_fails = free_manufactured(free_root, mms, free_flow)

    rel = FREE_LOGS["compare"]
    lines = tagged(free_root, rel, *FREE_TAG, FREE_SECOND)
    fails = 0
    head = rf"(\S+)\s+{TURB}\s+j=\d+ start [12]"
    for name, m in matched(lines[1:-1], rel, [("diff", head + r" diff\s+(\S+)\s+(PASS|FAIL)(?:\s+\[second: [^\]]*\])?"),
                                              ("none", head + r" not compared: .*")]):
        if name == "diff":
            second.setdefault((free_flow(m.group(1)), m.group(2)), []).append((float(m.group(3)) * 1e-3,
                                                                              ok(m.group(4))))
            fails += not ok(m.group(4))
    closed(lines, rel, r"compared and passed \d+, compared and failed (\d+), not compared \d+", fails)
    return dict(laminar=lam, mms=mms, second=second, ruled_fails=ruled_fails)


def section8(logs, flow, model):
    """checks 1 and 2 of one flow and model."""
    free = flow in FREE_FLOWS
    paths = FREE_LOGS if free else WALL_LOGS

    def check(groups, rel):
        if any(not g for g in groups) or not groups:
            return dict(result="not done", log=None)
        return dict(result="pass" if all(all(g) for g in groups) else "fail", log=rel)

    lam_logs = paths["exact"] if free else paths["f5t" if flow == "rough_wall_transitional" else "laminar"]
    laminar = check([logs["laminar"].get(c, []) for c in LAMINAR_CASES[flow]], lam_logs)
    if free:
        mms = check([logs["mms"].get((flow, model), [])], ", ".join(FREE_LOGS[k] for k in ("mms", "mms_limiters", "mms3")) + f"; {FREE_RULING}")
    else:
        mms = check([logs["mms"].get(("*", model), [])], WALL_LOGS["mms"])
    return dict(laminar=laminar, manufactured=mms)


def second_code(logs, flow, model):
    """None: single-code.  Else the largest relative difference the logs hold for the pair; a FAIL line is always
    above the 0.1 % of SPEC section 8."""
    groups = [flow] if flow in FREE_FLOWS else SWEEP_GROUPS[flow]
    extra = {"pipe": ["pipe_high"]}.get(flow, []) if flow not in FREE_FLOWS else []
    found = [logs["second"].get((g, model), []) for g in groups]
    if any(not f for f in found):
        return None
    values = [v for f in found for v in f] + [v for g in extra for v in logs["second"].get((g, model), [])]
    worst = max(d for d, _ in values)
    if not all(passed for _, passed in values) and worst <= 1e-3:
        raise AdapterError(f"{flow} {model}: a second-code line says FAIL with a difference within 0.1 %")
    return worst


# ------------------------------------------------------------------------------------------------- beside the score

def beside_text(path, result=None):
    """what goes beside every score of version 1 and the frozen scorer has no field for (from `path`).  result: the
    frozen scorer's tables (its build(), or --json); then the passes are split by the calibration list and by whether
    a reference model of the same document fails the row (SPEC section 9)."""
    if not Path(path).is_file():
        raise AdapterError(f"missing: {path}")
    b = json.loads(Path(path).read_text(encoding="utf-8"))
    cal = [i for ids in b["calibration_rows"].values() for i in ids]
    lines = [f"Beside every score of {V1_META['column']}:"]
    lines += [f"- {x}" for x in b["notes"]]
    lines.append(f"- Calibration rows: {len(cal)} (" + ", ".join(f"{k} {len(v)}" for k, v in
                                                                  b["calibration_rows"].items()) + ").")
    lines += [f"  - {k}: {', '.join(v)}" for k, v in b["calibration_rows"].items()]
    if result is not None:
        held = lambda r: r["flow"] in V1_HELD_BACK
        ours = [r for r in result["rows"][V1_META["column"]]["rows"] if not held(r)]
        passed = [r["row_id"] for r in ours if r["status"] == "pass"]
        no_form = sum(r["status"] == "cannot run" for r in ours)
        lines.append(f"- Version 1: {len(passed)} of {len(ours)}, final check not run; {no_form} of the {len(ours)} "
                     f"cannot run; {len(cal)} are calibration rows, {sum(i not in cal for i in passed)} passes outside "
                     f"them.")
        fails = ("fail", "unconverged", "not unique", "laminar", "cannot run")          # SPEC section 5: a fail
        theirs = [c for c, meta in result["columns"].items() if meta["reference"] is not None]
        if theirs:
            failed = {r["row_id"] for c in theirs for r in result["rows"][c]["rows"] if r["status"] in fails}
            hard = [i for i in passed if i in failed]
            lines.append(f"- Passes on rows that at least one reference model fails ({', '.join(theirs)}): {len(hard)}"
                         + (f": {', '.join(hard)}" if hard else "") + ".")
            missing = [c for c in theirs if any(r["status"] == "not run" and not held(r)
                                                for r in result["rows"][c]["rows"])]
            if missing:
                lines.append(f"  - Some rows read \"not run\" for {', '.join(missing)}: not counted as failed.")
        else:
            lines.append("- Passes on rows that a reference model fails: not available, no reference column in this "
                         "document; adapt the models together.")
    return "\n".join(lines) + "\n"


def finer_notes(records, held=(), checks=True):
    """the printed note of SPEC section 4: every grid's value and the label of a later failure or move, per row, solve
    and start; and the curved channel's value with the plain gap mean.  Empty if no record carries them."""
    lines = []
    for (rid, model), (r, *_) in sorted(records.items()):
        if checks:                  # once per row, held or not (the published file lists them in their own section)
            lines += [f"- {rid} [{model}] failed check solve: {x}" for x in r.get("failed_checks", [])]
        if (rid, model) in held:                     # no value of a held row is shown before the ruling
            continue
        try:
            for name, starts in r.get("finer_grids", {}).items():
                for f in starts:
                    values = ", ".join(f"{n} {'failed' if v is None else format(v, '.8g')}"
                                       for n, v in zip(f["grids"], f["values"], strict=True))
                    labels = "; ".join(f["labels"])
                    lines.append(f"- {rid} [{model}] {name} start {f['start']}: {values}"
                                 + (f"  LABEL: {labels}" if labels else ""))
                    lines += [f"  - failed: {why}" for why in f.get("failures", [])]
            if "gap_mean" in r:
                lines.append(f"- {rid} [{model}] with the plain gap mean as u_b (not scored): {r['gap_mean']:.8g}")
            if "inertial_failed" in r:
                lines.append(f"- {rid} [{model}] no inertial-frame value (not scored): {r['inertial_failed']}")
            if "gap_mean_failed" in r:
                lines.append(f"- {rid} [{model}] the solve with the plain gap mean as u_b FAILED: "
                             f"{r['gap_mean_failed']}")
        except (AttributeError, KeyError, TypeError, ValueError) as e:
            raise AdapterError(f"{rid} [{model}]: malformed beside-score field ({type(e).__name__}: {e})") from None
    return "".join(x + "\n" for x in ["Grid values and labels (SPEC section 4):", *lines]) if lines else ""


def ambient_held(records, rows):
    """the sink-flow rows the judge reads first: failed check solves listed, and H and Re_theta of one case accepted on
    different grids.  The wall solver can then miss a solve in its correction test."""
    cases = {}
    for (rid, model), entry in records.items():
        if rows[rid]["flow"] == "sink_flow":
            cases.setdefault((model, rows[rid]["case_inputs"]["K"]), []).append((rid, entry[0]))
    out = []
    for (model, _), found in cases.items():
        try:
            grids = [[t.get("grids") for t in r["solves"]["main"]["starts"]] for _, r in found]
            differ = any(a and b and a != b for other in grids[1:] for a, b in zip(grids[0], other))
            if differ and any(r.get("failed_checks") for _, r in found):
                out += [(rid, model) for rid, _ in found]
        except (AttributeError, KeyError, TypeError) as e:
            raise AdapterError(f"{found[0][0]} [{model}]: malformed record ({type(e).__name__}: {e})") from None
    return out


def shown(correction):
    return correction if isinstance(correction, str) else format(correction, ".3g")


def held_rows(records, rows):
    """{(row_id, model): {solve: correction}} of the wall rows, of every model and version 1, with a solve above
    HELD_ABOVE (SPEC section 4, "Held").  A converged version 1 wall solve without its correction and shift is
    refused here; the reference models' records are checked when they are read (missing_labels)."""
    out = {}
    for (rid, model), entry in records.items():
        if rows[rid]["family"] == "F7":
            continue
        record = entry[0]
        try:
            given = record.get("newton_correction") or {}
            high = {n: math.inf if v == "inf" else v for n, v in given.items()
                    if v is not None and (v == "inf" or v > HELD_ABOVE)}
            if model == V1:
                shift = record.get("newton_shift") or {}
                lacks = [f"newton_correction of {n}" for n, v in record["solves"].items()
                         if given.get(n) is None and any("grids" in t for t in v["starts"])]
                lacks += [f"newton_shift of {n}" for n in high if shift.get(n) is None]
                if lacks:
                    raise AdapterError(f"{rid} [{model}]: no {', '.join(lacks)}")
        except (AttributeError, KeyError, TypeError) as e:
            raise AdapterError(f"{rid} [{model}]: malformed record ({type(e).__name__}: {e})") from None
        if high:
            out[rid, model] = high
    for key in ambient_held(records, rows):
        out.setdefault(key, {})["main"] = out.get(key, {}).get("main", AMBIENT_HELD)
    return out


def held_notes(held):
    if not held:
        return ""
    lines = [f"HELD: {len(held)} rows with a wall solve whose Newton correction is above {HELD_ABOVE:g}. They are neither "
             "pass nor fail until the judge has read them; the answers leave them out, so the tables show \"not run\" "
             "and withhold their families."]
    lines += [f"- {rid} [{model}] held: " + ", ".join(f"{n} correction {shown(v)}" for n, v in high.items())
              for (rid, model), high in sorted(held.items())]
    return "".join(x + "\n" for x in lines)


def read_rulings(path):
    """the judge's rulings on held solves (SPEC section 4 step 3)."""
    if not Path(path).is_file():
        raise AdapterError(f"missing: {path}")
    try:
        doc = S.read_answers(path)
    except S.Refused as e:
        raise AdapterError(f"{path}: {e}") from None
    _keys(doc, "held_rulings", ("rulings",))
    out = {}
    for i, r in enumerate(doc["rulings"]):
        _keys(r, f"rulings[{i}]", ("row", "model", "solve", "record_sha256", "ruling", "report"))
        if r["ruling"] not in ("accept", "unconverged"):
            raise AdapterError(f"rulings[{i}].ruling: accept or unconverged")
        if not (isinstance(r["report"], str) and (ROOT / r["report"]).is_file()):
            raise AdapterError(f"rulings[{i}].report: the judge's report is not in the repository: {r['report']}")
        if (r["row"], r["model"], r["solve"]) in out:
            raise AdapterError(f"rulings[{i}]: a second ruling on the same solve")
        out[r["row"], r["model"], r["solve"]] = r
    return out


def ruled(records, rows, rulings):
    """(records with released rows as ruled, rows still held, rulings applied).  A ruling is about one record: its hash
    must match.  "accept" takes the recorded numbers; "unconverged" makes the solve's starts unconverged."""
    held, records, applied = held_rows(records, rows), dict(records), []
    for (rid, model, solve), r in rulings.items():
        if (rid, model) not in records:
            continue                                            # about a model that is not in this document
        record, prov, digest = records[rid, model]
        if r["record_sha256"] != digest:
            raise AdapterError(f"ruling on {rid} [{model}] {solve}: it is about another record (hash {digest})")
        if solve not in held.get((rid, model), {}):
            raise AdapterError(f"ruling on {rid} [{model}] {solve}: that solve is not held")
    still = {}
    for (rid, model), high in held.items():
        verdicts = {n: rulings.get((rid, model, n)) for n in high}
        if not all(verdicts.values()):
            still[rid, model] = high
            continue
        record, prov, digest = records[rid, model]
        record = json.loads(json.dumps(record))
        for name, r in verdicts.items():
            shift = record["newton_shift"][name]
            accept = shift != "inf" and shift < SHIFT_ACCEPTED
            if high[name] != AMBIENT_HELD and (r["ruling"] == "accept") != accept:            # SPEC section 4 leaves the judge no choice here
                raise AdapterError(f"ruling on {rid} [{model}] {name}: {r['ruling']!r}, but the recorded shift is "
                                   f"{shift} of the step-2 limit (accept below {SHIFT_ACCEPTED})")
            applied.append(dict(r, correction=str(high[name]), shift=str(shift)))
            if r["ruling"] == "unconverged":
                starts = record["solves"][name]["starts"]
                for i, t in enumerate(starts):
                    grid = (t.get("grids") or [t.get("grid") or N_MAX])[-1]
                    starts[i] = dict(start=t["start"], iteration_converged=False, grid=grid,
                                     attempts=[f"held solve ruled unconverged ({r['report']})"])
        records[rid, model] = (record, prov, digest)
    return records, still, applied


# ------------------------------------------------------------------------------------------------------------- records

def missing_labels(row, record):
    """what a reference model's record lacks of the finer grids, their labels, the Newton correction and, on the curved
    channel, the plain-mean value (SPEC section 4); "" if nothing."""
    try:
        if set(record["solves"]) != set(S.solve_names(row)):
            return ""                                  # the answer's own structural check names what is wrong
        if row["family"] == "F7":
            return free_missing(record)
        lacks = []
        finer = record.get("finer_grids") or {}
        cannot = lambda t: t.get("cannot_run") is not None or (t.get("iteration_converged") is True and "grids" not in t)
        wanted = {name: {t["start"] for t in v["starts"] if not cannot(t)} for name, v in record["solves"].items()}
        if row["quantity"] == "dU+":
            wanted["dU"] = wanted["smooth"] & wanted["rough"]
        for name, starts in wanted.items():
            have = {f["start"] for f in finer.get(name) or []}
            if not starts <= have:
                lacks.append(f"finer_grids of {name}")
        given = record.get("newton_correction") or {}
        for name, solve in record["solves"].items():
            # any trace of a converged solve: a grid pair, a finer grid with a value, an ambient member
            solved = (any("grids" in t or t.get("ambient_sequence") for t in solve["starts"])
                      or any(v is not None for f in finer.get(name) or [] for v in f.get("values", [])))
            value = given.get(name)
            if value is None and not solved:
                continue
            for key, got in (("newton_correction", value), ("newton_shift", (record.get("newton_shift") or {}).get(name))):
                if got != "inf" and not (isinstance(got, float) and 0 <= got < math.inf):   # "inf": not finite
                    lacks.append(f"{key} of {name}")
        if not (isinstance(record.get("failed_checks"), list) and all(isinstance(x, str)
                                                                    for x in record["failed_checks"])):
            lacks.append("failed_checks")
        if row["flow"] == "curved_channel" and "gap_mean" not in record and "gap_mean_failed" not in record:
            lacks.append("gap_mean or gap_mean_failed")
        return ", ".join(lacks)
    except (AttributeError, KeyError, TypeError) as e:
        return f"readable record ({type(e).__name__}: {e})"


def unfinished_starts(record):
    """SPEC section 4 step 3: no start ends "unconverged" for a failed iteration below the finest grid."""
    out = []
    for name, v in (record.get("solves") or {}).items():
        for t in v.get("starts", []) if isinstance(v, dict) else []:
            if (isinstance(t, dict) and t.get("iteration_converged") is False and t.get("cannot_run") is None
                    and isinstance(t.get("grid"), int) and t["grid"] < N_MAX):
                out.append(f"{name} start {t.get('start')} stops after a failed iteration on {t['grid']} intervals, "
                           f"not on {N_MAX}")
    if record.get("unfinished"):
        out.append(str(record["unfinished"]))
    return out


def free_missing(record):
    """free shear: residuals of every start that solved anything, finer grids of every start with an accepted pair."""
    starts = record["solves"]["main"]["starts"]
    finer = {f["start"] for f in (record.get("finer_grids") or {}).get("main", [])}
    residuals = {r["start"] for r in (record.get("residuals") or {}).get("main", [])
                 if all(isinstance(r.get(k), float) for k in ("residual", "scaled_residual"))}
    lacks = []
    for t in starts:
        if "solver_status" not in t:
            lacks.append(f"solver status of start {t.get('start')}")
        elif t["solver_status"] in ("turbulent", "laminar") and t["start"] not in finer:
            lacks.append(f"finer_grids of start {t['start']}")
        if t.get("iteration_converged") is not False and t["start"] not in residuals:
            lacks.append(f"residual of start {t['start']}")
    return ", ".join(lacks)

def _keys(obj, where, required, optional=()):
    if not isinstance(obj, dict):
        raise AdapterError(f"{where}: an object is expected")
    missing = [k for k in required if k not in obj]
    unknown = [k for k in obj if k not in required and k not in optional]
    if missing or unknown:
        raise AdapterError(f"{where}: missing {missing}, unknown {unknown}")


def at_commit(root, commit, rel):
    """sha256 of a file as the named commit has it; None if the checkout cannot say."""
    got = subprocess.run(["git", "show", f"{commit}:{rel}"], cwd=root, capture_output=True)
    return None if got.returncode else hashlib.sha256(got.stdout).hexdigest()


def read_runs(paths):
    """the events of the run lists, each once, in the order met."""
    seen, out = set(), []
    for path in paths:
        if not Path(path).is_file():
            continue
        for i, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip() or line in seen:
                continue
            seen.add(line)
            try:
                event = json.loads(line)
                event["event"], event["model"], event["rows"], event["out"]
            except (json.JSONDecodeError, KeyError, TypeError):
                raise AdapterError(f"{path}:{i}: not a line of the run list") from None
            out.append(event)
    return out


def ledger_of(path):
    """the run list: named and there.  Without it a second solve of a row would not show."""
    if not path or not Path(path).is_file():
        raise AdapterError(f"no run list at {path!r}: --ledger names an existing file")
    return Path(path)


def read_records(directory, models, rows, roots):
    """{(row_id, model): (row record, provenance, sha256 of the record file)} from every record file of the wanted
    models."""
    files = sorted(Path(directory).glob("*.json"))
    if not files:
        raise AdapterError(f"no record files in {directory}")
    out = {}
    for path in files:
        try:
            rec = S.read_answers(path)
        except (S.Refused, OSError) as e:
            raise AdapterError(f"{path.name}: {e}") from None
        _keys(rec, path.name, ("format", "model", "solver", "provenance", "rows", "run"))
        _keys(rec["run"], f"{path.name}.run", ("start", "end", "machine", "attempt", "out"))
        if (rec["format"] != RECORD_FORMAT or rec["model"] not in (*MODELS, V1)
                or rec["solver"] not in ("wall", "free")):
            raise AdapterError(f"{path.name}: unknown format, model or solver")
        if rec["model"] not in models:
            continue
        prov = rec["provenance"]
        _keys(prov, f"{path.name}.provenance", ("commit", "script", "source_sha256", "tool_sha256"))
        ours = rec["model"] == V1
        _keys(prov["source_sha256"], f"{path.name}.source_sha256", V1_SOURCES if ours else SOURCES[rec["solver"]])
        for rel, sha in prov["source_sha256"].items():
            src = Path(roots[V1 if ours else rec["solver"]]) / rel
            if not src.is_file() or hashlib.sha256(src.read_bytes()).hexdigest() != sha:
                raise AdapterError(f"{path.name}: solved with another {rel} than the one whose logs are read")
            if at_commit(src.parents[2], prov["commit"], rel) != sha:
                raise AdapterError(f"{path.name}: {rel} differs from the commit the record names")
        _keys(prov["tool_sha256"], f"{path.name}.tool_sha256", TOOLS)
        for rel, sha in prov["tool_sha256"].items():
            here = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
            if sha != here or at_commit(ROOT, "HEAD", rel) != here:
                raise AdapterError(f"{path.name}: {rel} is not the committed file the record was made with")
        digest = sha256_of(path)
        if not isinstance(rec["rows"], dict) or not rec["rows"]:
            raise AdapterError(f"{path.name}: no rows")
        for rid, r in rec["rows"].items():
            where = f"{path.name} {rid}"
            if rid not in rows:
                raise AdapterError(f"{where}: unknown row")
            if ours and rows[rid]["flow"] in V1_HELD_BACK:
                raise AdapterError(f"{where}: this flow is held back for the final check; it must have no record")
            if (rid, rec["model"]) in out:
                raise AdapterError(f"{where}: solved twice for {rec['model']}")
            _keys(r, where, ("inputs", "w", "value_centre", "solves"), ("side", "unfinished", *BESIDE_KEYS))
            row = rows[rid]
            if r["inputs"] != S.inputs_of(row) or r["w"] != row["w"] or r["value_centre"] != row["value_centre"]:
                raise AdapterError(f"{where}: solved with another input, centre or band than the frozen row has now")
            if not ours and unfinished_starts(r):
                raise AdapterError(f"{where}: the solver did not finish SPEC's procedure: "
                                   f"{'; '.join(unfinished_starts(r))}")
            if (row["family"] == "F7") != (rec["solver"] == "free"):
                raise AdapterError(f"{where}: solved by the wrong solver")
            missing = "" if ours else missing_labels(row, r)
            if missing:
                raise AdapterError(f"{where}: the record has no {missing}")
            out[rid, rec["model"]] = (r, prov, digest)
    return out


def sha256_of(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def tool_stamp():
    """"; <file> sha256:<hex>" of the adapter and the publish step, which must be the committed files."""
    out = ""
    for rel in DOC_TOOLS:
        here = sha256_of(ROOT / rel)
        if at_commit(ROOT, "HEAD", rel) != here:
            raise AdapterError(f"{rel} differs from the checkout's HEAD commit; commit it first")
        out += f"; {rel} sha256:{here}"
    return out


def running_parts(directory):
    """the parts of a run directory that a process is working on now: each holds a lock on its file in running/."""
    out = []
    for path in sorted((Path(directory) / "running").glob("*.lock")):
        with open(path, "rb") as f:
            try:
                fcntl.flock(f, fcntl.LOCK_SH | fcntl.LOCK_NB)
            except BlockingIOError:
                out.append(path.stem)
    return out


ELSEWHERE = "running_elsewhere.json"     # written by `merge`: models with a part running in a source directory


def out_id(out):
    """the name of an output directory, made once."""
    path = Path(out) / "out_id"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with open(path, "x", encoding="utf-8") as f:
                f.write(uuid.uuid4().hex[:12] + "\n")
        except FileExistsError:
            pass
    return path.read_text(encoding="utf-8").strip()


def global_lock(run, model):
    """a lock every part of the run `run` also holds, outside its directory: moving or copying the directory on this
    machine does not hide a running part."""
    return Path("/tmp") / f"b1d-running-{run}-{model}.lock"


def held_everywhere(path):
    """is the shared lock of global_lock held by someone?"""
    if not path.is_file():
        return False
    with open(path, "rb") as f:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return True
    return False


def scrub(text):
    """a message without the directories of any absolute path: the run's files are public."""
    return re.sub(r"(?<![\w.])/(?:[^\s/:'\"]+/)+", "", str(text))


def running_models(directory, runs=()):
    """the models with a part running now: in this directory, in a directory `merge` put it together from, or in any of
    the runs `runs` on this machine, wherever its directory is now."""
    out = {x.split("_")[0] for x in running_parts(directory)}
    out |= {m for run in runs for m in (*MODELS, V1) if held_everywhere(global_lock(run, m))}
    path = Path(directory) / ELSEWHERE
    if path.is_file():
        out |= set(json.loads(path.read_text(encoding="utf-8")))
    return out


def start_word(start, row, siblings, where):
    """the status of one start as the frozen scorer works it out from its numbers."""
    error = None
    for state in S.STATES:
        try:
            S.start_state(dict(start, status=state), row, siblings, where)
            return state
        except S.Refused as e:
            error = e
    raise AdapterError(str(error))


def answer_of(rid, model, record, prov, digest, rows, siblings):
    row, where = rows[rid], f"{rid} [{model}]"
    names = S.solve_names(row)
    _keys(record["solves"], f"{where}.solves", names)
    solves = {}
    for name in names:
        _keys(record["solves"][name], f"{where}.{name}", ("starts",))
        starts = record["solves"][name]["starts"]
        if not isinstance(starts, list) or len(starts) != 2 or not all(isinstance(t, dict) for t in starts):
            raise AdapterError(f"{where}.{name}: two start records are expected")
        out = []
        for i, t in enumerate(starts):
            t = dict(t)
            said = t.pop("solver_status", None)              # the free-shear solver states one; the wall solver none
            if "status" in t or t.get("start") != i + 1:
                raise AdapterError(f"{where}.{name}: start {i + 1} expected, without a status word")
            word = start_word(t, row, siblings, f"{where}.{name}.start{i + 1}")
            if said is not None and said != word:
                raise AdapterError(f"{where}.{name}.start{i + 1}: the solver says {said!r}, the scorer's reading of "
                                   f"its numbers is {word!r}")
            out.append(dict(t, status=word))
        solves[name] = dict(starts=out)
    answer = dict(row_id=rid, column=(V1_META if model == V1 else MODELS[model])["column"], inputs=S.inputs_of(row), solves=solves,
                  provenance=dict(commit=prov["commit"], script=f"{prov['script']} record sha256:{digest}"))
    answer["status"] = S.row_state(answer, row, siblings, where)[0]
    if record.get("side"):
        answer["side"] = record["side"]
    return answer


def machine_faults(events, model):
    """{row_id: what happened} of the rows whose last run ended in a machine fault, or never ended."""
    last = {}
    for e in events:
        if e["model"] == model:
            for rid in e["rows"]:
                last[rid] = e
    return {rid: scrub(e.get("error", "started and never ended (killed, or still running)")) for rid, e in last.items()
            if e["event"] == "start" or (e["event"] == "failed" and e.get("fault"))}


GRIDS = tuple(25 * 2 ** k for k in range(1, 12))        # 50 ... 51200
LABELS = ("finer grid failed", "finer grid moved more than the limit")
# the first pattern that fits names the kind; "other" if none does
FAILURE_KINDS = (("tighter tolerance", r"tighter tolerance|tolerance / 10|\(step 3\)"),
                 ("doubled domain", r"doubled domain|domain x\d"), ("level 0", r"level 0"), ("ambient", r"ambient"),
                 ("ruled unconverged", r"held solve ruled"), ("grid", r"intervals|grid"))


def failure_fields(text, solve=None):
    """one failed check solve or attempt as fixed fields.  None of the solver's text is copied: the judge reads these
    before the row's value may be known."""
    text = str(text)
    head = re.match(r"start ([12])\b", text)
    grid = re.search(r"(\d+) intervals", text)
    return dict(solve=solve, start=int(head.group(1)) if head else None,
                grid=int(grid.group(1)) if grid and int(grid.group(1)) in GRIDS else None,
                kind=next((k for k, rx in FAILURE_KINDS if re.search(rx, text)), "other"))


def blind(records, rows, held):
    """what the judge gets of a held row (SPEC section 4): the record without value, centre, band or error.  Only the
    fields listed here are copied, and no free text."""
    def start(t, solve):
        out = {k: t[k] for k in ("start", "iteration_converged", "grid", "grids", "tol", "tol_tight") if k in t}
        if "attempts" in t:
            out["attempts"] = [failure_fields(x, solve) for x in t["attempts"]]
        return out

    out = []
    for (rid, model), high in sorted(held.items()):
        record, _, digest = records[rid, model]
        out.append(dict(
            row=rid, flow=rows[rid]["flow"], model=model, record_sha256=digest, held_solves=sorted(high),
            solves={n: [start(t, n) for t in v["starts"]] for n, v in record["solves"].items()},
            newton_correction=record["newton_correction"], newton_shift=record["newton_shift"],
            failed_checks=[failure_fields(x) for x in record.get("failed_checks", [])],
            finer_grids={n: [dict(start=f["start"], grids=f.get("grids"),
                                  labels=[x for x in f.get("labels") or [] if x in LABELS]) for f in v]
                         for n, v in (record.get("finer_grids") or {}).items()}))
    return dict(held=out)


def build(records, models, rows, logs, wall_only=False, rulings=None, events=()):
    """the answers document.  Every scored row of every wanted model must be there."""
    faulted = {m: machine_faults(events, m) for m in models}        # "not run: machine fault" until repeated
    missing = [f"{rid} [{m}]" for m in models for rid, r in rows.items() if r["scored"] and (rid, m) not in records
               and not (m == V1 and r["flow"] in V1_HELD_BACK) and not (wall_only and r["family"] == "F7")
               and rid not in faulted[m]]
    if missing:
        raise AdapterError(f"{len(missing)} scored rows have no record: {', '.join(missing[:6])}"
                           + (" ..." if len(missing) > 6 else ""))
    sink = {}
    for r in rows.values():
        if r["flow_kind"] == "sink":
            sink.setdefault(r["case_inputs"]["K"], {})[r["quantity"]] = r
    flows = sorted({r["flow"] for r in rows.values()})
    columns, answers = {}, []
    records, held, _ = ruled(records, rows, rulings or {})
    for model in models:
        meta = V1_META if model == V1 else MODELS[model]
        columns[meta["column"]] = dict(
            cal_key=meta.get("cal_key", meta["key"]), reference=meta["key"], wilcox_rough_condition=meta["wilcox"],
            section8={f: v1_section8(logs[V1], f) if model == V1 else section8(logs, f, model) for f in flows})
        for rid, row in rows.items():
            if (rid, model) not in records or (rid, model) in held:
                continue
            siblings = sink.get(row["case_inputs"]["K"]) if row["flow_kind"] == "sink" else None
            try:
                a = answer_of(rid, model, *records[rid, model], rows, siblings)
            except AdapterError:
                raise
            except Exception as e:                       # noqa: BLE001  a malformed record is an error with its row
                raise AdapterError(f"{rid} [{model}]: {type(e).__name__}: {e}") from None
            diff = v1_second_code(logs[V1], row["flow"]) if model == V1 else second_code(logs, row["flow"], model)
            a["single_code"] = diff is None
            if diff is not None:
                a["second_code"] = dict(max_rel_difference=diff)
            answers.append(a)
    stamp = tool_stamp()
    for column in columns:                  # the scorer has no other field: once per column, on its first answer
        first = next((a for a in answers if a["column"] == column), None)
        if first is not None:
            first["provenance"]["script"] += stamp
    doc = dict(format=S.FORMAT, columns=columns, answers=answers)
    try:
        S.evaluate(json.loads(json.dumps(doc)), rows)     # the scorer accepts it, or nothing is written
    except S.Refused as e:
        raise AdapterError(f"the scorer refuses the answers: {e}") from None
    return doc


def left_out(directory, models, rows, wall_only, running, events):
    """{column: why} of the reference models that are not in the document: "still running", "not finished" (some wanted
    row has neither a record nor a named fault) or "left out by choice"."""
    have = {m: set() for m in MODELS}
    for path in Path(directory, "records").glob("*.json"):
        try:
            rec = json.loads(path.read_text(encoding="utf-8"))
            have.setdefault(rec["model"], set()).update(rec["rows"])
        except (json.JSONDecodeError, KeyError, TypeError):
            raise AdapterError(f"{path.name}: not a record") from None
    wanted = {rid for rid, r in rows.items() if r["scored"] and not (wall_only and r["family"] == "F7")}
    out = {}
    for m, meta in MODELS.items():
        if m not in models:
            complete = wanted <= have[m] | set(machine_faults(events, m))
            out[meta["column"]] = "still running" if m in running else \
                "left out by choice" if complete else "not finished"
    return out


def publish_notes(records, rows, args_models, wall_only, still, applied, events, ruled_fails=(), run_id=None,
                  absent=None):
    """what the publish step puts above the scorer's tables (tools/b1d_publish.py)."""
    column = lambda m: (V1_META if m == V1 else MODELS[m])["column"]
    held = [dict(row=rid, column=column(m), model=m, record_sha256=records[rid, m][2],
                 corrections={n: str(v) if isinstance(v, str) or not math.isfinite(v) else v for n, v in high.items()})
            for (rid, m), high in sorted(still.items())]
    labels = [f"{rid} [{column(m)}] {name} start {f['start']}: {'; '.join(f['labels'])}"
              for (rid, m), (r, *_) in sorted(records.items()) if (rid, m) not in still
              for name, starts in (r.get("finer_grids") or {}).items() for f in starts if f.get("labels")]
    checks = [f"{rid} [{column(m)}] {x}" for (rid, m), (r, *_) in sorted(records.items())
              for x in r.get("failed_checks", [])]
    faults = [dict(row=rid, column=column(m), what=what) for m in args_models
              for rid, what in sorted(machine_faults(events, m).items()) if (rid, m) not in records]
    repeated = sorted({f"{rid} [{column(e['model'])}]" for e in events if e.get("repeat_after_fault")
                       and e["model"] in args_models for rid in e["rows"]})
    repeats, unlisted = [], []
    for (rid, m), entry in sorted(records.items()):
        written = [e for e in events if e["event"] == "written" and e["model"] == m and rid in e["rows"]]
        if not any(e.get("record_sha256") == entry[2] for e in written):
            unlisted.append(f"{rid} [{column(m)}]")
        if len({e.get("record_sha256") for e in written}) > 1:
            repeats.append(dict(row=rid, column=column(m), used=entry[2],
                                runs=[{k: e.get(k) for k in ("out", "time", "record_sha256", "repeat_of", "reason")}
                                      for e in written]))
    return dict(wall_only=bool(wall_only), ruled_fails=list(ruled_fails), run_id=run_id,
                runs=sorted({e["out"] for e in events} | ({run_id} if run_id else set())), models=list(args_models),
                left_out=absent or {}, held=held, ruled=applied, labels=labels, repeats=repeats,
                not_in_run_list=unlisted, failed_checks=checks, faults=faults, repeated_after_fault=repeated,
                records={f"{rid} [{column(m)}]": entry[2] for (rid, m), entry in sorted(records.items())})


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--records", required=True)
    ap.add_argument("--model", nargs="+", required=True, choices=[*MODELS, V1])
    ap.add_argument("--wall-root", default=str(ROOT), help="checkout holding the wall solver and its logs")
    ap.add_argument("--free-root", default=str(ROOT), help="checkout holding the free-shear solver and its logs")
    ap.add_argument("--v1-root", default=str(ROOT), help="checkout holding version 1's solver and its log")
    ap.add_argument("--wall-only", action="store_true", help="free-shear rows stay \"not run\"; their logs are not read")
    ap.add_argument("--rulings", default=str(RULINGS), help="the judge's rulings on held solves")
    ap.add_argument("--ledger", default=str(ROOT / RUN_LIST), help="the run list; DIR/runs.jsonl beside the records is read too")
    ap.add_argument("-o", "--out", required=True)
    args = ap.parse_args(argv)
    try:
        rows = S.load_rows()
        run_dir = Path(args.records).resolve().parent
        events = read_runs([ledger_of(args.ledger), run_dir / "runs.jsonl"])
        run_id = out_id(run_dir)
        busy = running_models(run_dir, {run_id} | {e["out"] for e in events})
        # a model with a part running is left out whole, never shown half done
        models = [m for m in args.model if m not in busy]
        running = [m for m in args.model if m in busy]
        if not models:
            raise AdapterError(f"every model named has a part still running: {', '.join(running)}")
        records = read_records(args.records, models, rows,
                               {"wall": args.wall_root, "free": args.free_root, V1: args.v1_root})
        if args.wall_only and any(rows[rid]["family"] == "F7" for rid, _ in records):
            raise AdapterError("--wall-only, but there are free-shear records")
        free_root = None if args.wall_only else args.free_root
        logs = read_logs(args.wall_root, free_root) if set(models) & set(MODELS) else {}
        if V1 in models:
            logs[V1] = read_v1_log(args.v1_root)
        rulings = read_rulings(args.rulings)
        doc = build(records, models, rows, logs, args.wall_only, rulings, events)
        _, still, applied = ruled(records, rows, rulings)
        sidecar = publish_notes(records, rows, models, args.wall_only, still, applied, events,
                                logs.get("ruled_fails", []), run_id,
                                left_out(run_dir, models, rows, args.wall_only, running, events))
        notes = held_notes(still) + finer_notes(records, still)
        if V1 in models:                                      # its column, split as SPEC section 9 asks
            tables = S.build(json.loads(json.dumps(doc)), rows)
            beside = (held_notes(still) + beside_text(Path(args.v1_root) / V1_BESIDE, tables)
                      + finer_notes(records, still))
        else:                                                 # reference models only: what their records carry
            beside = notes or None
    except AdapterError as e:
        print(f"refused: {e}", file=sys.stderr)
        return 2
    tmp = Path(args.out + ".tmp")
    tmp.write_text(json.dumps(doc, indent=1, allow_nan=False) + "\n", encoding="utf-8")
    os.replace(tmp, args.out)
    sidecar["answers_sha256"] = sha256_of(args.out)
    sidecar["labels_and_grids"] = finer_notes(records, still, checks=False)
    judge = Path(args.out + ".held_blind.json")
    if still:
        judge.write_text(json.dumps(blind(records, rows, still), indent=1, allow_nan=False) + "\n", encoding="utf-8")
    else:
        judge.unlink(missing_ok=True)
    Path(args.out + ".notes.json").write_text(json.dumps(sidecar, indent=1, allow_nan=False) + "\n", encoding="utf-8")
    print(f"wrote {args.out}: {len(doc['answers'])} answers, columns {', '.join(doc['columns'])}")
    if beside is not None:
        Path(args.out + ".beside.md").write_text(beside, encoding="utf-8")
        print(beside)
    else:
        Path(args.out + ".beside.md").unlink(missing_ok=True)      # no stale text beside new answers
    return 0


if __name__ == "__main__":
    sys.exit(main())
