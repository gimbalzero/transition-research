"""tools/b1d_score.py on made-up answers only.  Every expected result is worked out by hand in the test."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import b1d_score as S  # noqa: E402

ROWS = S.load_rows()

ANNULUS = "annulus_axial.Cf_i.alpha0.5"          # centre 0.00875, w = 0.01 relative: limit min(0.1%, 0.2%) = 0.1%
OPEN = "open_channel.Ub.Re3009"                  # w = 0.003 relative: limit min(0.1%, 0.06%) = 0.06%
BARROS = "rough_channel.dU_trans.barros_p05.pt06"  # centre 0.955, w = 0.15 U+: limit min(0.000955, 0.03) U+
JET = "free_shear.S.plane_jet"
SINK_RE = "sink_flow.Re_theta.K1.5e-06"          # centre 690, w = 0.03
SINK_H = "sink_flow.H.K1.5e-06"                  # centre 1.419, w = 0.01
F4 = ["injection.Cf_blown", "injection.Cf_suction"]
F7 = [JET, "free_shear.S.round_jet", "free_shear.S.plane_wake", "free_shear.S.mixing_r0",
      "free_shear.S.mixing_r06"]


def at(rid, err=0.0):
    """the value `err` away from the centre: relative, or in U+ for an absolute band."""
    r = ROWS[rid]
    return r["value_centre"] + err if S.is_absolute(r) else r["value_centre"] * (1 + err)


def start(k, rid, value, status="turbulent", grid=0.0, tight=0.0, nut=50.0, **extra):
    """one made-up start: `grid` = fine minus coarse, `tight` = tighter-tolerance value minus fine."""
    kind = ROWS[rid]["flow_kind"]
    out = dict(start=k, status=status, iteration_converged=True, grids=[200, 400], values=[value - grid, value],
               value_tight=value + tight, tol=1e-7, tol_tight=1e-8, nut_max=nut)
    if kind == "free":
        out.update(ambient_sequence=[value, value], domain_sequence=[value, value])
        out["nut_max"] = 0.02 if nut == 50.0 else nut
    if kind == "sink":
        pair = {"Re_theta": 690.0, "H": 1.435}
        out.update(ambient_sequence=[pair, pair], domain_sequence=[pair, pair])
    out.update(extra)
    return out


def answer(rid, value=None, column="made-up A", status="turbulent", starts=None, single=False, diff=0.0, **extra):
    row = ROWS[rid]
    value = at(rid) if value is None else value
    if starts is None:
        starts = [start(1, rid, value), start(2, rid, value)]
    if S.solve_names(row) == ("main",):
        solves = {"main": {"starts": starts}}
    else:                                          # smooth U+ = 20 + value, rough U+ = 20: Delta U+ = value
        solves = {"smooth": {"starts": [start(k, rid, 20.0 + value) for k in (1, 2)]},
                  "rough": {"starts": [start(k, rid, 20.0) for k in (1, 2)]}}
    out = dict(row_id=rid, column=column, inputs=S.inputs_of(row), status=status, single_code=single,
               provenance=dict(commit="0000000", script="made-up"), solves=solves)
    if not single:
        out["second_code"] = dict(max_rel_difference=diff)
    out.update(extra)
    return out


def checks(result="pass", flows=None):
    flows = flows or {r["flow"] for r in ROWS.values()}
    return {f: {n: dict(result=result, log=f"made-up/{n}.log") for n in S.SECTION8} for f in flows}


def doc(answers, columns=("made-up A",), cal=None):
    return json.loads(json.dumps(dict(format=S.FORMAT, invented=True,
                                      columns={c: dict(cal_key=cal, reference=None, section8=checks())
                                               for c in columns},
                                      answers=answers)))


def result_of(a):
    return S.evaluate(doc([a]), ROWS)[1][a["row_id"], a["column"]]


def refused(answers, match, **kw):
    with pytest.raises(S.Refused, match=match):
        S.build(doc(answers, **kw), ROWS)


# --------------------------------------------------------------------------------------------------- the band

@pytest.mark.parametrize("err, status, near", [
    (0.0, "pass", False), (0.01, "pass", False), (-0.01, "pass", False),        # exactly at w
    (0.0100001, "fail", True), (0.02, "fail", True), (-0.02, "fail", True),     # exactly at 2w: near
    (0.0200001, "fail", False), (-0.0200001, "fail", False)])
def test_band_edges_relative(err, status, near):
    r = result_of(answer(ANNULUS, at(ANNULUS, err)))
    assert (r["status"], r["near"]) == (status, near)
    assert r["error"] == pytest.approx(err, abs=1e-12)


@pytest.mark.parametrize("err, status, near", [
    (0.15, "pass", False), (-0.15, "pass", False), (0.151, "fail", True), (0.30, "fail", True),
    (0.301, "fail", False)])
def test_band_edges_absolute(err, status, near):
    r = result_of(answer(BARROS, at(BARROS, err)))
    assert (r["status"], r["near"]) == (status, near)
    assert r["error"] == pytest.approx(err, abs=1e-12)                          # in U+, not a fraction


# ------------------------------------------------------------------------------------------------- the limits

def test_step2_limit_values():
    assert S.step2_limit(ROWS[ANNULUS], 2.0) == pytest.approx(0.001 * 2.0)
    assert S.step2_limit(ROWS[OPEN], 20.0) == pytest.approx(0.0006 * 20.0)       # w/5 binds
    assert S.step2_limit(ROWS[BARROS], 99.0) == pytest.approx(0.000955)          # 0.1% of |centre|
    tight = dict(value_unit="absolute (U+)", value_centre=1.0, w=0.001)
    assert S.step2_limit(tight, 99.0) == pytest.approx(0.0002)                   # w/5 binds


@pytest.mark.parametrize("rid, limit", [(ANNULUS, 0.001), (OPEN, 0.0006)])
def test_grid_change_either_side_of_the_limit(rid, limit):
    v = at(rid)
    for factor, state in ((0.99, "turbulent"), (1.01, "unconverged")):
        s = [start(k, rid, v, status=state, grid=factor * limit * v, grids=[12800, 25600]) for k in (1, 2)]
        assert result_of(answer(rid, v, status=state, starts=s))["state"] == state


@pytest.mark.parametrize("rid, limit", [(ANNULUS, 0.001), (OPEN, 0.0006)])
def test_two_starts_either_side_of_the_limit(rid, limit):
    v = at(rid)
    for factor, state in ((0.99, "turbulent"), (1.01, "not unique")):
        s = [start(1, rid, v), start(2, rid, v * (1 + factor * limit))]
        r = result_of(answer(rid, v, status=state, starts=s))
        assert r["status"] == ("pass" if state == "turbulent" else "not unique")
        assert r["starts"] == [v, v * (1 + factor * limit)]                      # both printed


def test_start_one_is_the_scored_value_and_a_straddle_is_marked():
    a, b = at(ANNULUS, 0.0099), at(ANNULUS, 0.0105)                              # 0.06% apart; band 1%
    r = result_of(answer(ANNULUS, a, starts=[start(1, ANNULUS, a), start(2, ANNULUS, b)]))
    assert (r["value"], r["status"], r["straddle"]) == (a, "pass", True)


def test_tighter_tolerance_must_move_less_than_a_tenth_of_the_limit():
    v = at(ANNULUS)
    for factor, state in ((0.09, "turbulent"), (0.11, "unconverged")):
        s = [start(k, ANNULUS, v, status=state, tight=factor * 0.001 * v) for k in (1, 2)]
        assert result_of(answer(ANNULUS, v, status=state, starts=s))["status"] in ("pass", state)


@pytest.mark.parametrize("change, why", [
    (dict(tol_tight=2e-8), "tenfold tighter"), (dict(grids=[200, 300]), "n and 2n"),
    (dict(grids=[25600, 51200]), "finest grid is 25600"),
    (dict(values=[0.9 * at(ANNULUS), at(ANNULUS)], grids=[6400, 12800]), "stopped below 25600")])
def test_unfinished_procedure_is_refused(change, why):
    v = at(ANNULUS)
    s = [start(k, ANNULUS, v, status="unconverged", **change) for k in (1, 2)]
    refused([answer(ANNULUS, v, status="unconverged", starts=s)], why)


def test_unconverged_needs_the_full_attempt():
    v = at(ANNULUS)
    full = [start(k, ANNULUS, v, status="unconverged", values=[0.9 * v, v], grids=[12800, 25600]) for k in (1, 2)]
    assert result_of(answer(ANNULUS, v, status="unconverged", starts=full))["status"] == "unconverged"
    bare = [dict(start=k, status="unconverged", iteration_converged=False) for k in (1, 2)]
    refused([answer(ANNULUS, v, status="unconverged", starts=bare)], "recorded with grid")


def test_delta_u_difference_stopped_below_the_finest_grid_is_refused():
    b = answer(BARROS, status="unconverged")
    b["solves"]["smooth"]["starts"] = [start(k, BARROS, 20.955, grid=0.0009) for k in (1, 2)]
    b["solves"]["rough"]["starts"] = [start(k, BARROS, 20.0, grid=-0.0009) for k in (1, 2)]
    refused([b], "stopped below 25600")


# ------------------------------------------------------------------------------------------------ the statuses

def test_laminar_and_one_start_laminar():
    v = at(ANNULUS)
    lam = [start(k, ANNULUS, v, status="laminar", nut=0.999) for k in (1, 2)]
    assert result_of(answer(ANNULUS, v, status="laminar", starts=lam))["status"] == "laminar"
    one = [start(1, ANNULUS, v), start(2, ANNULUS, v, status="laminar", nut=0.999)]
    assert result_of(answer(ANNULUS, v, status="not unique", starts=one))["status"] == "not unique"
    at_one = [start(k, ANNULUS, v, nut=1.0) for k in (1, 2)]                      # "below 1" is laminar
    assert result_of(answer(ANNULUS, v, starts=at_one))["status"] == "pass"


def test_free_shear_laminar_threshold():
    v = at(JET)
    s = [start(k, JET, v, status="laminar", nut=0.99e-4) for k in (1, 2)]
    assert result_of(answer(JET, v, status="laminar", starts=s))["status"] == "laminar"


def test_one_unconverged_start_decides():
    v = at(ANNULUS)
    bad = dict(start=2, status="unconverged", iteration_converged=False, grid=400, attempts=["made-up restart"])
    lam = start(1, ANNULUS, v, status="laminar", nut=0.5)
    r = result_of(answer(ANNULUS, v, status="unconverged", starts=[lam, bad]))
    assert (r["status"], r["value"], r["starts"][1]) == ("unconverged", None, None)


def test_cannot_run_no_defined_form():
    s = [dict(start=k, status="cannot run", iteration_converged=True, cannot_run="no defined form") for k in (1, 2)]
    assert result_of(answer(ANNULUS, status="cannot run", starts=s))["status"] == "cannot run"


def test_cannot_run_ambient_sequence_does_not_settle():
    v = at(JET)
    seq = [v * (1 + 0.01 * j) for j in range(9)]                                  # about 1% a level, j = 0..8
    s = [start(k, JET, v, status="cannot run", ambient_sequence=seq) for k in (1, 2)]
    assert result_of(answer(JET, v, status="cannot run", starts=s))["status"] == "cannot run"
    short = [start(k, JET, v, status="cannot run", ambient_sequence=seq[:5]) for k in (1, 2)]
    refused([answer(JET, v, status="cannot run", starts=short)], "stops before it settled")


def test_sink_needs_both_quantities_to_settle():
    moving = [{"Re_theta": 690.0, "H": 1.435 * (1 + 0.01 * j)} for j in range(9)]   # H moves 1% a step
    s = [start(k, SINK_RE, 690.0, status="cannot run", ambient_sequence=moving) for k in (1, 2)]
    assert result_of(answer(SINK_RE, 690.0, status="cannot run", starts=s))["status"] == "cannot run"


def test_domain_doubling_changes_the_result():
    v = at(JET)
    seq = [v * 1.002 ** j for j in range(5)]                                      # 0.2% at all four doublings
    s = [start(k, JET, v, status="unconverged", domain_sequence=seq) for k in (1, 2)]
    assert result_of(answer(JET, v, status="unconverged", starts=s))["status"] == "unconverged"
    for short, why in ((seq[:4], "before its allowed repeats"), ([v, v, v], "goes on after it had settled")):
        s = [start(k, JET, v, status="unconverged", domain_sequence=short) for k in (1, 2)]
        refused([answer(JET, v, status="unconverged", starts=s)], why)


def test_sink_without_an_ambient_sequence_says_why():
    def sink(**extra):
        s = [start(k, SINK_RE, 690.0, ambient_sequence=None, **extra) for k in (1, 2)]
        return answer(SINK_RE, 690.0, starts=s)
    good = dict(reason="made-up fixed ambient", k=None, omega=None)
    out = S.build(doc([sink(ambient_null=good)]), ROWS)
    row = next(r for r in out["rows"]["made-up A"]["rows"] if r["row_id"] == SINK_RE)
    assert row["status"] == "pass" and "no ambient sequence: made-up fixed ambient" in row["marks"]
    refused([sink()], "needs ambient_null")
    refused([sink(ambient_null=dict(good, reason=" "))], "say why")
    for q in ("k", "omega"):
        refused([sink(ambient_null={**good, q: 1e-6})], f"non-zero ambient {q}")


@pytest.mark.parametrize("name", ["laminar", "manufactured"])
@pytest.mark.parametrize("result", ["fail", "not done", None])
def test_pair_that_has_not_passed_both_checks_is_not_run(name, result):
    d = doc([answer(F4[0]), answer(F4[1])])
    if result is None:                                                            # no entry for the flow at all
        del d["columns"]["made-up A"]["section8"]["injection_suction"]
    else:
        d["columns"]["made-up A"]["section8"]["injection_suction"][name]["result"] = result
    out = S.build(d, ROWS)
    assert out["families"]["F4"]["made-up A"]["score"] is None
    assert out["rows_passed"]["F4"]["made-up A"]["run"] == 0


def test_flow_with_no_second_code_in_any_column_is_not_run():
    cols = ("made-up A", "made-up B")
    alone = [answer(r, column=c, single=True) for c in cols for r in F4]
    out = S.build(doc(alone, columns=cols), ROWS)
    assert out["rows_passed"]["F4"]["made-up A"]["run"] == 0
    one = [answer(r, column="made-up A") for r in F4] + [answer(r, column="made-up B", single=True) for r in F4]
    out = S.build(doc(one, columns=cols), ROWS)
    assert out["families"]["F4"]["made-up B"] == dict(score=1.0, single_code=True)


def _no_form(rid, column):
    s = [dict(start=k, status="cannot run", iteration_converged=True, cannot_run="no defined form") for k in (1, 2)]
    a = answer(rid, column=column, status="cannot run", starts=s)
    del a["second_code"]
    return a


def test_no_defined_form_fails_whatever_the_checks_say():
    # "ours" passes every scored row outside F4: seven families at 1 and F4 at 0, (7 + 0) / 8 = 0.875.
    answers = [_no_form(r, "ours") if r in F4 else answer(r, column="ours")
               for r, row in ROWS.items() if row["scored"]]
    d = doc(answers, columns=("ours",))
    del d["columns"]["ours"]["section8"]["injection_suction"]                      # no check can exist for it
    out = S.build(d, ROWS)
    assert out["families"]["F4"]["ours"]["score"] == 0.0
    assert out["headline"]["with F7"]["columns"]["ours"]["score"] == pytest.approx(0.875)
    assert out["left_out"] == []
    # one start cannot declare it alone
    half = _no_form(F4[0], "ours")
    half["solves"]["main"]["starts"][1] = start(2, F4[0], at(F4[0]))
    refused([half], "both starts or by neither", columns=("ours",))


def test_a_column_that_failed_the_checks_is_no_second_code_cover():
    cols = ("made-up A", "made-up B")
    d = doc([answer(r, column="made-up A") for r in F4] + [answer(r, column="made-up B", single=True) for r in F4],
            columns=cols)
    d["columns"]["made-up A"]["section8"]["injection_suction"]["laminar"]["result"] = "fail"
    out = S.build(d, ROWS)
    assert out["rows_passed"]["F4"]["made-up B"]["run"] == 0
    row = next(r for r in out["rows"]["made-up B"]["rows"] if r["row_id"] == F4[0])
    assert (row["status"], row["worked_out"]) == ("not run", "pass")
    assert row["reasons"][0].startswith("check not passed")
    assert "not run (worked out: pass, not scored)" in S.render(out, ROWS)
    missing = next(r for r in out["rows"]["made-up B"]["rows"] if r["row_id"] == ANNULUS)
    assert missing["reasons"] == ["no answer given"]


def test_malformed_ambient_null_on_a_failed_iteration_is_refused():
    for bad in ("fixed", 1, {"reason": "x"}, {"reason": "x", "k": 1.0, "omega": None}):
        s = [dict(start=k, status="unconverged", iteration_converged=False, grid=400, attempts=["made-up"],
                  ambient_sequence=None, ambient_null=bad) for k in (1, 2)]
        refused([answer(SINK_RE, 690.0, status="unconverged", starts=s)], "ambient")


def test_a_grid_that_cannot_reach_the_finest_is_refused():
    v = at(ANNULUS)
    s = [start(k, ANNULUS, v, grids=[300, 600]) for k in (1, 2)]
    refused([answer(ANNULUS, v, starts=s)], "cannot reach 25600 by doubling")
    for grids in ([25, 50], [12800, 25600]):
        s = [start(k, ANNULUS, v, grids=grids) for k in (1, 2)]
        assert result_of(answer(ANNULUS, v, starts=s))["status"] == "pass"


def test_absent_reference_columns_are_named_and_change_nothing():
    d = doc(_column("made-up A", {F4[0]: 0.0, F4[1]: 0.05}))
    base = S.build(d, ROWS)
    d["columns"]["made-up A"]["reference"] = "SST"
    out = S.build(d, ROWS)
    assert base["reference_absent"] == ["S-A (with f_t2)", "k-omega 2006", "SST 1994"]
    assert out["reference_absent"] == ["S-A (with f_t2)", "k-omega 2006"]
    assert out["families"] == base["families"] and out["rows"] == base["rows"]
    assert "Reference columns of SPEC section 7 absent: S-A (with f_t2), k-omega 2006." in S.render(out, ROWS)


def test_partial_and_the_families_left_out_are_named():
    out = S.build(doc(_column("made-up A", {F4[0]: 0.0, F4[1]: 0.0})), ROWS)
    assert out["left_out"] == ["F1", "F2", "F3", "F5", "F6", "F7", "F8"]
    assert out["headline"]["without F7"]["left_out"] == ["F1", "F2", "F3", "F5", "F6", "F8"]
    text = S.render(out, ROWS)
    assert text.splitlines()[0].endswith("partial: F1, F2, F3, F5, F6, F7, F8 left out")
    assert "(1 of 8 families), partial: F1, F2, F3, F5, F6, F8 left out" in text
    every = S.build(doc([answer(r) for r, row in ROWS.items() if row["scored"]]), ROWS)
    assert every["left_out"] == [] and "partial" not in S.render(every, ROWS)


def test_delta_u_takes_the_status_of_either_solve():
    a = answer(BARROS, status="laminar")
    a["solves"]["smooth"]["starts"] = [start(k, BARROS, 20.955, status="laminar", nut=0.5) for k in (1, 2)]
    assert result_of(a)["status"] == "laminar"
    # each solve inside 0.000955 U+, their difference (0.0018 U+) outside it
    fine = [12800, 25600]
    b = answer(BARROS, status="unconverged")
    b["solves"]["smooth"]["starts"] = [start(k, BARROS, 20.955, grid=0.0009, grids=fine) for k in (1, 2)]
    b["solves"]["rough"]["starts"] = [start(k, BARROS, 20.0, grid=-0.0009, grids=fine) for k in (1, 2)]
    assert result_of(b)["status"] == "unconverged"


def test_second_code_disagreement_is_not_run():
    assert result_of(answer(ANNULUS, diff=0.001))["status"] == "pass"
    assert result_of(answer(ANNULUS, diff=0.0011))["status"] == "not run"
    # it is the check of the flow and column pair: one number for all its rows
    refused([answer(F4[0], diff=0.0011), answer(F4[1], diff=0.0002)], "second_code differs")


# ------------------------------------------------------------------------------------------------- the refusals

def test_status_word_that_disagrees_stops_the_run():
    refused([answer(ANNULUS, status="laminar")], "the answers say 'laminar', the numbers give 'turbulent'")
    s = [start(1, ANNULUS, at(ANNULUS), status="laminar"), start(2, ANNULUS, at(ANNULUS))]
    refused([answer(ANNULUS, starts=s)], "start1: the answers say 'laminar'")


def test_unknown_row_duplicate_and_unknown_column():
    a = answer(ANNULUS)
    refused([dict(a, row_id="annulus_axial.Cf_i.alpha0.7")], "unknown row id")
    refused([a, a], "duplicate answer")
    refused([dict(a, column="made-up B")], "not declared")


def test_non_finite_values(tmp_path):
    a = answer(ANNULUS)
    a["solves"]["main"]["starts"][0]["nut_max"] = float("inf")
    refused([a], "non-finite")
    for text in ('{"x": NaN}', '{"x": -Infinity}'):
        p = tmp_path / "a.json"
        p.write_text(text)
        with pytest.raises(S.Refused, match="non-finite"):
            S.read_answers(p)


def test_duplicate_json_key(tmp_path):
    p = tmp_path / "a.json"
    p.write_text('{"a": 1, "a": 2}')
    with pytest.raises(S.Refused, match="duplicate key"):
        S.read_answers(p)


def test_inputs_that_differ_from_the_frozen_ones():
    a = answer(ANNULUS)
    a["inputs"]["R_b"] *= 1.000001
    refused([a], "inputs differ")
    b = answer(ANNULUS)
    del b["inputs"]["alpha"]
    refused([b], "inputs differ")


def test_single_code_rules():
    refused([answer("channel.Ub.Re186", single=True)], "requires a second code")
    refused([answer(F4[0], single=True), answer(F4[1])], "single_code differs")


def test_side_value_on_the_wrong_row():
    refused([answer(ANNULUS, side=dict(inertial_frame=1.0))], "no such column")


# --------------------------------------------------------------------------------------------------- the scores

def _column(column, errs):
    return [answer(rid, at(rid, e), column=column) for rid, e in errs.items()]


def test_family_withheld_when_one_row_is_missing_for_one_column():
    cols = ("made-up A", "made-up B")
    answers = _column("made-up A", {F4[0]: 0.0, F4[1]: 0.05}) + _column("made-up B", {F4[0]: 0.0})
    out = S.build(doc(answers, columns=cols), ROWS)
    assert out["families"]["F4"]["made-up A"]["score"] == 0.5
    assert out["families"]["F4"]["made-up B"]["score"] is None
    assert out["flows"]["F4"]["injection_suction"]["made-up B"]["score"] is None
    assert out["headline"]["without F7"]["families"] == []                        # no family run by both
    assert out["rows_passed"]["all"]["made-up B"] == dict(rows=117, run=1, passed_half_w=1, passed_w=1, passed_2w=1)


def test_headline_with_and_without_f7():
    # F4: one of two rows passes -> 1/2.  F7: plane jet pass, round jet fail, wake pass, mixing one of two -> 1/2;
    # family = (1 + 0 + 1 + 1/2) / 4 = 0.625.  With F7: (0.5 + 0.625) / 2 = 0.5625.  Without: 0.5.
    errs = {F4[0]: 0.0, F4[1]: 0.05, F7[0]: 0.1, F7[1]: 0.2, F7[2]: -0.1, F7[3]: 0.0, F7[4]: 0.25}
    out = S.build(doc(_column("made-up A", errs)), ROWS)
    assert out["families"]["F7"]["made-up A"]["score"] == pytest.approx(0.625)
    with_, without = out["headline"]["with F7"], out["headline"]["without F7"]
    assert with_["families"] == ["F4", "F7"] and without["families"] == ["F4"]
    assert with_["columns"]["made-up A"]["score"] == pytest.approx(0.5625)
    assert without["columns"]["made-up A"]["score"] == pytest.approx(0.5)
    assert without["label"] == "wall-bounded 1-D" and out["label"] == "wall-bounded 1-D"
    # at w: F4[0], plane jet, wake, mixing r0 = 4 (round jet 20% against 12.9%, r = 0.6 25% against 20.1%).
    # at w/2 the same 4 (jet 10% <= 11.0%, wake 10% <= 15.2%).  at 2w: all but F4[1] (5% against 2%) = 6.
    assert out["rows_passed"]["all"]["made-up A"] == dict(rows=117, run=7, passed_half_w=4, passed_w=4,
                                                          passed_2w=6)


def test_no_with_f7_headline_without_f7_rows():
    out = S.build(doc(_column("made-up A", {F4[0]: 0.0, F4[1]: 0.0})), ROWS)
    assert out["headline"]["with F7"]["families"] == []
    assert out["headline"]["without F7"]["columns"]["made-up A"]["score"] == 1.0
    assert "Headline with F7: not available" in S.render(out, ROWS)


def test_dean_cell_caveat_is_on_the_curved_channel_rows():
    out = S.build(doc([]), ROWS)
    for r in out["rows"]["made-up A"]["rows"]:
        assert (S.DEAN in r["marks"]) == (r["flow"] == "curved_channel")


def test_reported_rows_are_listed_and_never_counted():
    rid = "free_shear.S.round_wake"
    out = S.build(doc([answer(rid, at(rid, 5.0))]), ROWS)
    # second edition: the list also holds the two set-aside rows, so the round wake is found by name
    assert next(r for r in out["rows"]["made-up A"]["reported"] if r["row_id"] == rid)["status"] == "reported"
    assert out["rows_passed"]["all"]["made-up A"]["run"] == 0


def test_fitted_rows_counted_apart_from_the_stored_labels():
    # 7 rows carry "cal" for k-omega-2006 in rows.json (5 Nikuradse, 2 rough-channel); F4 rows are not named.
    out = S.build(doc(_column("made-up A", {F4[0]: 0.0, F4[1]: 0.05}), cal="k-omega-2006"), ROWS)
    assert set(out["fitted"]["F4"]["made-up A"]) == {"not known"}
    assert out["fitted"]["F5"]["made-up A"]["fitted"]["rows"] == 13              # 7 fully rough + 6 transitional
    assert out["fitted"]["F4"]["made-up A"]["not known"]["passed_w"] == 1


def test_column_name_changes_nothing():
    for name in ("made-up A", "any other name"):
        out = S.build(doc(_column(name, {F4[0]: 0.0, F4[1]: 0.05}), columns=(name,)), ROWS)
        assert out["families"]["F4"][name]["score"] == 0.5


def test_tables_and_notes(tmp_path):
    p, md, js = tmp_path / "a.json", tmp_path / "t.md", tmp_path / "t.json"
    p.write_text(json.dumps(doc(_column("made-up A", {F4[0]: 0.0, F4[1]: 0.0}))))
    assert S.main([str(p), "--md", str(md), "--json", str(js)]) == 0
    text = md.read_text()
    assert "THE ANSWERS ARE INVENTED" in text
    assert S.sha256(p.read_bytes()) in text
    assert all(S.sha256(f.read_bytes()) in text for f in S.ROW_FILES + (Path(S.__file__),))
    assert text.count("SHA-256:") == sum(l.startswith("## ") and "not available" not in l for l in text.splitlines())
    assert "106 of the 108" in text and "69 of the 108" in text and "25 centres have no second route and 13" in text
    assert json.loads(js.read_text())["label"] == "wall-bounded 1-D"
    p.write_text('{"format": "other"}')
    assert S.main([str(p)]) == 2


def test_the_first_edition_is_kept_byte_for_byte_and_still_loads():
    first = S.B1D / "edition1"
    for line in (first / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        assert S.sha256((first / name).read_bytes()) == digest
    old = S.load_rows((first / "rows.json", first / "rows_f7_f5t.json"))
    assert sum(r["scored"] for r in old.values()) == 119 and sum(r["scored"] for r in ROWS.values()) == 117
    assert list(old) == list(ROWS)
    assert all(old[k]["value_centre"] == ROWS[k]["value_centre"] for k in old)
