"""Registry check (tools/constants.py) against the judge's counter-examples of 2026-12-16
(reports/turbmom_ops/judge/error_size_and_registry_audit.md, required fixes 1-4)."""
import copy
import importlib
import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("constants_tool", ROOT / "tools" / "constants.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
SG = "src/turbmom/sigma.py"


def reg():
    return json.loads((C.DIR / "principle.json").read_text())


@pytest.fixture
def edit():
    """Check a scratch edit of a source file (never written to disk)."""
    def do(path, old, new, count=1):
        text = (ROOT / path).read_text()
        assert old in text
        C.OVERRIDE[path] = text.replace(old, new, count)
        C._SRC_CACHE.clear()
        return C.check_one(reg(), "principle")
    yield do
    C.OVERRIDE.clear()
    C._SRC_CACHE.clear()


def test_committed_registries_pass():
    for name, r in C.load().items():
        assert C.check_one(r, name) == []


def test_added_literal_with_a_known_value_is_caught(edit):
    # judge finding 2: `0.5 * second` passed the value-only check because 0.5 was already registered elsewhere
    errs = edit(SG, 'return D * k["kappa"] * np.minimum(first, second)',
                'return D * k["kappa"] * np.minimum(first, 0.5 * second)')
    assert any("literal not registered" in x and "sigma.py:length" in x and "0.5" in x for x in errs)


def test_second_copy_of_a_registered_line_is_caught(edit):
    line = "            j = im + int(np.argmax(d[im:] < 0.01 * dmax))\n"
    errs = edit(SG, line, line + line)
    assert any("literal not registered" in x and "0.01 #1" in x for x in errs)


def test_removing_one_of_two_equal_literals_is_caught(edit):
    errs = edit(SG, "nut = 0.5 * nut + 0.5 * nn", "nut = 0.5 * (nut + nn)")
    assert any("not found in the scanned code" in x and "0.5 #1" in x for x in errs)


def test_changed_const_value_is_caught():
    # judge finding 1: kappa 0.401 -> 0.41 passed the name-only CONST check
    sys.path.insert(0, str(ROOT / "src"))
    try:
        P = importlib.import_module("turbmom.principle")
        S = importlib.import_module("turbmom.sigma")
    finally:
        sys.path.pop(0)
    old = P.CONST["kappa"], S.CONST["kappa"]
    try:
        P.CONST["kappa"] = S.CONST["kappa"] = 0.41
        errs = C.check_one(reg(), "principle")
    finally:
        P.CONST["kappa"], S.CONST["kappa"] = old
    assert any("CONST.kappa = 0.41" in x for x in errs)


def test_changed_const_literal_in_source_is_caught(edit):
    errs = edit("src/turbmom/principle.py", "kappa=0.401", "kappa=0.41")
    assert any("literal not registered" in x and "0.41" in x for x in errs)


def test_unregistered_const_key_is_caught():
    r = reg()
    r["entries"] = [e for e in r["entries"] if e["name"] != "p"]
    assert any("['p']" in x for x in C.check_one(r, "principle"))


def test_unscanned_function_on_the_path_is_caught():
    # judge finding 1: _shoot_f, parallel, march were never scanned
    r = reg()
    r["scan"] = [s for s in r["scan"] if s != f"{SG}:_shoot_f"]
    errs = C.check_one(r, "principle")
    assert any(f"{SG}:_shoot_f runs on the scored path" in x for x in errs)
    assert any(f"calls {SG}:_shoot_f" in x for x in errs)


def test_unscanned_callee_is_caught_statically():
    r = reg()
    r["scan"] = [s for s in r["scan"] if s != f"{SG}:tri"]
    assert any(f"calls {SG}:tri" in x for x in C.check_one(r, "principle"))


def test_stale_exclusion_is_caught(edit):
    errs = edit(SG, 'elif closure == "carried":', 'elif closure == "carried2":')
    assert any("closure == 'carried'" in x and "matches 0 places" in x for x in errs)


def test_exclusion_needs_a_reason():
    r = reg()
    r["exclusions"][0]["reason"] = ""
    assert any("needs a reason" in x for x in C.check_one(r, "principle"))


def _derived(**kw):
    e = dict(name="x", value=0.3, source="D0", sites=[f"{SG}:length | t = np.maximum(np.asarray(tauhat, float), 1e-30) | 1e-30"])
    e["class"] = "derived"
    e.update(kw)
    errs = []
    C._check_derived(e, "t: x", errs)
    return errs


def test_derived_needs_all_fields():
    assert any("derived needs" in x for x in _derived())


def test_derived_root_commit_and_readme_is_caught():
    # judge finding 3: root commit + judge_report README.md passed the form-only check
    root = C.git("rev-list", "--max-parents=0", "HEAD").stdout.split()[0]
    errs = _derived(condition_commit=root, value_commit="HEAD", judge_report="README.md",
                    prediction=dict(result="README.md", flow="any"))
    assert any("judge report must be a file under" in x for x in errs)
    assert any("does not add the literal" in x for x in errs)


def test_derived_judge_report_must_be_derivation_mode_and_name_the_entry():
    root = C.git("rev-list", "--max-parents=0", "HEAD").stdout.split()[0]
    errs = _derived(condition_commit=root, value_commit="HEAD",
                    judge_report="reports/turbmom_ops/judge/error_size_and_registry_audit.md",
                    prediction=dict(result="reports/turbmom_results/R113.md", flow="plane jet"), name="zzz-no-such-entry")
    assert any("does not state mode=DERIVATION" in x for x in errs)
    assert any("does not name the entry" in x for x in errs)


def test_derived_commit_order():
    errs = _derived(condition_commit="HEAD", value_commit="HEAD", judge_report="README.md",
                    prediction=dict(result="README.md", flow="any"))
    assert any("strict ancestor" in x for x in errs)


def test_derived_prediction_result_must_exist():
    errs = _derived(condition_commit="HEAD~1", value_commit="HEAD", judge_report="README.md",
                    prediction=dict(result="reports/turbmom_results/R999999.md", flow="any"))
    assert any("prediction result" in x for x in errs)


def test_numerical_and_chosen_need_a_reason():
    r = copy.deepcopy(reg())
    e = next(e for e in r["entries"] if e["class"] == "numerical")
    e["reason"] = ""
    assert any("needs a reason" in x for x in C.check_one(r, "principle"))
