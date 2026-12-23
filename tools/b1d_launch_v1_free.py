#!/usr/bin/env python3
"""Version 1's one scored run on the FREE-SHEAR rows (reports/turbmom_ops/b1d/launch_v1_free.md).

    python tools/b1d_launch_v1_free.py list
    python tools/b1d_launch_v1_free.py start --out DIR --after ANSWERS... --audit REPORT --run-rows [--jobs 4] [--repeat-of ID --reason TEXT]
    python tools/b1d_launch_v1_free.py check --out DIR --run-rows
    python tools/b1d_launch_v1_free.py compare --out DIR --audit REPORT --run-rows  # second code only
    python tools/b1d_launch_v1_free.py join DIR --others ANSWERS... -o OUTDIR

The runner, adapter, publisher and scorer are frozen and are imported, never edited.  `list` and `start` take the free
parts of the runner's version 1 list and nothing else.  `start` and `shard` refuse until committed S-A, k-omega and SST
verdicts on the five scored rows and the judge's audit of that run are given, and unless the solver files are those of
run 3.  `check` solves each accepted state again (same
machine, under the same permission), requires the recorded number bit for bit, evaluates the equations on it without
any clipping and runs the second code; it prints residuals and differences, never a value.  `join` appends the free
answers to run 3's published wall answers, which stay byte for byte, and writes the page.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src"), str(ROOT / "validation")]
import b1d_adapter as A  # noqa: E402  (frozen; imported, never edited)
import b1d_launch3 as L3  # noqa: E402  (launch 3's verdicts by either edition; imported, never edited)
import b1d_run_rows as R  # noqa: E402  (frozen; imported, never edited)
import b1d_score as S  # noqa: E402  (frozen; imported, never edited)
from turbmom import b1d_v1 as V  # noqa: E402  (frozen; imported, never edited)

B1D = ROOT / "reports" / "turbmom_ops" / "b1d"
RUN3 = B1D / "run3"
ALL_PARTS = R.all_parts
OTHERS = ("S-A", "k-omega 2006", "SST")
# the "who and when" of launch 3, kept: the files that made run 3's numbers
RUN3_FILES = ("src/turbmom/b1d_v1.py", "src/turbmom/sigma.py", "tools/b1d_run_rows.py")
NODE, CLOSURE, CONTINUOUS, SECOND = 1e-12, 1e-7, 1e-3, 1e-3
N_SECOND = 800                                        # the second code's grid, as in check D
SECOND_CODE = "validation/turbmom_b1d_v1_second.py"


# ------------------------------------------------------------------------------------------------------------- run list

def free_parts(args):
    return [p for p in ALL_PARTS(args) if p[1] == "free"]


def runner_args(out, jobs, shard=None, repeat_of=None, reason=None):
    return argparse.Namespace(v1=True, wall_only=False, model=None, machine="1/1", jobs=jobs, shard=shard,
                              out=str(Path(out).resolve()), wall_root=str(ROOT), free_root=str(ROOT),
                              ledger=str(ROOT / R.RUN_LIST), repeat_of=repeat_of, reason=reason)


def listing():
    rows = S.load_rows()
    args = runner_args(".", 4)
    parts = free_parts(args)
    ids = [r for m, s, i in parts for r in R.part_rows(args, s, m, i, rows)]
    assert len(ids) == len(set(ids)) and all(rows[r]["family"] == "F7" for r in ids)
    assert {r for r, row in rows.items() if row["family"] == "F7"} == set(ids)
    return parts, ids, rows


def same_as_run3():
    """refuse unless the solver and runner files are the ones run 3's records name."""
    record = json.loads(sorted((RUN3 / "records").glob("*.json"))[0].read_text(encoding="utf-8"))
    then = {**record["provenance"]["source_sha256"], **record["provenance"]["tool_sha256"]}
    for rel in RUN3_FILES:
        if A.sha256_of(ROOT / rel) != then[rel]:
            raise SystemExit(f"refused: {rel} is not the file run 3 solved with")


def committed_file(path):
    """the path, if it is a file of the repository exactly as HEAD has it; else refused."""
    path = Path(path).resolve()
    if not (path.is_relative_to(ROOT) and path.is_file()
            and A.at_commit(ROOT, "HEAD", path.relative_to(ROOT).as_posix()) == A.sha256_of(path)):
        raise SystemExit(f"refused: {path.name} is not a committed file of the repository")
    return path


def standard_verdicts(docs, rows):
    """{column: {row_id: status}} of the standard models over several published answers documents; "not run" is no
    verdict."""
    out = {}
    for doc in docs:
        for column, got in verdicts(doc, rows)[1].items():
            for rid, status in got.items():
                if status != "not run":
                    out.setdefault(column, {})[rid] = status
    return out


