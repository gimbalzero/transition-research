"""tools/check_claims.py: the claims checker rejects what it must and accepts the committed files."""
import importlib.util
import os
import shutil
import subprocess
from pathlib import Path

import pytest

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
    assert cc.check_evidence(ev(min=-1e308), r)[0]                 # a vacuous bound
    assert cc.check_evidence(ev(min=float("-inf")), r)[0]
    assert cc.check_evidence({"log": "v/a.log", "match": r"(?P<v>\d)", "min": 0}, r)[0]   # no literal anchor
    assert cc.check_evidence(ev(min=1.0), r, text_only=True)[0]    # symbolic evidence is an exact text
    assert cc.check_evidence({"log": "v/a.log", "match": r"residual (?P<v>\S+)", "text": "0"}, r, text_only=True)[0] == []
    assert cc.check_evidence({"log": "v/a.log", "match": r"absent (?P<v>\S+)", "text": "0"}, r)[0]
    assert cc.check_evidence({"log": "v/none.log", "match": r"ratio is (?P<v>x)", "text": "x"}, r)[0]
    assert cc.check_evidence({"log": "v/a.log", "match": r"(?:ratio)?(?P<v>0)", "text": "0"}, r)[0]   # optional anchor
    assert cc.check_evidence({"log": "v/a.log", "match": r"ratio|(?P<v>0)", "text": "0"}, r)[0]      # alternation
    assert cc.check_evidence({"log": str(r / "v" / "a.log"), "match": r"ratio (?P<v>{NUM})", "min": 0}, r)[0]  # absolute
    assert cc.check_evidence({"log": "v/../v/a.log", "match": r"ratio (?P<v>{NUM})", "min": 0}, r)[0]
    assert cc.check_evidence({"log": "v/a.log", "match": r"ratio (?P<v>\S+)", "text": "1.25"}, r, text_only=True)[0]
    (r / "v" / "b.log").write_text("ratio 2\n")                    # a log without a script
    assert cc.check_evidence({"log": "v/b.log", "match": r"ratio (?P<v>{NUM})", "min": 0}, r)[0]
    (r / "v" / "b.py").write_text("")                              # an empty script does not count
    assert cc.check_evidence({"log": "v/b.log", "match": r"ratio (?P<v>{NUM})", "min": 0}, r)[0]
    (r / "v" / "a.log").write_text("ratio inf\n")
    assert cc.check_evidence({"log": "v/a.log", "match": r"ratio (?P<v>\S+)", "min": 0}, r)[0]


def test_kinds(tmp_path):
    r = make(tmp_path)
    kinds = {"A": "assumption", "E": "exact"}
    ok = lambda c: cc.check_claim(dict({"statement": "s"}, **c), r, kinds)
    res = {"log": "v/a.log", "match": r"residual (?P<v>\S+)", "text": "0"}
    assert ok({"kind": "assumption"}) == ([], False)
    assert ok({"kind": "assumption", "evidence": [ev(min=1)]})[0]  # an assumption is never evidenced
    assert ok({"kind": "exact", "proof": "paper"}) == ([], False)
    assert ok({"kind": "exact", "proof": "numeric", "evidence": [ev(min=1)]}) == ([], False)
    assert ok({"kind": "exact", "proof": "symbolic", "evidence": [res]}) == ([], True)
    assert ok({"kind": "exact", "proof": "symbolic", "evidence": [ev(min=1)]})[0]   # a number in a band is not symbolic
    assert ok({"kind": "exact", "proof": "symbolic"})[0]
    assert ok({"kind": "exact", "proof": "paper", "under": ["A"]})[0]               # rests on an assumption: conditional
    assert ok({"kind": "conditional", "proof": "paper", "under": ["A"]}) == ([], False)
    assert ok({"kind": "conditional", "proof": "paper"})[0]
    assert ok({"kind": "conditional", "proof": "paper", "under": ["E"]})[0]         # `under` must name assumptions
    assert ok({"kind": "observation", "evidence": [ev(min=1)]})[0]                  # no data named
    assert ok({"kind": "observation", "evidence": [ev(min=1)], "data": ["v"]})[0]   # not under data/
    (r / "data" / "x").mkdir(parents=True)
    assert ok({"kind": "observation", "evidence": [ev(min=1)], "data": ["data/x"]}) == ([], True)
    assert ok({"kind": "theorem"})[0]
    assert cc.check_claim({"kind": "exact", "proof": "paper"}, r)[0]                # no statement


