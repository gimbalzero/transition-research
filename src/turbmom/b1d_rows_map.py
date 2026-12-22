"""The rows of reports/turbmom_ops/b1d/rows.json as cases of turbmom.b1d.

Nothing here compares a solution with a row's centre or band.  Two numbers of a row are read for purposes SPEC.md
names: the reference friction velocity of the starting guess (section 4 step 4) and the limit of the grid-doubling
test (section 4 step 2), which depends on the band width and, for absolute bands, on the centre.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

from . import b1d

ROWS = Path(__file__).resolve().parents[2] / "reports" / "turbmom_ops" / "b1d" / "rows.json"
QUANTITY = {"annulus_axial.Cf_inner": "Cf_inner", "annulus_axial.Cf_outer": "Cf_outer",
            "curved_channel.Cf_convex": "Cf_convex", "curved_channel.Cf_concave": "Cf_concave",
            "injection.Cf_blown": "Cf_blown", "injection.Cf_suction": "Cf_suction",
            "rotating_channel.Retau_unstable": "Retau_unstable", "rotating_channel.Retau_stable": "Retau_stable"}


def quantity_key(row):
    """name of the solver output that is this row's scored quantity."""
    q, group = row["quantity"], row["quantity_group"]
    if group in QUANTITY:
        return QUANTITY[group]
    if q == "Retau":
        for suffix, key in (("Retau_fixed", "Retau_fixed"), ("Retau_moving", "Retau_moving"),
                            ("Retau_fpg", "Retau_fpg"), ("Retau_top", "Retau_top")):
            if group.endswith(suffix):
                return key
    return {"Ub+": "Ub_plus", "lambda": "lambda", "Cf": "Cf", "dU+": "dUplus", "Re_theta": "Re_theta", "H": "H"}[q]


def case_inputs(row):
    """the case (solver_equations.md section 6) from the row's `case_inputs`; no starting guess yet."""
    c, flow = row["case_inputs"], row["flow"]
    if flow == "channel":
        return dict(flow="channel", Re_tau=c["Re_tau"])
    if flow == "pipe":
        return dict(flow="pipe", Re_b=c["Re_b"] if "Re_b" in c else c["Re_D"])
    if flow == "open_channel":
        return dict(flow="open_channel", Re_b=c["Re_b"])
    if flow == "annulus_axial":
        return dict(flow="annulus", alpha=c["alpha"], R_b=c["R_b"])
    if flow == "couette":
        return dict(flow="couette", Re_c=c["Re_c"])
    if flow == "couette_poiseuille":
        if "Uw_delta_over_nu" in c:
            return dict(flow="cp_kkh", Re_w=c["Uw_delta_over_nu"], P=c["minus_dP_dx_delta_over_rhoUw2"])
        if "Re_q" in c:
            return dict(flow="cp_flowrate", Re_q=c["Re_q"], Re_w=c["Re_w"])
        if "Re_Uw_h_over_nu" in c:
            return dict(flow="cp_cpqs", Re=c["Re_Uw_h_over_nu"], P=c["P"])
        return dict(flow="cp_cheng", Re=c["Re"])
    if flow == "rotating_channel":
        return dict(flow=flow, Re_b=c["Re_b"], Ro=c["Ro"])
    if flow == "rotating_pipe":
        return dict(flow=flow, Re_b=c["Re_b"], N=c["N"])
    if flow == "curved_channel":
        return dict(flow=flow, Re_b=c["Re_b"], R=c["r_c_over_H"])
    if flow == "injection_suction":
        return dict(flow="injection", Re_m=c["Re_m"], v_over_Um=c["v0_over_Um"])
    if flow in ("rough_wall", "rough_wall_transitional"):
        if row["quantity_group"].endswith("dU_trans"):
            p = row["parameters"]
            return dict(flow="rough_channel", Re_tau=p["Re_tau"], ks_over_delta=p["k_s_over_delta"],
                        measure="bulk" if "barros" in row["row_id"] else "centre")
        if "r_over_k" in c:
            return dict(flow="rough_pipe", r_over_k=c["r_over_k"], Re_D=c["Re_D"])
        return dict(flow="rough_channel", Re_tau=c["Re_tau"], k_over_H=c["k_over_H"], ks_over_k=c["k_s_over_k"])
    if flow == "compressible_channel":
        return dict(flow=flow, M=c["M_b"], Re_b=c["Re_b"], Pr=0.72)
    if flow == "compressible_pipe":
        return dict(flow=flow, M=c["M_b"], Re_b=c["Re_b"], Pr=0.71)
    if flow == "sink_flow":
        return dict(flow="sink", K=c["K"])
    raise ValueError(flow)