def published_first(paths, audit, rows):
    """SPEC section 9: after the standard models are in and judged.  `paths`: committed answers files that hold a verdict
    of S-A, k-omega and SST on every scored free-shear row; `audit`: the committed report of the judge's audit of that
    run.  Nothing of them is printed."""
    if not paths or not audit:
        raise SystemExit("refused: version 1 is run after the standard models are in and judged: give --after and --audit")
    judged = committed_file(audit)
    if judged.parent != ROOT / "reports" / "turbmom_ops" / "judge":
        raise SystemExit("refused: --audit is not a report of the judge")
    have = standard_verdicts([json.loads(committed_file(p).read_text(encoding="utf-8")) for p in paths], rows)
    lacks = [f"{r} [{c}]" for r, row in rows.items() if row["family"] == "F7" and row["scored"] for c in OTHERS
             if r not in have.get(c, {})]
    if lacks:
        raise SystemExit(f"refused: version 1 is run after the standard models; {len(lacks)} verdicts are not given, "
                         f"first {lacks[0]}")


def start(out, jobs, after, audit, repeat_of=None, reason=None):
    parts, ids, rows = listing()
    same_as_run3()
    published_first(after, audit, rows)
    args = runner_args(out, jobs, None, repeat_of, reason)
    for model, solver, index in parts:                            # nothing is launched that would be refused
        R.require_permission(args, [model], R.part_rows(args, solver, model, index, rows), rows)
    Path(args.out).mkdir(parents=True, exist_ok=True)
    print(f"run {R.out_id(Path(args.out))}: {len(parts)} free-shear parts")
    R.all_parts = free_parts                                      # for the runner's own log names
    for k in range(1, jobs + 1):
        name, log = R.shard_log(args, Path(args.out), k)
        cmd = [str(ROOT / "tools" / "run_resumable.sh"), str(name), str(log),
               str(Path(args.out) / "records" / "*.json"), "--", sys.executable, str(Path(__file__).resolve()), "shard",
               "--shard", f"{k}/{jobs}", "--out", args.out, "--run-rows", "--audit", str(Path(audit).resolve()),
               "--after", *[str(Path(p).resolve()) for p in after]] + R.repeat_args(args)
        subprocess.run(cmd, cwd=ROOT, check=True)


# ----------------------------------------------------------------------------- the equations on a state, nothing clipped

def jet_nodes(kind, S_, xe, n1, amp=0.0):
    """the equations N f' = -S w on the stored nodes of one jet or wake state, written again here with no max, no floor
    and no cut at zero.  Returns node residual, closure errors, signs and what the solver's two cuts at the front do:
    (1) beside the front a step with a stage below zero has that stage's slope set to zero, so its node does not satisfy
    the unclipped step: counted apart, with the largest f at which one starts; (2) the first value that is not positive
    is set to zero, so the last step does not either: the f at which it starts and what is removed (in f^1/2)."""
    xi, f, N, (t, g, _) = V.jet_shoot(kind, S_, xe, n1, 9.0, amp=amp)
    last = int(np.nonzero(g)[0].max())
    signs = dict(min_length=math.inf, min_Sw=math.inf)   # f^1/2 and nu_t are not negative by construction: no test

    def rhs(tt, I, v):
        x = tt * tt
        if tt == 0.0:
            return 0.0, 0.0
        dI = 2 * tt * (v * v * x if kind == "round_jet" else v * v)
        W = 0.5 * I if kind == "plane_jet" else I / x if kind == "round_jet" else x
        L = V.KAPPA * (xe * xe - x * x) / (2 * xe)
        if kind.startswith("round"):
            L *= (x / xe) ** V.Q
        SW = S_ * W * (1.0 + amp * math.exp(-0.5 * x * x))
        signs["min_length"], signs["min_Sw"] = min(signs["min_length"], L), min(signs["min_Sw"], SW)
        return -2 * tt * math.sqrt(SW) / (2 * L), dI

    node, front, I = 0.0, -math.inf, 0.0
    cut = dict(steps=0, residual=0.0, at_f=0.0, last_steps=0, last_at_f=0.0, last_removed=0.0)
    for i in range(min(last + 1, len(t) - 1)):
        h = t[i + 1] - t[i]
        if i == last and t[i + 1] ** 2 >= xe * (1 - 1e-12):          # the front is the edge node: l = 0 there
            front = max(front, 0.0)
            cut.update(last_steps=1, last_at_f=float(f[i]))           # its end is not computed: l = 0 there
            break
        a1, b1 = rhs(t[i], I, g[i])
        a2, b2 = rhs(t[i] + h / 2, I + h / 2 * b1, g[i] + h / 2 * a1)
        a3, b3 = rhs(t[i] + h / 2, I + h / 2 * b2, g[i] + h / 2 * a2)
        a4, b4 = rhs(t[i] + h, I + h * b3, g[i] + h * a3)
        new = g[i] + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        I += h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
        if i < last:
            if min(g[i] + h / 2 * a1, g[i] + h / 2 * a2, g[i] + h * a3) <= 0:          # the solver cut a stage here
                cut.update(steps=cut["steps"] + 1, residual=max(cut["residual"], float(abs(g[i + 1] - new))),
                           at_f=max(cut["at_f"], float(f[i])))
            else:
                node = max(node, abs(g[i + 1] - new))
        else:
            front = new                                            # the solver puts 0 here: f = 0 solves 0 = 0
            cut.update(last_steps=1, last_at_f=float(f[i]), last_removed=float(max(-new, 0.0)))
    at1 = int(np.argmin(np.abs(t - 1.0)))
    x01 = V.one_percent((t, g, V.jet_shoot(kind, S_, xe, n1, 9.0, amp=amp)[3][2]))
    closure = dict(half=abs(float(f[at1]) - 0.5), edge=abs(xe - V.C * x01) / xe)

    # the same equation in f itself, with derivatives and integrals taken from the values alone
    keep = (f > 1e-3) & (xi > 0.02)
    Df = np.gradient(f, xi, edge_order=2)
    base = f * xi if kind == "round_jet" else f
    I = np.r_[0.0, np.cumsum(0.5 * (base[1:] + base[:-1]) * np.diff(xi))]
    with np.errstate(divide="ignore", invalid="ignore"):
        w = 0.5 * f * I if kind == "plane_jet" else f / xi * I if kind == "round_jet" else xi * f
        L = V.KAPPA * (xe * xe - xi * xi) / (2 * xe) * ((xi / xe) ** V.Q if kind.startswith("round") else 1.0)
    src = 1.0 + amp * np.exp(-0.5 * xi * xi)
    res = (L * L * np.abs(Df) * Df + S_ * w * src)[keep]
    continuous = float(np.max(np.abs(res)) / np.max(np.abs(S_ * w * src)[keep]))
    return dict(node=float(node), front=float(front), cut=cut, continuous=continuous, signs=signs, **closure)


