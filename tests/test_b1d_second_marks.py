"""The start mark of the second code in the 1-D sweep logs, on made-up results (b1d/second_code_starts.md)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "validation"), str(ROOT / "src")]

import turbmom_b1d_sweep_common as S  # noqa: E402


def test_starts_that_agree_are_not_named():
    assert S.start_mark(dict(Cf=1.0, start_mult=10.0, other_states=[])) == ""


def test_a_start_that_settles_elsewhere_is_printed():
    res = dict(Cf=1.0, start_mult=10.0, other_states=[(0.1, dict(Cf=1.5, H=2.0))])
    assert S.start_mark(res) == "@10[also@0.1,Cf=1.5,H=2]"
    assert S.start_mark(res, "Cf") == "@10[also@0.1,Cf=1.5]"
    assert " " not in S.start_mark(res)


def test_one_settled_start_is_not_named_and_no_line_claims_agreement(capsys, monkeypatch):
    assert S.start_mark(dict(Cf=1.0, start_mult=0.1, other_states=[])) == ""        # only one start settled
    assert S.start_mark(dict(Cf=1.0)) == ""                                         # the first start was taken
    monkeypatch.setattr(S, "job", lambda *a: ([], dict(PASS=1)))
    S.main("made up", ["pipe"], indices=range(1))
    head, last = capsys.readouterr().out.splitlines()
    assert re.fullmatch(r"solves passed \d+, failed \d+, second code not settled \d+", last)
    assert "second_code_starts.md" in head and re.fullmatch(r".*\[solver [^\]]*\]\s*", head)