def start_guess(case, refs):
    """friction velocity (per wall) of the starting guess, in the case's units, from the reference values `refs`
    {quantity key: centre} of the case's rows."""
    f = case["flow"]
    mean = lambda v: math.sqrt(sum(x * x for x in v) / len(v))
    if f in ("channel", "rough_channel"):
        return dict(utau=1.0)
    if f == "sink":
        re_th, h = refs.get("Re_theta", 500.0), refs.get("H", 1.45)
        # C_f / 2 = K Re_theta (1 + H), the momentum integral; theta / L = K Re_theta; layer thickness about 10 theta
        return dict(utau=math.sqrt(case["K"] * re_th * (1 + h)), delta=10 * case["K"] * re_th)
    if "Ub_plus" in refs:
        return dict(utau=1 / refs["Ub_plus"])
    if "lambda" in refs:
        return dict(utau=math.sqrt(refs["lambda"] / 8))
    cf = [v for k, v in refs.items() if k.startswith("Cf")]
    if cf:
        walls = [math.sqrt(v / 2) for v in cf]
        return dict(utau=walls if len(walls) == 2 else walls[0])
    nu = {"cp_kkh": lambda: 1 / case["Re_w"], "cp_flowrate": lambda: 2 / case["Re_q"], "cp_cpqs": lambda: 1 / case["Re"],
          "cp_cheng": lambda: 1 / case["Re"], "rotating_channel": lambda: 1 / case["Re_b"]}[f]()
    ret = {k: v * nu for k, v in refs.items() if k.startswith("Retau")}
    if f == "cp_kkh":
        a, b = ret.get("Retau_fixed"), ret.get("Retau_moving")
        return dict(utau=[a or b, b or a])
    if f == "cp_flowrate":                    # the moving wall is at y = 0
        a, b = ret.get("Retau_moving"), ret.get("Retau_fixed")
        return dict(utau=[a or b, b or a])
    return dict(utau=mean(list(ret.values())))


def cases(path=ROWS):
    """[(case, rows)] for the distinct wall-bounded cases of the rows in `path`, each with its starting guess.  The
    free-shear rows of rows_f7_f5t.json (family F7) are not cases of this solver."""
    out = {}
    for row in json.loads(Path(path).read_text())["rows"]:
        if row["family"] == "F7":
            continue
        case = case_inputs(row)
        out.setdefault(json.dumps(case, sort_keys=True), (case, []))[1].append(row)
    result = []
    for case, rows in out.values():
        case = dict(case, **start_guess(case, {quantity_key(r): r["value_centre"] for r in rows}))
        result.append((case, rows))
    return result


def limits(rows):
    """{quantity: limit(value)} for the quantities that rows score, and only those (SPEC section 4 step 2):
    min(0.1 %, w/5) of the value, or min(0.1 % of |centre|, w/5) for an absolute band."""
    table = {}
    for r in rows:
        w = r["w"]
        if r["value_unit"].startswith("fraction"):
            table[quantity_key(r)] = (lambda v, lim=min(1e-3, w / 5): lim * abs(v))
        else:
            table[quantity_key(r)] = (lambda v, lim=min(1e-3 * abs(r["value_centre"]), w / 5): lim)
    return table


def run_case(case, rows, model, beside=None, **kw):
    """the raw records of one row case, per row and solve, both starts (reports/turbmom_ops/b1d/scoring.md).  Nothing
    is compared with a centre or a band, and no status is decided here: the scorer does both.

    beside: a dict that receives what the scorer has no field for, {row_id: {"finer_grids": {solve: [start 1,
    start 2]}, "newton_correction": {solve: value}, "newton_shift": {solve: value}, "failed_checks": [line],
    "gap_mean": value (curved channel only)}} (SPEC section 4; tools/b1d_adapter.py).  newton_correction: the largest
    b1d.newton_correction over both starts (accepted grids, their check solves, finer grids); above 1e-5 the row is held.
    newton_shift: the change of the quantity on adding one such correction, in units of the step-2 limit, over the
    flagged solves (0.0 if none).  failed_checks: the check solves of either start that failed to iterate."""
    lim = limits(rows)
    finer, newton, shift, failed = [{}, {}], [{}, {}], [{}, {}], [[], []]
    runs = [b1d.records(case, model, mult, lim, finer=finer[i], newton=newton[i], shift=shift[i], failed=failed[i],
                        **kw) for i, mult in enumerate((1.0, 10.0))]
    out = {}
    for row in rows:
        q = quantity_key(row)
        out[row["row_id"]] = {s: {"starts": [runs[0][q][s], runs[1][q][s]]} for s in runs[0][q]}
        if beside is None:
            continue
        note = beside[row["row_id"]] = {}
        if q in finer[0] and q in finer[1]:
            note["finer_grids"] = {s: [finer[0][q][s], finer[1][q][s]] for s in finer[0][q]}
        for name, both in (("newton_correction", newton), ("newton_shift", shift)):
            worst = note[name] = {}
            for c in both:
                for s, v in c.get(q, {}).items():
                    worst[s] = max(v, worst.get(s, 0.0))
        note["failed_checks"] = failed[0] + failed[1]
        first = runs[0][q].get("main", {})
        if case["flow"] == "curved_channel" and "grids" not in first:
            note["gap_mean_failed"] = "no accepted pair"
        if case["flow"] == "curved_channel" and "grids" in first:
            side = b1d.CaseRun(dict(case, bulk="gap"), model, 1.0, kw.get("tol", 1e-7))
            value = side.level(first["grids"][1])
            if side.ok:
                note["gap_mean"] = value[q]
            else:
                note["gap_mean_failed"] = "; ".join(side.note) or "iteration did not converge"
    return out