def mixing_nodes(r, args, lo, hi):
    """the same for one mixing-layer state: args are those of the solver's last shot (a, b, F(a), n)."""
    a, b, Fa, n = args
    y = V.mixing_shoot(r, lo, hi, a, b, Fa, n)[1]
    eta, sig, f, F = y.T
    signs = dict(min_stress_root=float(sig.min()), min_length=math.inf)

    def rhs(x, s, ff, FF):
        L = V.KAPPA * (x - lo) * (hi - x) / (hi - lo)
        signs["min_length"] = min(signs["min_length"], L)
        return -FF / (2 * L), s / L, ff

    half, node = n // 2, 0.0
    for i in range(len(y) - 1):
        h = (0.0 - a) / half if i < half else (b - 0.0) / half
        x = (a + i * h) if i < half else (i - half) * h
        s0 = y[i, 1:]
        k1 = rhs(x, *s0)
        k2 = rhs(x + h / 2, *(s0 + h / 2 * np.array(k1)))
        k3 = rhs(x + h / 2, *(s0 + h / 2 * np.array(k2)))
        k4 = rhs(x + h, *(s0 + h * np.array(k3)))
        new = s0 + h / 6 * (np.array(k1) + 2 * np.array(k2) + 2 * np.array(k3) + np.array(k4))
        node = max(node, float(np.max(np.abs(y[i + 1, 1:] - new))))
    U = f - r / (1 - r)
    at = lambda v: float(np.interp(v, U, eta))
    mid = at(0.5)
    closure = dict(start=abs(float(f[0]) - r / (1 - r)) + abs(float(sig[0])), end_stress=abs(float(sig[-1])),
                   end_speed=abs(float(f[-1]) - 1 / (1 - r)), zero_F=abs(float(F[half])),
                   edge=(abs(mid + V.C * (at(0.01) - mid) - lo) + abs(mid + V.C * (at(0.99) - mid) - hi)) / (hi - lo))

    # L^2 f'^2 + int F f' = const, from the values of f alone (f' and F worked out again), away from the two ends
    Df = np.gradient(f, eta, edge_order=2)
    L = V.KAPPA * (eta - lo) * (hi - eta) / (hi - lo)
    G = np.r_[0.0, np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(eta))] + Fa
    stress = (L * Df) ** 2
    cum = np.r_[0.0, np.cumsum(0.5 * (G[1:] * Df[1:] + G[:-1] * Df[:-1]) * np.diff(eta))]
    m = len(eta) // 20
    total = (stress + cum)[m:-m]
    continuous = float(np.max(np.abs(total - total[0])) / np.max(stress))
    return dict(node=node, continuous=continuous, signs=signs, **closure)


