"""The ledger of everything we tried: a failure without a reason, a missing entry and a stale page are caught."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import tried  # noqa: E402


def row(**more):
    return {"id": "1", "date": "2026-12-01", "who": "A", "version": "1", "topic": "t", "idea": "i", "tested": "x", "outcome": "failed", "cause": "this form only", "why": "shown: y",
            "happened": "h", "taught": "", "open": "o", "reopen": "", "judged": "no", "proof": "", "reason_checked": "not yet", "sources": ["D1"]} | more


def test_a_whole_line_passes_and_a_missing_entry_is_named():
    assert tried.faults([row()], {"D1"}) == []
    assert tried.faults([row()], {"D1", "R7"}) == ["not in the ledger: R7"]
    folder = "reports/turbmom_ops/push/new/"
    assert tried.faults([row()], {folder}) == [f"not in the ledger: {folder}"] and tried.faults([row(sources=[folder + "page.md"])], {folder}) == []


def test_a_failure_must_say_why_and_what_stays_open():
    assert "does not say why" in tried.faults([row(why="")], set())[0]
    assert "does not say why" in tried.faults([row(cause="none")], set())[0]
    assert "'open' is empty" in tried.faults([row(open=" ")], set())[0]
    for more in ({"why": "guess: y", "proof": "R1"}, {"why": "shown: y"}):                # closing an idea needs both
        assert "closes an idea" in tried.faults([row(cause="claim contradicted") | more], set())[0]
    closed = row(cause="claim contradicted", proof="R1")
    assert tried.faults([closed], set()) == [] and tried.state(closed) == "CLOSED" and tried.state(row()) == "open to a second look"
    assert "not one of" in tried.faults([row(outcome="dead")], set())[0]
    assert "used twice" in tried.faults([row(), row()], set())[0]


def test_never_tested_must_say_why():
    assert "never tested needs one of these causes" in tried.faults([row(outcome="not tested", cause="none")], set())[0]
    assert "never tested needs one of these causes" in tried.faults([row(cause="passed over")], set())[0]
    assert "does not say by what" in tried.faults([row(outcome="not tested", cause="blocked", why="")], set())[0]
    assert tried.faults([row(outcome="not tested", cause="passed over", why="")], set()) == []


def test_a_line_is_put_in_numbered_and_checked():
    new = {k: v for k, v in row(who="Ada B").items() if k not in ("id", "date", "reason_checked")}
    rows, number, bad = tried.add([row()], new, today="2026-12-31")
    assert (number, bad, len(rows)) == ("Ada-1231-1", [], 2) and tried.add(rows, new, today="2026-12-31")[1] == "Ada-1231-2"
    rows, _, bad = tried.add(rows, {"outcome": "no decision", "cause": "test too weak"}, change=number)
    assert not bad and rows[1]["outcome"] == "no decision" and rows[0]["outcome"] == "failed"
    for wrong, said in (({"topic": "new"}, "is new"), ({"why": "it broke"}, "starts with"), ({"sources": []}, "'sources' is empty"), ({"mood": "x"}, "no such field"), ({"outcome": "held"}, "cause is 'none'")):
        assert any(said in b for b in tried.add([row()], new | wrong)[2])
    assert tried.add([row()], new, change="9")[2] == ["no line 9"]


def test_words_that_mean_the_same_are_found_and_the_idea_counts_most():
    far, close = row(idea="x", tested="how eddies forget"), row(idea="swirls forget near a wall")
    assert tried.near(["memory", "wall"], close) > tried.near(["memory"], far) > 0 == tried.near(["jet"], far)


def test_an_answer_key_is_never_a_source():
    assert "answer key" in tried.faults([row(sources=["x/controls/one.md"])], set())[0]


def test_the_page_counts_ideas_only():
    made = tried.pages([row(topic="A b"), row(id="2", outcome="no idea", idea="")], [{"fact": "f|g", "basis": "textbook", "limits": "", "source": "s"}])
    assert set(made) == {"README.md", "topics/a-b.md"} and "1 ideas" in made["README.md"] and "f\\|g" in made["README.md"] and "not yet" in made["topics/a-b.md"]
