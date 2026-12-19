"""check_repo 'inputs': a validation log that reads another log or json is regenerated with, or after, that input
(reports/turbmom_ops/nightly_drift.md, P8: scorecard_unified went stale when unify_length.log was regenerated)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_repo as CR  # noqa: E402

HIST = {"c1": [], "c2": ["c1"], "c3": ["c2", "c1"]}          # c1 <- c2 <- c3


def anc(a, b):
    return a == b or a in HIST[b]


def test_input_changed_after_the_log_is_stale():
    last = {"validation/a.log": "c2", "validation/b.json": "c3"}.get
    bad = CR.stale_inputs([("validation/a.log", "validation/b.json")], last, anc, set())
    assert len(bad) == 1 and "after the log" in bad[0][2]


def test_log_regenerated_after_or_with_its_input_is_fine():
    for li, lb in (("c3", "c2"), ("c2", "c2")):
        last = {"validation/a.log": li, "validation/b.json": lb}.get
        assert CR.stale_inputs([("validation/a.log", "validation/b.json")], last, anc, set()) == []


def test_working_tree_edits():
    last = {"validation/a.log": "c3", "validation/b.json": "c3"}.get
    pair = [("validation/a.log", "validation/b.json")]
    assert CR.stale_inputs(pair, last, anc, {"validation/b.json"})[0][2] == "edited in the working tree"
    assert CR.stale_inputs(pair, last, anc, {"validation/b.json", "validation/a.log"}) == []


def test_shallow_history_is_not_judged():
    last = {"validation/a.log": "", "validation/b.json": "c3"}.get
    assert CR.stale_inputs([("validation/a.log", "validation/b.json")], last, anc, set()) == []


def test_scorecard_unified_reads_the_logs_it_compares_with():
    fs = set(CR.tracked())
    ins = CR.script_inputs("validation/turbmom_scorecard_unified.py", fs)
    for f in ("validation/turbmom_unify_length.json", "validation/turbmom_unify_engulf.log",
              "validation/turbmom_unify_engulf.json"):
        assert f in ins
    assert "validation/turbmom_scorecard_unified.log" not in ins


def test_docstring_and_printed_mentions_are_not_inputs(tmp_path, monkeypatch):
    (tmp_path / "validation").mkdir()
    (tmp_path / "validation" / "turbmom_x.py").write_text(
        '"""Reads nothing; see turbmom_y.log for context."""\nopen("validation/turbmom_z.json")\n'
        'print("source: validation/turbmom_w.log (lines 3-4)")\n')
    monkeypatch.setattr(CR, "ROOT", tmp_path)
    fs = {"validation/turbmom_y.log", "validation/turbmom_z.json", "validation/turbmom_w.log"}
    assert CR.script_inputs("validation/turbmom_x.py", fs) == ["validation/turbmom_z.json"]


def test_acknowledged_regeneration_for_that_input_content():
    last = {"validation/a.log": "c2", "validation/b.json": "c3"}.get
    pair = [("validation/a.log", "validation/b.json")]
    blob = {"validation/b.json": "f00dcafe1234"}.get
    assert CR.stale_inputs(pair, last, anc, set(), {("validation/a.log", "validation/b.json", "f00dcafe")}, blob) == []
    # an acknowledgement of other content (an older or newer input) does not cover this one
    assert CR.stale_inputs(pair, last, anc, set(), {("validation/a.log", "validation/b.json", "deadbeef")}, blob) != []
    # the acknowledgement covers a working-tree edit only if the edited content is the acknowledged one
    assert CR.stale_inputs(pair, last, anc, {"validation/b.json"}, {("validation/a.log", "validation/b.json", "f00dcafe")}, blob) == []