def test_lean_text(tmp_path):
    r = make(tmp_path)
    (r / "p.lean").write_text("namespace N\ntheorem one : 1 = 1 := rfl\ntheorem one' : 2 = 2 := rfl\nend N\n")
    assert cc.check_lean_text({"file": "p.lean", "theorem": "N.one"}, r) == []
    assert cc.check_lean_text({"file": "p.lean", "theorem": "N.on"}, r)
    assert cc.check_lean_text({"file": "p.lean", "theorem": "N.two"}, r)
    assert cc.check_lean_text({"file": "q.lean", "theorem": "N.one"}, r)
    assert cc.check_lean_text({"file": "p.lean", "theorem": "N.one", "trust": "me"}, r)


LEAN = shutil.which("lean") or shutil.which("lean", path=os.path.expanduser("~/.elan/bin"))


@pytest.mark.skipif(not LEAN, reason="Lean is not installed (the CI lean job runs the real files)")
def test_lean_axioms_come_from_lean(tmp_path):
    """The judge's adversarial files: text scans miss these; Lean's own axiom report does not."""
    r = make(tmp_path)
    (r / "p.lean").write_text(
        'def s := "/-"\naxiom bad : False\n-- -/\n'
        "theorem hidden : 1 = 2 := bad.elim\n"
        "theorem helper : (10 : Nat) < 20 := by native_decide\n"
        "theorem via_helper : (10 : Nat) < 20 := helper\n"
        "theorem native : (10 : Nat) < 20 := by decide +native\n"
        "theorem clean : 1 = 1 := rfl\n"
        "theorem gap : 1 = 1 := by sorry\n")
    run = lambda th, **kw: cc.check_lean_compiled([("c", dict({"file": "p.lean", "theorem": th}, **kw))], r, LEAN)
    assert run("gap")                                   # the file has a sorry: nothing in it is accepted
    (r / "p.lean").write_text((r / "p.lean").read_text().replace("theorem gap : 1 = 1 := by sorry\n", ""))
    assert run("clean") == []
    assert run("hidden")                                # depends on the axiom `bad`
    assert run("via_helper") and run("native")          # compiler trust, undeclared
    assert run("via_helper", trust="compiler") == []
    assert run("clean", trust="compiler")
    assert run("absent")