def solve_state(flow, r, n, start, tol, amp=0.0):
    """(S as the solver returns it, residuals) of one state of the frozen solver."""
    if flow == "mixing_layer":
        shots = []
        real = V.mixing_shoot

        def keep(r_, lo, hi, a, b, Fa, n_, **kw):
            shots.append(((a, b, Fa, n_), lo, hi))
            return real(r_, lo, hi, a, b, Fa, n_, **kw)

        V.mixing_shoot = keep
        try:
            value = V.mixing(r, n, start, tol)[0]
        finally:
            V.mixing_shoot = real
        args, lo, hi = shots[-1]
        return value, mixing_nodes(r, args, lo, hi)
    value, _, _, _, xe = V.jet(flow, n, start, tol, 1.0, amp)
    return value, jet_nodes(flow, value, xe, n // 2, amp)


def passes(res, tol):
    """the criteria, fixed before the run."""
    bad = []
    if res["node"] > NODE:
        bad.append("node equations")
    if "front" in res:
        if res["front"] > NODE:
            bad.append("the front removes a positive f")
        if res["cut"]["at_f"] >= 0.01:                       # f = 0.01 fixes the edge; a cut must lie beyond it
            bad.append("a cut step before the 1 % point")
        if res["cut"]["last_at_f"] >= 0.01:
            bad.append("the last step, set to zero, starts before the 1 % point")
        for key, limit in (("half", CLOSURE), ("edge", 2 * tol)):
            if res[key] > limit:
                bad.append(key)
    else:
        for key, limit in (("start", CLOSURE), ("end_stress", CLOSURE), ("end_speed", CLOSURE), ("zero_F", CLOSURE),
                           ("edge", 2 * tol)):
            if res[key] > limit:
                bad.append(key)
    for key, value in res["signs"].items():
        if value < -NODE or (key == "min_length" and value <= 0):
            bad.append(key)
    return bad


def check_start(flow, r, record, start):
    """the accepted states of one start record: both grids of the pair and the tighter solve."""
    if "grids" not in record:
        return dict(start=start, states=[], note="no accepted state: the record has no grid pair", failed=[])
    states, failed = [], []
    wanted = [(record["grids"][0], record["tol"], record["values"][0]),
              (record["grids"][1], record["tol"], record["values"][1])]
    if "value_tight" in record:
        wanted.append((record["grids"][1], record["tol_tight"], record["value_tight"]))
    for n, tol, recorded in wanted:
        value, res = solve_state(flow, r, n, start, tol)
        bad = passes(res, tol)
        if value != recorded:
            bad.append("not the recorded state (value differs)")
        states.append(dict(res, n=n, tol=tol))
        failed += [f"start {start}, {n} intervals, tol {tol:g}: {x}" for x in bad]
    coarse, fine = states[0]["continuous"], states[1]["continuous"]
    if not (fine <= CONTINUOUS and fine <= coarse * 1.01):
        failed.append(f"start {start}: the equation in f does not close ({coarse:.2e} then {fine:.2e})")
    return dict(start=start, states=states, failed=failed)


def second_code(flow, r, value):
    """(relative difference, None) or (None, why)."""
    import turbmom_b1d_v1_second as second  # noqa: PLC0415
    try:
        other = second.mixing(N_SECOND, r)["S"] if flow == "mixing_layer" else second.jet(N_SECOND, flow, 0.0)["S"]
        diff = abs(float(other) / value - 1)
    except Exception as e:  # noqa: BLE001  a failure of the second code is reported, it is no status of the rule
        return None, type(e).__name__
    if not math.isfinite(diff):
        return None, f"not finite ({diff})"
    return diff, None


def check(out):
    parts, ids, rows = listing()
    same_as_run3()
    args = runner_args(out, 1)
    for model, solver, index in parts:
        R.require_permission(args, [model], R.part_rows(args, solver, model, index, rows), rows)
    report = {}
    for model, solver, index in parts:
        rec = json.loads(R.part_path(out, model, solver, index).read_text(encoding="utf-8"))
        for rid, row_record in rec["rows"].items():
            flow = rows[rid]["flow"]
            r = rows[rid]["case_inputs"].get("r")
            starts = row_record["solves"]["main"]["starts"]
            entry = dict(record_sha256=A.sha256_of(R.part_path(out, model, solver, index)),
                         starts=[check_start(flow, r, t, k) for k, t in enumerate(starts, 1)])
            if "values" in starts[0]:
                diff, why = second_code(flow, r, starts[0]["values"][1])
                entry["second_code"] = dict(rel_difference=diff, failed=why)
            report[rid] = entry
            bad = [x for s in entry["starts"] for x in s["failed"]]
            print(f"{rid}: {'PASS' if not bad else 'FAIL ' + '; '.join(bad)}; second code "
                  f"{json.dumps(entry.get('second_code'))}", flush=True)
    R.write(Path(out) / "free_check.json", report)
    return 1 if any(s["failed"] for e in report.values() for s in e["starts"]) else 0


# ---------------------------------------------------------------------------------------------------------------- join

def agreement(entry):
    """(whether the two codes agree on this row, what to say if not).  Only a finite difference within 0.1 % is
    agreement: NaN, no entry and a failure of the second code are not.  Asked only of a row with a first-code value."""
    second = (entry or {}).get("second_code") or {}
    d = second.get("rel_difference")
    finite = isinstance(d, (int, float)) and not isinstance(d, bool) and math.isfinite(d)
    if not (finite and abs(d) <= SECOND):
        if finite:
            return False, f"the two codes differ by {abs(d):.1e}"
        if second.get("failed"):
            return False, f"the second code gave no value ({second['failed']})"
        return False, "no comparison with the second code"
    return True, None


def not_run_by_second_code(report, rows, valued):
    """{row_id: reason} of every row that is "not run: not verified".  SPEC section 8 is about a flow and column: if
    any row of a flow, scored or reported, that has a value does not agree, every row of that flow is not run.
    `valued`: the rows whose first-code status is "turbulent".  A row without a value (unconverged, cannot run, not
    unique, laminar) has nothing to verify: it keeps its status, a miss, and by itself stops nothing."""
    free = [r for r, row in rows.items() if row["family"] == "F7"]
    why = {}
    for rid in (r for r in free if r in valued):
        ok, text = agreement(report.get(rid))
        if not ok:
            why.setdefault(rows[rid]["flow"], []).append(f"{rid.split('.')[-1]}: {text}")
    return {r: f"not run: not verified ({'; '.join(why[rows[r]['flow']])})" for r in free if rows[r]["flow"] in why}


def compare(out, audit):
    """the second code against the values of a sealed run, alone: the first code is not run.  For the route after a
    fault of the second code (launch page, point 6).  The first free_check.json is kept, and compare.jsonl gets one line
    per comparison; one comparison for each judged correction (`audit`: the judge's report on it)."""
    parts, ids, rows = listing()
    args = runner_args(out, 1)
    for model, solver, index in parts:
        R.require_permission(args, [model], R.part_rows(args, solver, model, index, rows), rows)
    path, first, log = (Path(out) / n for n in ("free_check.json", "free_check.first.json", "compare.jsonl"))
    if not audit:
        raise SystemExit("refused: a comparison is made for a judged correction: give --audit")
    judged = committed_file(audit)
    if judged.parent != ROOT / "reports" / "turbmom_ops" / "judge":
        raise SystemExit("refused: --audit is not a report of the judge")
    code = committed_file(ROOT / SECOND_CODE)
    record = json.loads(R.part_path(out, *parts[0]).read_text(encoding="utf-8"))
    launched = A.at_commit(ROOT, record["provenance"]["commit"], SECOND_CODE)
    before = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()] if log.exists() else []
    line = dict(time=R.now(), commit=subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                                   text=True, check=True).stdout.strip(),
                second_code_sha256=A.sha256_of(code), audit=judged.name)
    if line["second_code_sha256"] == launched:
        raise SystemExit("refused: the second code is the one the run was launched with: there is no correction")
    if any(x["second_code_sha256"] == line["second_code_sha256"] or x["audit"] == line["audit"] for x in before):
        raise SystemExit("refused: this correction has had its comparison")
    if not first.exists():
        first.write_bytes(path.read_bytes())
    line["first_check_sha256"] = A.sha256_of(first)
    if any(x["first_check_sha256"] != line["first_check_sha256"] for x in before):
        raise SystemExit("refused: free_check.first.json is not the file the earlier comparisons kept")
    report = json.loads(path.read_text(encoding="utf-8"))
    for model, solver, index in parts:
        record_path = R.part_path(out, model, solver, index)
        for rid, row_record in json.loads(record_path.read_text(encoding="utf-8"))["rows"].items():
            if report[rid]["record_sha256"] != A.sha256_of(record_path):
                raise SystemExit(f"refused: {rid} was checked on another record")
            start = row_record["solves"]["main"]["starts"][0]
            if "values" in start:
                diff, why = second_code(rows[rid]["flow"], rows[rid]["case_inputs"].get("r"), start["values"][1])
                report[rid]["second_code"] = dict(rel_difference=diff, failed=why)
                print(f"{rid}: second code {json.dumps(report[rid]['second_code'])}", flush=True)
    R.append_run([log], line)
    R.write(path, report)
    return 0


