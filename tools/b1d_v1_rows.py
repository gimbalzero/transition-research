#!/usr/bin/env python3
"""Solve the B1D rows for version 1 of our rule and write records in the form of tools/b1d_adapter.py.

    python tools/b1d_v1_rows.py plan
    python tools/b1d_v1_rows.py run --out DIR --run-rows [--jobs 4]

Not to be run before the three reference columns are in and judged (SPEC section 9).  `run` solves benchmark rows and
needs --run-rows.  One part is one case; its record is written whole, and a part with a record is not solved again.
Rough walls are recorded as "cannot run".  Not written at all: injection/suction (held back for the final check) and
the curved channel while the page's stress formula is with the judge (turbmom.b1d_v1.PENDING).  Nothing is compared
with a centre or a band: a row's centre enters the starting friction velocity and the step-2 limit, its band the limit.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src")]
import b1d_score as S  # noqa: E402  (frozen; imported, never edited)
from b1d_adapter import RECORD_FORMAT  # noqa: E402
from turbmom import b1d_v1 as V  # noqa: E402

MODEL = "v1"
SOURCES = ("src/turbmom/b1d_v1.py", "src/turbmom/sigma.py")
MAX_JOBS = 4


def quantity_key(row):
    """the solver's output that is this row's scored quantity."""
    group, q = row["quantity_group"], row["quantity"]
    for suffix in ("Cf_inner", "Cf_outer", "Cf_convex", "Cf_concave", "Cf_blown", "Cf_suction", "Retau_unstable",
                   "Retau_stable", "Retau_fixed", "Retau_moving", "Retau_fpg", "Retau_top"):
        if group.endswith(suffix):
            return suffix
    return {"Ub+": "Ub_plus", "lambda": "lambda", "Cf": "Cf", "Re_theta": "Re_theta", "H": "H", "S": "S"}[q]


def case_of(row):
    """the row's inputs under the solver's names; no starting guess yet."""
    c, flow = row["case_inputs"], row["flow"]
    if row["family"] == "F7":
        name = row["row_id"].split(".")[-1]
        if name.startswith("mixing"):
            return dict(flow="mixing_layer", r=c["r"])
        return dict(flow=name)
    if flow in ("channel",):
        return dict(flow=flow, Re_tau=c["Re_tau"])
    if flow == "pipe":
        return dict(flow=flow, Re_b=c["Re_b"] if "Re_b" in c else c["Re_D"])
    if flow == "open_channel":
        return dict(flow=flow, Re_b=c["Re_b"])
    if flow == "annulus_axial":
        return dict(flow="annulus", alpha=c["alpha"], R_b=c["R_b"])
    if flow == "couette":
        return dict(flow=flow, Re_c=c["Re_c"])
    if flow == "couette_poiseuille":
        if "Uw_delta_over_nu" in c:
            return dict(flow="cp_kkh", Re_w=c["Uw_delta_over_nu"], P=c["minus_dP_dx_delta_over_rhoUw2"])
        if "Re_q" in c:
            return dict(flow="cp_flowrate", Re_q=c["Re_q"], Re_w=c["Re_w"])
        if "Re_Uw_h_over_nu" in c:
            return dict(flow="cp_cpqs", Re=c["Re_Uw_h_over_nu"], P=c["P"])
        return dict(flow="cp_cheng", Re=c["Re"])
    if flow in ("rotating_channel", "rotating_pipe"):
        return dict(flow=flow, Re_b=c["Re_b"])                      # the rule's equations close without Omega
    if flow == "curved_channel":
        return dict(flow=flow, Re_b=c["Re_b"], R=c["r_c_over_H"])
    if flow == "compressible_channel":
        return dict(flow=flow, M=c["M_b"], Re_b=c["Re_b"], Pr=0.72)
    if flow == "compressible_pipe":
        return dict(flow=flow, M=c["M_b"], Re_b=c["Re_b"], Pr=0.71)
    if flow == "sink_flow":
        return dict(flow="sink", K=c["K"])
    raise ValueError(flow)


def start_guess(case, refs):
    """friction velocity of the start from the reference values of the case (SPEC section 4 step 4)."""
    f = case["flow"]
    if f == "sink":
        re_th, h = refs.get("Re_theta", 500.0), refs.get("H", 1.45)
        return dict(utau=math.sqrt(case["K"] * re_th * (1 + h)), delta=10 * case["K"] * re_th)
    if "Ub_plus" in refs:
        return dict(utau=1 / refs["Ub_plus"])
    if "lambda" in refs:
        return dict(utau=math.sqrt(refs["lambda"] / 8))
    cf = [v for k, v in refs.items() if k.startswith("Cf")]
    if cf:
        return dict(utau=math.sqrt(sum(cf) / len(cf) / 2))
    ret = [v for k, v in refs.items() if k.startswith("Retau")]
    if ret:
        nu = {"cp_kkh": lambda: 1 / case["Re_w"], "cp_flowrate": lambda: 2 / case["Re_q"],
              "rotating_channel": lambda: 1 / case["Re_b"]}.get(f, lambda: 1 / case.get("Re", 1))()
        return dict(utau=nu * math.sqrt(sum(x * x for x in ret) / len(ret)))
    return {}


def plan(rows):
    """[(case or None, row ids)].  None: no defined form (rough walls)."""
    out, cases = [], {}
    for rid, row in rows.items():
        if row["family"] == "F5":
            out.append((None, [rid]))
        elif row["flow"] == "injection_suction" or row["flow"] in V.PENDING:
            continue
        else:
            case = case_of(row)
            cases.setdefault(json.dumps(case, sort_keys=True), (case, []))[1].append(rid)
    for case, ids in cases.values():
        refs = {quantity_key(rows[i]): rows[i]["value_centre"] for i in ids if rows[i]["value_centre"] is not None}
        out.append((dict(case, **start_guess(case, refs)), ids))
    return out


def solve_part(case, ids, rows):
    """{row_id: row record} of one part."""
    out = {}
    for rid in ids:
        row = rows[rid]
        out[rid] = dict(inputs=S.inputs_of(row), w=row["w"], value_centre=row["value_centre"])
    if case is None:
        for rid in ids:
            out[rid]["solves"] = {name: V.cannot_run() for name in S.solve_names(rows[rid])}
        return out
    wanted = {quantity_key(rows[i]): i for i in ids}

    def limit(rid):
        row = rows[rid]
        return lambda v: S.step2_limit(row, v) if row["w"] is not None else 1e-3 * abs(v)

    got = V.records(case, list(wanted), {q: limit(i) for q, i in wanted.items()})
    for q, rid in wanted.items():
        out[rid]["solves"] = dict(main=got[q])
    return out


def provenance():
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                            check=True).stdout.strip()
    return dict(commit=commit, script="tools/b1d_v1_rows.py",
                source_sha256={f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in SOURCES})


def run_part(task):
    index, out = task
    path = Path(out) / "records" / f"{MODEL}_{index:03d}.json"
    if path.exists():
        return index, "kept"
    rows = S.load_rows()
    case, ids = plan(rows)[index]
    solver = "free" if rows[ids[0]]["family"] == "F7" else "wall"
    record = dict(format=RECORD_FORMAT, model=MODEL, solver=solver, provenance=provenance(),
                  rows=solve_part(case, ids, rows))
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(record, indent=1, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)
    return index, "written"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("plan", "run"))
    ap.add_argument("--out")
    ap.add_argument("--jobs", type=int, default=MAX_JOBS)
    ap.add_argument("--run-rows", action="store_true", help="required to solve benchmark rows")
    args = ap.parse_args(argv)
    rows = S.load_rows()
    parts = plan(rows)
    if args.command == "plan":
        for i, (case, ids) in enumerate(parts):
            print(f"{i:03d} {'cannot run' if case is None else case['flow']}: {' '.join(ids)}")
        print(f"{len(parts)} parts, {sum(len(p[1]) for p in parts)} rows of {len(rows)}")
        return 0
    if not args.run_rows:
        raise SystemExit("this command solves benchmark rows: give --run-rows")
    if not args.out or not 1 <= args.jobs <= MAX_JOBS:
        raise SystemExit("give --out, and --jobs 1 to 4")
    (Path(args.out) / "records").mkdir(parents=True, exist_ok=True)
    with Pool(args.jobs) as pool:
        for index, what in pool.imap_unordered(run_part, [(i, args.out) for i in range(len(parts))]):
            print(f"{index:03d}: {what}", flush=True)
    print(V.FREE_SIDE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
