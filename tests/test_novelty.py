"""The novelty register tool: schema rules and the unconfirmed flag."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import novelty  # noqa: E402

REPORT = "reports/turbmom_ops/prior_art_reports/stability.md"


def entry(**kw):
    e = {"item": "X1", "kind": "idea", "title": "a test idea", "stage": "before", "date": "2026-12-12",
         "commit": "abcdef1", "rating": "N1", "confidence": "medium", "depth": "shallow", "read_in_full": 1,
         "nearest": "Someone 1990", "difference": "none", "report": REPORT, "second_check": None}
    e.update(kw)
    return e


def run(monkeypatch, tmp_path, entries):
    p = tmp_path / "novelty.json"
    p.write_text(json.dumps({"entries": entries}))
    monkeypatch.setattr(novelty, "SPEC", p)
    return novelty.load()


def test_committed_register_is_valid_and_current():
    spec, errs = novelty.load()
    assert errs == []
    assert novelty.OUT.read_text() == novelty.render(spec)


def test_good_entry(monkeypatch, tmp_path):
    spec, errs = run(monkeypatch, tmp_path, [entry()])
    assert errs == []
    assert "**N1**" in novelty.render(spec)


def test_n3_needs_a_real_search(monkeypatch, tmp_path):
    _, errs = run(monkeypatch, tmp_path, [entry(rating="N3", depth="shallow", read_in_full=5)])
    assert errs
    _, errs = run(monkeypatch, tmp_path, [entry(rating="N3", depth="standard", read_in_full=2)])
    assert errs
    _, errs = run(monkeypatch, tmp_path, [entry(rating="N3", depth="standard", read_in_full=3)])
    assert errs == []


def test_n3_after_is_unconfirmed_until_second_check(monkeypatch, tmp_path):
    e = entry(rating="N3", depth="deep", read_in_full=6, stage="after")
    spec, errs = run(monkeypatch, tmp_path, [e])
    assert errs == [] and novelty.status(spec["entries"][0]) == "UNCONFIRMED"
    spec, errs = run(monkeypatch, tmp_path, [dict(e, second_check=REPORT)])
    assert errs == [] and novelty.status(spec["entries"][0]) == ""


def test_bad_fields_are_refused(monkeypatch, tmp_path):
    for bad in (dict(rating="N5"), dict(stage="during"), dict(report="README.md"),
                dict(report="reports/turbmom_ops/prior_art_reports/../novelty.md"), dict(nearest="a | b"),
                dict(second_check="no/such/file.md"), dict(depth="thorough")):
        _, errs = run(monkeypatch, tmp_path, [entry(**bad)])
        assert errs, bad
    e = entry()
    del e["difference"]
    _, errs = run(monkeypatch, tmp_path, [e])
    assert errs


def test_latest_entry_wins(monkeypatch, tmp_path):
    spec, errs = run(monkeypatch, tmp_path, [entry(), entry(stage="after", rating="N0")])
    assert errs == []
    cur = novelty.latest(spec["entries"])
    assert cur["X1"]["rating"] == "N0"