def verdicts(doc, rows):
    """{column: {row_id: status}} by the frozen scorer."""
    result = S.build(json.loads(json.dumps(doc)), rows)
    return result, {c: {r["row_id"]: r["status"] for r in v["rows"]} for c, v in result["rows"].items()}


def joined(wall_text, free_doc):
    """the two documents as one; the wall answers' text is kept byte for byte."""
    wall = json.loads(wall_text)
    if set(wall["columns"]) != set(free_doc["columns"]):
        raise A.AdapterError("the two documents do not have the same column")
    for name, col in free_doc["columns"].items():
        have = wall["columns"][name]
        if any(have["section8"].get(f) != v for f, v in col["section8"].items()) or \
                {k: v for k, v in col.items() if k != "section8"} != {k: v for k, v in have.items() if k != "section8"}:
            raise A.AdapterError("the free-shear checks of the column differ from those run 3 published")
    both = {a["row_id"] for a in wall["answers"]} & {a["row_id"] for a in free_doc["answers"]}
    if both:
        raise A.AdapterError(f"answered twice: {sorted(both)}")
    doc = dict(wall, answers=wall["answers"] + free_doc["answers"])
    text = json.dumps(doc, indent=1, allow_nan=False) + "\n"
    head = wall_text[:wall_text.rindex("\n ]")]
    if not text.startswith(head):
        raise A.AdapterError("the joined document would not keep the published wall answers byte for byte")
    return doc, text