def test_prediction(tmp_path):
    r = make(tmp_path)
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *a], cwd=r,
                                  capture_output=True, text=True, check=True).stdout.strip()
    g("init", "-q")
    (r / "note.md").write_text("frozen prediction: ratio in 1.2-1.6\n")
    g("add", "note.md", "v/a.py")
    g("commit", "-qm", "freeze")
    sha = g("rev-parse", "HEAD")
    g("add", "-A")
    g("commit", "-qm", "run")
    base = {"kind": "prediction", "statement": "s", "frozen_at": sha, "frozen_file": "note.md",
            "frozen_contains": "prediction: ratio in 1.2-1.6", "pass": {"min": 1.2, "max": 1.6}, "evidence": [ev(min=0)]}
    assert cc.check_claim(dict(base, outcome="pass"), r) == ([], True)
    assert cc.check_claim(dict(base, outcome="fail"), r)[0]                              # outcome contradicts the log
    assert cc.check_claim(dict(base, outcome="fail", **{"pass": {"max": 1.2}}), r)[0] == []
    assert cc.check_claim(dict(base, outcome="fail", **{"pass": {"max": 1.3}}), r)[0]    # the bound 1.3 was never frozen
    assert cc.check_claim(dict(base, outcome="pass", **{"pass": {"min": 0.2, "max": 1.6}}), r)[0]  # 0.2 only inside 1.2
    assert cc.check_claim(dict(base, outcome="fail", **{"pass": {"min": 1.6, "max": 1.2}}), r)[0]  # inverted band
    assert cc.check_claim(dict(base, outcome="pass", **{"pass": {"min": -1e300}}), r)[0]  # a vacuous band
    assert cc.check_claim(dict(base, outcome="pass", frozen_contains="prediction: ratio in 1.0-2.0"), r)[0]
    assert cc.check_claim(dict(base, outcome="pass", frozen_contains="ratio"), r)[0]     # too short, no number
    assert cc.check_claim(dict(base, outcome="pass", frozen_at="0" * 40), r)[0]
    assert cc.check_claim(dict(base, outcome="pass", frozen_file="v/a.log"), r)[0]       # file came after the freeze
    assert cc.check_claim(dict(base, outcome="pass", frozen_at=g("rev-parse", "HEAD")), r)[0]  # log not after freeze
    untested = {k: v for k, v in base.items() if k != "evidence"}
    assert cc.check_claim(dict(untested, outcome="untested"), r) == ([], False)
    assert cc.check_claim(dict(base, outcome="untested"), r)[0]
    shallow = tmp_path / "shallow"
    subprocess.run(["git", "clone", "-q", "--depth", "1", r.as_uri(), str(shallow)], check=True, capture_output=True)
    assert cc.check_claim(dict(base, outcome="pass"), shallow)[0]                        # a shallow clone fails closed


ADV = ROOT / "reports" / "turbmom_ops" / "judge" / "scripts" / "claims_layer" / "adv2_lean"


@pytest.mark.parametrize("name,theorem", [("exit", "one_eq_two"), ("guard", "one_eq_two"), ("hijack", "one_eq_two"),
                                          ("skip", "uses"), ("impl", None), ("decoy", None)])
def test_judge_adversarial_lean_files_are_refused(tmp_path, name, theorem):
    """Report 2's files (fake axiom report, swallowed output, redefined command, kernel bypass, stub, decoy name)."""
    src = (ADV / f"{name}.lean").read_text()
    (tmp_path / "p.lean").write_text(src)
    import re
    names = [theorem] if theorem else ["Nat.add_comm", "X.foo"] if name == "decoy" else re.findall(r"theorem\s+([\w.']+)", src)
    assert names
    for th in names:
        sp = {"file": "p.lean", "theorem": th}
        errs = cc.check_lean_text(sp, tmp_path)
        if not errs and LEAN:
            errs = cc.check_lean_compiled([("c", sp)], tmp_path, LEAN)
        assert errs or not LEAN, (name, th)
        for trust in ("compiler",):
            assert cc.check_lean_text(dict(sp, trust=trust), tmp_path) or (
                LEAN and cc.check_lean_compiled([("c", dict(sp, trust=trust))], tmp_path, LEAN)) or not LEAN


@pytest.mark.skipif(not LEAN, reason="Lean is not installed")
def test_lean_name_must_be_the_files_own_theorem(tmp_path):
    (tmp_path / "p.lean").write_text("namespace X\ndef foo : Nat := 1\n-- theorem foo\n-- theorem add_comm\n"
                                     "theorem ok : 1 = 1 := rfl\nend X\n")
    run = lambda th: cc.check_lean_compiled([("c", {"file": "p.lean", "theorem": th})], tmp_path, LEAN)
    assert run("X.ok") == []
    assert run("X.foo")                                  # a def, not a theorem
    assert run("Nat.add_comm")                           # a core theorem, not this file's


ADV3 = ROOT / "reports" / "turbmom_ops" / "judge" / "scripts" / "claims_layer" / "adv3"


