"""Synthetic cases for the frozen K2d decision (validation/turbmom_d81_k2d.py; D81 §10.6-§10.6.1)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "validation"))
import turbmom_d81_k2d as D  # noqa: E402


def j(x, se=0.15, bad="", m=6):
    return dict(x=x, se=se, bad=bad, m_peak=m)


def test_pass():
    assert D.seed_outcome([j(-2.66), j(-1.80), j(-1.40)])[0] == "PASS"


def test_slow_convergence_widens_error():
    o, _, det = D.seed_outcome([j(-2.66), j(-1.80), j(-1.186)])
    assert o == "NO VERDICT" and "band edge" in det


def test_non_convergence():
    assert "time convergence not shown" in D.seed_outcome([j(-2.66), j(-1.80), j(-2.6)])[2]


def test_fail():
    assert D.seed_outcome([j(-5.0), j(-4.6), j(-4.4)])[:2] == ("FAIL", "below")


def test_bad_job():
    assert D.seed_outcome([j(-2.0), j(-1.8, bad="x"), j(-1.6)])[0] == "NO VERDICT"


def test_state_change():
    assert "STATE CHANGE" in D.seed_outcome([j(-2.66, m=7), j(-1.80), j(-1.40)])[2]


def test_rows():
    P, F, N = ("PASS", "inside", ""), ("FAIL", "below", ""), ("NO VERDICT", "inside", "")
    assert D.row_outcome({"a": P, "b": P}) == "PASS"
    assert D.row_outcome({"a": F, "b": F}) == "FAIL"
    assert "SPLIT" in D.row_outcome({"a": P, "b": F})
    assert D.row_outcome({"a": P, "b": N}) == "NO VERDICT"


def test_pass_text():
    J = {"a": [j(0), j(0), j(0, m=6)], "b": [j(0), j(0), j(0, m=7)]}
    assert "two roll states" in D.pass_text(J)
    J["b"][2]["m_peak"] = 6
    assert "one roll state" in D.pass_text(J)