def sign_line(report):
    """what the checked states show about l and nu_t: written from the check's numbers, not assumed."""
    signs = [x["signs"] for e in report.values() for s in e["starts"] for x in s["states"]]
    if not signs:
        return "No state was checked."
    low = lambda key: min((s[key] for s in signs if key in s), default=None)
    length, stress, sw = low("min_length"), low("min_stress_root"), low("min_Sw")
    good = length is not None and length > 0 and all(v is None or v >= -NODE for v in (stress, sw))
    text = ", ".join(f"{name} {v:.1e}" for name, v in (("smallest l", length), ("smallest S w (jets and wakes)", sw),
                     ("smallest stress^1/2 (mixing)", stress)) if v is not None)
    return (f"On the {len(signs)} checked states l is positive where it is used and nu_t is not negative ({text})."
            if good else f"A SIGN TEST FAILS on a checked state ({text}).")


def first_edition(text, rows, not_run):
    """SPEC section 13: the count by the first edition's limits, beside the second's.  Over the wall rows alone when a
    scored free-shear row is not run."""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "answers.json"
        path.write_text(text, encoding="utf-8")
        (_, got), = L3.verdicts(path, True).items()
    wall_only = any(rows[r]["scored"] for r in not_run)
    got = {r: s for r, s in got.items() if s != "reported" and not (wall_only and r.startswith("free_shear."))
           and rows.get(r, {}).get("flow") not in A.V1_HELD_BACK}
    return f"{sum(s == 'pass' for s in got.values())} of {len(got)}" + (" wall rows" if wall_only else "")


