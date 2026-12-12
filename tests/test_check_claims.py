"""tools/check_claims.py: the claims checker rejects what it must and accepts the committed files."""
import importlib.util
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("check_claims", ROOT / "tools" / "check_claims.py")
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)


def make(tmp):
    (tmp / "v").mkdir()
    (tmp / "v" / "a.py").write_text("print('ratio 1.25')\n")
    (tmp / "v" / "a.log").write_text("ratio 1.25\nresidual 0\nratio 1.50\n")
    (tmp / "p.lean").write_text("theorem one : 1 = 1 := by decide\n-- sorry in a comment is fine\n"
                                "theorem big : 2 = 2 := by native_decide\ntheorem two : 3 = 3 := rfl\n")
    return tmp


def ev(**kw):
    return dict({"log": "v/a.log", "match": r"ratio (?P<v>{NUM})"}, **kw)


def test_evidence_bounds(tmp_path):
    r = make(tmp_path)
    assert cc.check_evidence(ev(min=1.0, count=2), r) == ([], [1.25, 1.5])
    assert cc.check_evidence(ev(min=1.3), r)[0]                    # one match below the bound
    assert cc.check_evidence(ev(max=2.0, count=3), r)[0]           # wrong count
    assert cc.check_evidence(ev(), r)[0]                           # no bound given
    assert cc.check_evidence({"log": "v/a.log", "match": r"residual (?P<v>\S+)", "text": "0"}, r)[0] == []
    assert cc.check_evidence({"log": "v/a.log", "match": r"absent (?P<v>\S+)", "text": "0"}, r)[0]
    assert cc.check_evidence({"log": "v/none.log", "match": r"(?P<v>x)", "text": "x"}, r)[0]
    (r / "v" / "b.log").write_text("ratio 2\n")                    # a log without a script
    assert cc.check_evidence({"log": "v/b.log", "match": r"ratio (?P<v>{NUM})", "min": 0}, r)[0]


def test_kinds(tmp_path):
    r = make(tmp_path)
    ok = lambda c: cc.check_claim(dict({"statement": "s"}, **c), r)
    assert ok({"kind": "assumption"}) == ([], [], False)
    assert ok({"kind": "assumption", "evidence": [ev(min=1)]})[0]  # an assumption is never evidenced
    assert ok({"kind": "exact", "proof": "paper"}) == ([], [], False)
    assert ok({"kind": "exact", "proof": "numeric", "evidence": [ev(min=1)]}) == ([], [], False)
    assert ok({"kind": "exact", "proof": "symbolic", "evidence": [ev(min=1)]}) == ([], [], True)
    assert ok({"kind": "exact", "proof": "symbolic"})[0]
    assert ok({"kind": "observation"})[0]
    assert ok({"kind": "theorem"})[0]
    assert cc.check_claim({"kind": "exact", "proof": "paper"}, r)[0]  # no statement


def test_lean(tmp_path):
    r = make(tmp_path)
    assert cc.check_lean({"file": "p.lean", "theorem": "one"}, r) == []
    assert cc.check_lean({"file": "p.lean", "theorem": "two"}, r) == []
    assert cc.check_lean({"file": "p.lean", "theorem": "none"}, r)
    assert cc.check_lean({"file": "p.lean", "theorem": "big"}, r)                       # undeclared native_decide
    assert cc.check_lean({"file": "p.lean", "theorem": "big", "trust": "compiler"}, r) == []
    assert cc.check_lean({"file": "p.lean", "theorem": "one", "trust": "compiler"}, r)
    (r / "p.lean").write_text("theorem one : 1 = 2 := by sorry\n")
    assert cc.check_lean({"file": "p.lean", "theorem": "one"}, r)


def test_prediction(tmp_path):
    r = make(tmp_path)
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *a], cwd=r,
                                  capture_output=True, text=True, check=True).stdout.strip()
    g("init", "-q")
    (r / "note.md").write_text("frozen: ratio in 1.2-1.6\n")
    g("add", "note.md")
    g("commit", "-qm", "freeze")
    sha = g("rev-parse", "HEAD")
    g("add", "-A")
    g("commit", "-qm", "run")
    base = {"kind": "prediction", "statement": "s", "frozen_at": sha, "frozen_file": "note.md",
            "frozen_contains": "ratio in 1.2-1.6", "pass": {"min": 1.2, "max": 1.6}, "evidence": [ev(min=0)]}
    assert cc.check_claim(dict(base, outcome="pass"), r) == ([], [], True)
    assert cc.check_claim(dict(base, outcome="fail"), r)[0]                              # outcome contradicts the log
    assert cc.check_claim(dict(base, outcome="fail", **{"pass": {"max": 1.3}}), r)[0] == []
    assert cc.check_claim(dict(base, outcome="pass", frozen_contains="ratio in 1.0-2.0"), r)[0]  # text not frozen
    assert cc.check_claim(dict(base, outcome="pass", frozen_at="0" * 40), r)[0]
    assert cc.check_claim(dict(base, outcome="pass", frozen_file="v/a.log"), r)[0]       # file came after the freeze
    untested = {k: v for k, v in base.items() if k != "evidence"}
    assert cc.check_claim(dict(untested, outcome="untested"), r) == ([], [], False)
    assert cc.check_claim(dict(base, outcome="untested"), r)[0]


def test_committed_claims_pass():
    assert cc.main([]) == 0
