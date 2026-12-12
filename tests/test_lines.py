"""The line scoreboard (tools/lines.py): turnover rules and the rule that only verified logs score."""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import lines  # noqa: E402

SPEC = json.loads(lines.SPEC.read_text())


def test_committed_registry_is_valid_and_scoreboard_is_current():
    assert lines.validate(SPEC) == []
    assert lines.OUT.read_text() == lines.render(SPEC)


def test_streak_counts_negatives_back_from_the_latest_attempt():
    a = [{"id": "a", "verdict": "negative", "judged": True}, {"id": "b", "verdict": "positive", "judged": True},
         {"id": "c", "verdict": "negative", "judged": True}, {"id": "d", "verdict": "negative", "judged": False}]
    assert lines.streak(a) == 2
    assert lines.streak([]) == 0


def test_three_negatives_in_a_row_require_a_change_and_tenure_protects_a_young_line():
    spec = copy.deepcopy(SPEC)
    ln = next(x for x in spec["lines"] if x["id"] == "stability")
    ln["status"] = "active"
    ln["attempts"] = [{"id": f"D{i}", "verdict": "negative", "judged": True} for i in range(3)]
    # the young line is set up here, so the test does not depend on the live standing of any line
    young = next(x for x in spec["lines"] if x["id"] == "wildcard")
    young["status"], young["attempts"] = "active", []
    act = "\n".join(lines.actions(spec))
    assert "`stability`: 3 negatives in a row" in act
    assert "`wildcard`: 0 of 3 attempts used; cannot be displaced yet." in act


def test_more_active_lines_than_slots_or_a_per_flow_switch_is_rejected():
    spec = copy.deepcopy(SPEC)
    spec["slots"] = 1
    for ln in spec["lines"][:2]:  # two active lines set up here, independent of the live standing
        ln["status"] = "active"
    assert any("active lines for 1 slots" in e for e in lines.validate(spec))
    spec = copy.deepcopy(SPEC)
    spec["lines"][0]["switches"] = 1
    assert any("per-flow switches" in e for e in lines.validate(spec))


def test_a_line_without_a_verified_rule_shows_no_score():
    text = lines.render(SPEC, results=[])
    row = next(r for r in text.splitlines() if r.startswith("| `incumbent`"))
    assert "no verified rule" in row and "%" not in row