def page(doc, others, rows, report, not_run, records, first=None, no_value=None):
    """no_value: {row_id: the first code's status} of the rows of a flow not verified that have no value."""
    beside = json.loads((B1D / "v1_beside_score.json").read_text(encoding="utf-8"))
    fitted = {r for ids in beside["calibration_rows"].values() for r in ids}
    result, mine = verdicts(doc, rows)
    (name, mine), = mine.items()
    complete = not any(rows[r]["scored"] for r in not_run)          # F7 enters on its five scored rows
    counted = {r for r, row in rows.items() if row["scored"] and row["flow"] not in A.V1_HELD_BACK}
    good = {r for r in counted if mine.get(r) == "pass"}
    free = {r for r in counted if rows[r]["family"] == "F7"}
    theirs = standard_verdicts(others, rows)
    n = lambda which: f"{len(good & which)} of {len(which)}"
    wanted = counted if not any(rows[r]["scored"] for r in not_run) else counted - free
    lacks = [f"{r} [{c}]" for c in OTHERS for r in sorted(wanted) if r not in theirs.get(c, {})]
    if lacks:
        raise A.AdapterError(f"{len(lacks)} verdicts of the standard models are missing on the rows compared, first "
                             f"{lacks[0]}: give --others")
    listed = [f"- {r}: {why}" + (f". First code: {(no_value or {})[r]}, not scored" if r in (no_value or {}) else "")
              for r, why in not_run.items()]
    wall = "Wall rows are run 3's published answers, unchanged; the free-shear rows are one later run with the same " \
           "solver files."
    if complete:
        lines = [f"# {name}: {'all scored rows run' if not_run else 'all rows run'}", "",
                 f"**{n(counted)} rows passed, final check (2 injection/suction rows) not run.** 13 rough-wall rows "
                 f"cannot run and count as misses. {wall}", ""]
        compared = counted
        if not_run:
            lines += ["## Not run (reported rows, not counted in any total)", ""]
            lines += listed + [""]
    else:                                       # no family score for F7 and no total: a row not run is no miss
        compared = counted - free
        lines = [f"# {name}: incomplete: F7 not fully run", "",
                 f"**Incomplete: F7 not fully run. Wall rows, as published: {n(compared)} passed, final check (2 "
                 f"injection/suction rows) not run.** No family score for F7 and no total are given. {wall}", "",
                 "## Not run", ""]
        lines += listed + [""]
    lines += ["| Rows | Passed |", "|---|---|", f"| Its own calibration rows | {n(fitted & compared)} |",
              f"| All other rows | {n(compared - fitted)} |"]
    if complete:
        lines += [f"| Wall rows (run 3) | {n(counted - free)} |", f"| Free-shear rows | {n(free)} |"]
    for column in OTHERS:
        got = theirs[column]
        lines.append(f"| {column}, on the same rows | {sum(got[r] == 'pass' for r in compared)} of {len(compared)} |")
    some = {r for r in compared if any(theirs[c][r] != "pass" for c in OTHERS)}
    every = {r for r in compared if all(theirs[c][r] != "pass" for c in OTHERS)}
    if first is not None:
        lines.append(f"| First edition of the limits, same answers | {first} |")
    lines += [f"| Rows that at least one standard model misses | {n(some)} |",
              f"| Rows that all three standard models miss | {n(every)} |", "",
              "Free-shear scored rows: " + "; ".join(f"{r.split('.')[-1]} {mine.get(r, 'not run')}" for r in sorted(free))
              + ".",
              "", "## What the free-shear scores are", "",
              "- All five are calibration rows of version 1, solved before with their outcomes in view: a consistency "
              "score, **no evidence for the rule**.",
              "- The solution is the upper branch, set by the start. Others are on record (Result 50 amendment 3).",
              "- The two starts are the same iteration, so their agreement says nothing about uniqueness.",
              "- The doubled-domain value is equal by construction; it is no test.",
              "- The rule carries no k, omega or transported quantity. " + sign_line(report),
              ""]
    spec = (B1D / "SPEC.md").read_text(encoding="utf-8")
    a = spec.index("> Second edition. 67 of the 106")
    lines += ["\n".join(x.strip() for x in spec[a:spec.index("\n- ", a)].splitlines()), ""]
    old = (RUN3 / "page.md").read_text(encoding="utf-8")
    lines += [p for p in old.split("\n\n") if p.startswith("Two rows, both walls of the annulus")] + [""]
    logged = re.search(r"M so far: (\d+)", (B1D / "versions.md").read_text(encoding="utf-8")).group(1)
    lines += [f"One version scored; M = {logged} logged screens (counted from 2026-12-22 only), all for later versions "
              "([versions.md](../versions.md)). Not blind. No ranking on small differences.", "",
              "Version 1's notes:", ""]
    lines += [f"- {t}" for t in beside["notes"] if "Of 117" not in t and "joint document" not in t]
    lines += ["", "## The free-shear states on the unclipped equations", "",
              "| Row | node equations | stage cuts: steps, largest residual, largest f at start | last step set to zero: "
              "largest f at start, largest removed in f^1/2 | equation from f alone, coarse and fine grid | second code |",
              "|---|---|---|---|---|---|"]
    for rid, e in report.items():
        states = e["starts"][0]["states"]
        s = e.get("second_code") or {}
        diff = s.get("rel_difference")
        cuts = [x["cut"] for x in states if "cut" in x]
        cut = (f"{max(c['steps'] for c in cuts)}, {max(c['residual'] for c in cuts):.1e}, "
               f"{max(c['at_f'] for c in cuts):.1e}") if cuts else "none"
        last = (f"{max(c['last_at_f'] for c in cuts):.1e}, {max(c['last_removed'] for c in cuts):.1e}"
                if any(c["last_steps"] for c in cuts) else "none")
        lines.append(f"| {rid} | " + (f"{max(x['node'] for x in states):.1e} | {cut} | {last} | {states[0]['continuous']:.1e}, "
                     f"{states[1]['continuous']:.1e}" if states else "no accepted state | | | ")
                     + f" | {'-' if diff is None else format(diff, '.1e')} |")
    render = S.render(result, rows)
    grids = A.finer_notes(records, {(r, A.V1) for r in not_run})     # no value of a flow not verified is shown
    return "\n".join(lines) + "\n\n---\n\n" + render + ("\n---\n\n## Free-shear grid values\n\n" + grids if grids else "")