@pytest.mark.parametrize("name,theorem", [("c", "X.one_eq_two"), ("d", "X.big"), ("e", None)])
def test_judge_report3_lean_files_are_refused(tmp_path, name, theorem):
    """Comment after import with by_elab (c), a string that imitates the axiom report (d), set_option via a comment (e)."""
    import re
    src = (ADV3 / f"{name}.lean").read_text()
    (tmp_path / "p.lean").write_text(src)
    names = [theorem] if theorem else re.findall(r"theorem\s+([\w.']+)", src)
    assert names
    for th in names + [n.split(".")[-1] for n in names]:
        sp = {"file": "p.lean", "theorem": th}
        errs = cc.check_lean_text(sp, tmp_path)
        if not errs and LEAN:
            errs = cc.check_lean_compiled([("c", sp)], tmp_path, LEAN)
        assert errs or not LEAN, (name, th)


def test_anchor_and_path_gaps_from_report3(tmp_path):
    r = make(tmp_path)
    for rx in (r"w?x?y?z?(?P<v>0)", r"(?!wxyz)(?P<v>0)", r"(?<!wxyz)(?P<v>0)", r"ratio*(?P<v>0)"):
        assert cc.check_evidence({"log": "v/a.log", "match": rx, "text": "0"}, r)[0], rx
    (r / "data" / "x").mkdir(parents=True)
    ok = lambda d: cc.check_claim({"statement": "s", "kind": "observation", "evidence": [ev(min=1)], "data": [d]}, r)[0]
    assert ok("data/x") == []
    assert ok("data/..") and ok("data/.") and ok("data/../v")


def test_coverage(tmp_path):
    r = make(tmp_path)
    (r / "src.md").write_text("x")
    import json
    f = r / "X.json"
    d = {"id": "X", "source": "src.md", "claims": [{"id": "X.1", "kind": "assumption", "statement": "s"}]}
    put = lambda **kw: f.write_text(json.dumps(dict(d, **kw)))
    put()
    assert cc.check_file(f, r)[0]                                                        # coverage is required
    put(coverage={"status": "full"})
    assert cc.check_file(f, r)[0]                                                        # full needs a judge report
    put(coverage={"status": "partial"})
    assert cc.check_file(f, r)[0]
    put(coverage={"status": "partial", "missing": "the proof of step 3"})
    assert cc.check_file(f, r)[0] == []
    (r / "reports" / "turbmom_ops" / "judge").mkdir(parents=True)
    j = r / "reports" / "turbmom_ops" / "judge" / "X.md"
    j.write_text("VERDICT: NOT UPHELD")
    put(coverage={"status": "full", "judge": "src.md"})
    assert cc.check_file(f, r)[0]                                                        # not a judge report
    put(coverage={"status": "full", "judge": "reports/turbmom_ops/judge/X.md"})
    assert cc.check_file(f, r)[0]                                                        # the report does not say so
    j.write_text("the marker CLAIMS COVERAGE: FULL X is only mentioned here")
    assert cc.check_file(f, r)[0]                                                        # a mention is not the line
    j.write_text("VERDICT: UPHELD\nCLAIMS COVERAGE: FULL X\n")
    assert cc.check_file(f, r)[0] == []
    (j.parent / "scripts").mkdir()
    (j.parent / "scripts" / "X.md").write_text("CLAIMS COVERAGE: FULL X\n")
    put(coverage={"status": "full", "judge": "reports/turbmom_ops/judge/scripts/X.md"})
    assert cc.check_file(f, r)[0]                                                        # not directly in judge/


def test_committed_claims_pass():
    assert cc.main([]) == 0


def test_bound_trailing_zeros():
    import re
    pat = lambda x: re.compile(rf"(?<![\d.]){cc.bound_re(x)}(?![\d]|\.\d)")
    assert pat(0.243).search("[0.2430, 0.2565]") and pat(0.282).search("[0.2176, 0.2820]")
    assert not pat(0.243).search("0.2431") and not pat(1.2).search("1.25") and not pat(0.2).search("1.2")
    assert pat(2).search("band 2 to 3") and not pat(2).search("20")
