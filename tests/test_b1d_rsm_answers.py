"""tools/b1d_rsm_answers.py on the trial stand-ins with made-up records: nothing is solved, no row is read."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rsm_answers as A  # noqa: E402
import b1d_rsm_rows as T  # noqa: E402
import b1d_score as S  # noqa: E402


def start(i, value, **change):
    s = dict(start=i, iteration_converged=True, tol=1e-7, tol_tight=1e-8, grids=[200, 400], values=[value, value],
             value_tight=value, nut_max=50.0)
    s.update(change)
    return s


def made_up(tmp_path, per_row=None, sources=None, leave_out=None):
    """one record per trial case, every row turbulent with its stand-in centre unless `per_row` says otherwise."""
    rows = T.the_rows(False)
    for n, (case, group) in enumerate(T.cases(rows)):
        if n == leave_out:
            continue
        recs = {}
        for row in group:
            v = row["value_centre"]
            rec = dict(solves=dict(main=dict(starts=[start(1, v), start(2, v)])), newton_correction=dict(main=1e-10),
                       newton_shift=dict(main=0.0), failed_checks=[], shear_ratio=[30.0, 30.0], failed_solves=[])
            rec.update((per_row or {}).get(row["row_id"], {}))
            recs[row["row_id"]] = rec
        prov = dict(commit="c" * 40, script=T.OWN_TOOL, source_sha256=dict(a=(sources or {}).get(n, "1")), tool_sha256={})
        T.R.write(T.part_path(tmp_path, n), dict(format=T.FORMAT, model=T.MODEL, column=T.COLUMN, trial=True,
                                                 provenance=prov, rows=recs, run={}))
    return tmp_path


def test_the_answers_pass_the_scorer_and_carry_its_words(tmp_path):
    doc, text = A.build(made_up(tmp_path), True)
    assert len(doc["answers"]) == 8 and {a["status"] for a in doc["answers"]} == {"turbulent"}
    assert all(not a["single_code"] and a["second_code"]["max_rel_difference"] <= 1e-3 for a in doc["answers"])
    assert "cannot run" in text and A.BELOW not in text


def test_laminar_unconverged_and_the_shear_name(tmp_path):
    rows = T.the_rows(False)
    couette, channel, pipe = (next(i for i, r in rows.items() if r["flow"] == f) for f in ("couette", "channel", "pipe"))
    v = {i: rows[i]["value_centre"] for i in (couette, channel, pipe)}
    bad = dict(start=1, iteration_converged=False, grid=25600, attempts=["25600 intervals: did not converge"])
    failed = [dict(start=1, grid=25600, stage="grid", k_max=1e-9, ratio_k_omega=0.1, ratio_shear=0.01,
                   from_laminar=dict(lambda_=1e-4), last_residual=2.0)]
    per_row = {couette: dict(solves=dict(main=dict(starts=[start(1, v[couette], nut_max=0.5),
                                                           start(2, v[couette], nut_max=0.5)]))),
               channel: dict(shear_ratio=[0.4, 0.4]),
               pipe: dict(solves=dict(main=dict(starts=[bad, dict(bad, start=2)])), failed_solves=failed)}
    doc, text = A.build(made_up(tmp_path, per_row), True)
    got = {a["row_id"]: a["status"] for a in doc["answers"]}
    assert (got[couette], got[channel], got[pipe]) == ("laminar", "turbulent", "unconverged")
    assert A.BELOW in text and "failed solve: start 1, 25600 intervals" in text and "from laminar" in text


def test_a_held_row_has_no_answer(tmp_path):
    rows = T.the_rows(False)
    rid = next(iter(rows))
    doc, text = A.build(made_up(tmp_path, {rid: dict(newton_correction=dict(main=1e-3))}), True)
    assert rid not in {a["row_id"] for a in doc["answers"]} and "HELD" in text


def test_a_low_shear_row_gets_its_distance_from_laminar(tmp_path):
    rows = T.the_rows(False)
    channel = next(i for i, r in rows.items() if r["flow"] == "channel")
    doc, text = A.build(made_up(tmp_path, {channel: dict(shear_ratio=[0.4, 0.4])}), True)
    assert A.NOT_TRANSPORT in text and "from laminar friction, start 1" in text and "start 2" in text


def test_a_held_row_comes_back_only_as_the_shift_allows(tmp_path):
    rows = T.the_rows(False)
    rid = next(iter(rows))
    for shift, right, wrong, status in ((0.01, "accept", "unconverged", "turbulent"),
                                        (0.5, "unconverged", "accept", "unconverged")):
        out = made_up(tmp_path / right, {rid: dict(newton_correction=dict(main=1e-3), newton_shift=dict(main=shift))})
        held = A.blind(out, True)["held"]
        assert [h["row_id"] for h in held] == [rid]
        assert set(held[0]) == {"row_id", "record_sha256", "correction", "shift_in_step2_limits"}
        ruling = dict(row_id=rid, record_sha256=held[0]["record_sha256"], ruling=right, report="made up")
        doc, text = A.build(out, True, dict(rulings=[ruling]))
        assert {a["row_id"]: a["status"] for a in doc["answers"]}[rid] == status and "held, ruled" in text
        for bad, why in ((dict(ruling, ruling=wrong), "recorded shift"),
                         (dict(ruling, record_sha256="0" * 64), "another record")):
            with pytest.raises(A.Refused, match=why):
                A.build(out, True, dict(rulings=[bad]))


def test_nothing_is_read_until_every_part_is_in(tmp_path):
    with pytest.raises(A.Refused, match="until every part is in"):
        A.build(made_up(tmp_path, leave_out=2), True)


def test_parts_from_different_sources_are_refused(tmp_path):
    with pytest.raises(A.Refused, match="identical sources"):
        A.build(made_up(tmp_path, sources={3: "2"}), True)


def test_a_trial_record_is_not_a_row_record(tmp_path):
    with pytest.raises(A.Refused, match="not a row record"):
        A.build(made_up(tmp_path), False)


def test_the_two_code_differences_cover_the_six_flows():
    diffs = A.two_code()
    assert set(diffs) == set(T.flows()) and all(0 < d <= 1e-3 for d in diffs.values())
    assert all(v["laminar"]["result"] == v["manufactured"]["result"] == "pass" for v in A.section8().values())


def test_the_scorer_still_calls_an_eddy_viscosity_answer_by_its_own_measure():
    """the k/(omega nu) measure belongs to the stress model's records; the scorer's rule on nut_max is unchanged."""
    row = dict(T.the_rows(False)["trial0.channel.Ub_plus"])
    for nut, want in ((0.99, "laminar"), (1.01, "turbulent")):
        S.start_state(dict(start(1, row["value_centre"], nut_max=nut), status=want), row, None, "x")
