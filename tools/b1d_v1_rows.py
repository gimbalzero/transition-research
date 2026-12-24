#!/usr/bin/env python3
"""The B1D rows as cases of version 1 of our rule (turbmom.b1d_v1), and the records of one case.  Library of
tools/b1d_run_rows.py (`--v1`), which alone solves rows and only with --run-rows.

Rough walls are recorded as "cannot run".  Not planned at all: injection/suction (held back for the final check).
A row record also holds `finer_grids` (every grid to at least 3200, with its label) and, on the curved channel,
`gap_mean` (the plain mean as u_b, printed and never scored).  Nothing is compared with a centre or a
band: a row's centre enters the starting friction velocity and the step-2 limit, its band the limit.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src")]
import b1d_score as S  # noqa: E402  (frozen; imported, never edited)
from turbmom import b1d_v1 as V  # noqa: E402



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
        elif row["flow"] == "injection_suction":
            continue
        else:
            case = case_of(row)
            cases.setdefault(json.dumps(case, sort_keys=True), (case, []))[1].append(rid)
    for case, ids in cases.values():
        refs = {quantity_key(rows[i]): rows[i]["value_centre"] for i in ids if rows[i]["value_centre"] is not None}
        out.append((dict(case, **start_guess(case, refs)), ids))
    return out


def layers(ids, rows):
    """the part's rows in groups that ask for each quantity once.  More than one group only where rows differ in an input the
    rule's equations do not hold (rotation): the same case, one record a row, each group from its own rows' start.  The last
    row of each quantity is in the first group, whose start is the one `plan` gave the case."""
    left, out = list(ids), []
    while left:
        group = {quantity_key(rows[i]): i for i in left}
        out.append([i for i in left if i in group.values()])
        left = [i for i in left if i not in group.values()]
    return out


def solve_part(case, ids, rows):
    """{row_id: row record} of one part."""
    if case is not None and len(layers(ids, rows)) > 1:
        bare, out = {k: v for k, v in case.items() if k not in ("utau", "delta")}, {}
        for group in layers(ids, rows):
            refs = {quantity_key(rows[i]): rows[i]["value_centre"] for i in group if rows[i]["value_centre"] is not None}
            out.update(solve_part(dict(bare, **start_guess(case, refs)), group, rows))
        return {i: out[i] for i in ids}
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

    beside = {}
    got = V.records(case, list(wanted), {q: limit(i) for q, i in wanted.items()}, beside=beside)
    for q, rid in wanted.items():
        out[rid]["solves"] = dict(main=got[q])
        out[rid]["finer_grids"] = dict(main=beside[q]["finer_grids"])
        out[rid]["failed_checks"] = beside[q]["failed_checks"]
        for key in ("gap_mean", "gap_mean_failed"):
            if key in beside[q]:
                out[rid][key] = beside[q][key]
        for key in ("newton_correction", "newton_shift"):              # {solve: value}; wall rows
            if key in beside[q]:
                out[rid][key] = dict(main=beside[q][key])
    return out