def join(run_dir, others_paths, out):
    out = Path(out)
    if out.resolve() == RUN3.resolve():
        raise A.AdapterError("run 3's files are never edited")
    if (out / "answers.json").exists() or (out / "page.md").exists():
        raise A.AdapterError(f"{out} holds an earlier output, which is kept: name a new directory")
    rows = S.load_rows()
    free_rows = {r: row for r, row in rows.items() if row["family"] == "F7"}
    wall_path = RUN3 / "answers.json"
    wall_text = wall_path.read_text(encoding="utf-8")
    if A.at_commit(ROOT, "HEAD", wall_path.relative_to(ROOT).as_posix()) != A.sha256_of(wall_path):
        raise A.AdapterError("run 3's answers are not the committed file")
    run_dir = Path(run_dir)
    records = A.read_records(run_dir / "records", [A.V1], rows, {A.V1: ROOT})
    if set(r for r, _ in records) != set(free_rows):
        raise A.AdapterError("the records are not exactly the free-shear rows")
    report = json.loads((run_dir / "free_check.json").read_text(encoding="utf-8"))
    if set(report) != set(free_rows) or any(report[r]["record_sha256"] != records[r, A.V1][2] for r in report):
        raise A.AdapterError("free_check.json is not about these records")
    failed = [f"{r}: {x}" for r, e in report.items() for s in e["starts"] for x in s["failed"]]
    if failed:
        raise A.AdapterError("a state failed its check; the judge rules before anything is joined: " + "; ".join(failed))
    free_doc = A.build(records, [A.V1], free_rows, {A.V1: A.read_v1_log(ROOT)})
    valued = {a["row_id"] for a in free_doc["answers"] if a["status"] == "turbulent"}
    not_run = not_run_by_second_code(report, rows, valued)
    no_value = {a["row_id"]: a["status"] for a in free_doc["answers"] if a["row_id"] in not_run
                and a["row_id"] not in valued}
    free_doc["answers"] = [a for a in free_doc["answers"] if a["row_id"] not in not_run]
    doc, text = joined(wall_text, free_doc)
    others = [json.loads(Path(p).read_text(encoding="utf-8")) for p in others_paths]
    written = page(doc, others, rows, report, not_run, records, first_edition(text, rows, not_run), no_value)
    out.mkdir(parents=True, exist_ok=True)
    (out / "answers.json").write_text(text, encoding="utf-8")
    (out / "page.md").write_text(written, encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("list", "start", "shard", "check", "compare", "join"))
    ap.add_argument("run", nargs="?", help="join: the run directory")
    ap.add_argument("--out", "-o")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--shard")
    ap.add_argument("--after", nargs="+", help="start, shard: committed answers of S-A, k-omega, SST on the free rows")
    ap.add_argument("--audit", help="start, shard: the committed report of the judge's audit of that run; compare: "
                                    "the judge's report on the correction")
    ap.add_argument("--others", nargs="+", default=[], help="join: every published answers document of S-A, k-omega, SST")
    ap.add_argument("--run-rows", action="store_true")
    ap.add_argument("--repeat-of")
    ap.add_argument("--reason")
    a = ap.parse_args(argv)
    if a.command == "list":
        parts, ids, rows = listing()
        for m, s, i in parts:
            print(f"{s} {i:03d}: {' '.join(R.part_rows(runner_args('.', 4), s, m, i, rows))}")
        print(f"{len(parts)} parts, {len(ids)} rows, {sum(bool(rows[r]['scored']) for r in ids)} scored; reported only: "
              + ", ".join(r for r in ids if not rows[r]["scored"]))
        return 0
    if a.command == "join":
        try:
            join(a.run, a.others, a.out)
        except A.AdapterError as e:
            print(f"refused: {e}", file=sys.stderr)
            return 2
        return 0
    if not a.run_rows or not a.out:
        raise SystemExit("this command solves benchmark rows: give --out and --run-rows")
    if a.command == "start":
        start(a.out, a.jobs, a.after, a.audit, a.repeat_of, a.reason)
        return 0
    if a.command == "check":
        return check(a.out)
    if a.command == "compare":
        return compare(a.out, a.audit)
    same_as_run3()                                                # `shard` refuses what `start` refuses
    published_first(a.after, a.audit, S.load_rows())
    R.all_parts = free_parts                                      # the one change: no wall row is in the list
    k, n = a.shard.split("/")
    return R.run_shard(runner_args(a.out, int(n), a.shard, a.repeat_of, a.reason))


if __name__ == "__main__":
    sys.exit(main())
