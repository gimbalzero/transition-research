"""The sealed comparison of the second code: what counts as agreement, and that the rows are refused without the launch
permission.  Nothing is solved and no record of a run is read."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_ke_rows as T  # noqa: E402
import b1d_ke_second_compare as C  # noqa: E402
from turbmom import b1d_ke_second_shear as second  # noqa: E402

nan, inf = float("nan"), float("inf")


@pytest.mark.parametrize("first, value, settled", [
    (nan, 1.0, True), (1.0, nan, True), (None, 1.0, True), (1.0, None, True), (inf, inf, True), (0.0, 0.0, True),
    (1.0, 1.0, False), (1.0, 1.0, None), (1.0, 1.0011, True), (True, True, True)])
def test_never_agreement(first, value, settled):
    assert C.verdict(first, value, settled)[0] is False


def test_agreement_is_finite_settled_and_within_a_tenth_of_a_percent():
    assert C.verdict(1.0, 1.0009, True)[0] is True and C.verdict(2.0, 1.999, True)[0] is True


def test_published_constants_on_a_frozen_case_need_the_sealed_tool(tmp_path, monkeypatch):
    for flow in ("plane_jet", "round_jet", "plane_wake", "mixing_r0", "mixing_r06"):
        assert second.SEALED is False
        with pytest.raises(ValueError, match="refused"):
            second.check_allowed(flow, dict(second.PUBLISHED))
        second.check_allowed(flow, second.altered())
    monkeypatch.setenv("B1D_SCORED_RUN", str(tmp_path / "none.json"))
    with pytest.raises(SystemExit, match="refused"):
        C.main(["--records", str(tmp_path), "--ledger", str(tmp_path / "l"), "--out", str(tmp_path / "out"),
                "--run-rows"])
    assert not (tmp_path / "out").exists() and second.SEALED is False


def test_a_row_is_compared_once_and_no_value_is_printed(tmp_path, monkeypatch, capsys):
    """an invented record of the off-row stand-in, and the second code replaced by an invented result."""
    rid, row = next(iter(T.free_rows(False).items()))
    s = dict(iteration_converged=True, grids=[400, 800], values=[7.25, 7.25], value_tight=7.25, tol=1e-8,
             tol_tight=1e-9, nut_max=1.0, ambient_sequence=[7.25, 7.25], domain_sequence=[7.25, 7.25],
             solver_status="turbulent")
    path = T.part_path(tmp_path, 0, "free")
    T.R.write(path, dict(format=T.FORMAT, model=T.MODEL, column=T.COLUMN, solver="free", trial=True,
                         provenance=dict(commit="invented", script="invented"),
                         rows={rid: dict(T.R.row_header(row), column=T.COLUMN,
                                         solves=dict(main=dict(starts=[dict(s, start=1), dict(s, start=2)])))}))
    import hashlib
    ledger = tmp_path / "ke_runs.jsonl"
    ledger.write_text(json.dumps(dict(event="written", rows=[rid],
                                      record_sha256=hashlib.sha256(path.read_bytes()).hexdigest())) + "\n")
    calls = []
    monkeypatch.setattr(C, "run_second", lambda flow: calls.append(flow) or (7.2501, True, dict(S=7.2501)))
    args = ["--records", str(path.parent), "--ledger", str(ledger), "--out", str(tmp_path / "out")]
    assert C.main(args) == 0 and C.main(args) == 0
    text = capsys.readouterr().out
    assert calls == ["mixing_r03"] and "agrees" in text and "not run again" in text and "7.25" not in text
    ledger.write_text(json.dumps(dict(event="written", rows=[rid], record_sha256="0" * 64)) + "\n")
    with pytest.raises(SystemExit, match="not the record"):
        C.main(args)


def test_node_counts_are_read_without_a_value(tmp_path, capsys):
    import b1d_ke_free_nodes as N
    paths = []
    for i, counts in enumerate((dict(non_positive_nodes=0, solves_with_non_positive_nodes=0),
                                dict(non_positive_nodes=0, solves_with_non_positive_nodes=2), {})):
        paths.append(tmp_path / f"free_{i}.json")
        paths[-1].write_text(json.dumps(dict(rows={f"row{i}": dict(value_centre=7.25, scaled_residual=counts)})))
    assert N.main([str(paths[0])]) == 0 and N.main([str(p) for p in paths]) == 1
    text = capsys.readouterr().out
    assert "solves refused for it 2 | none: no" in text and "no count in the record" in text and "7.25" not in text
    assert N.main([]) == 1


def test_the_coarse_grid_check_reads_this_columns_records_without_a_value(tmp_path, capsys):
    """tools/b1d_free_holes.py (copied unchanged from the session branch) on an invented record."""
    import b1d_free_holes as H
    rid = "free_shear.S.plane_jet"
    s = dict(grids=[400, 800], values=[7.25, 7.25], value_tight=7.25)
    rec = dict(model="ke", rows={rid: dict(solves=dict(main=dict(starts=[s, s])),
                                           finer_grids=dict(main=[dict(grids=[400, 800, 1600, 3200], labels=[])]))})
    path = tmp_path / "free_000.json"
    path.write_text(json.dumps(rec))
    H.main([str(path)])
    text = capsys.readouterr().out
    assert f"ke {rid} | a yes | b yes | finest below 3200 no | stands" in text and "7.25" not in text


def test_the_fallback_replay_is_refused_on_rows_without_permission(tmp_path, monkeypatch):
    import b1d_ke_second_fallback as F
    assert F.load().USED == [] and "if it > 0 and moved" not in F.SOURCE.read_text().replace(F.GOES, "")
    monkeypatch.setenv("B1D_SCORED_RUN", str(tmp_path / "none.json"))
    with pytest.raises(SystemExit, match="refused"):
        F.main(["--sealed", str(tmp_path), "--run-rows"])
