"""CI planner path rules and the hard-rule checker (tools/ci_plan.py, tools/check_repo.py)."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_repo  # noqa: E402
import ci_plan  # noqa: E402

HYP = ["tests/test_pse.py"]


def test_docs_only_runs_no_tests():
    g = ci_plan.classify(["reports/turbmom_results/R101.md", "README.md", "reports/figures/x.png"], HYP)
    assert g == dict(turbmom=False, hyptran=False, logs=False)


def test_turbmom_code_skips_hyptran():
    g = ci_plan.classify(["src/turbmom/sigma.py", "tests/test_r74_kl.py"], HYP)
    assert g["turbmom"] and not g["hyptran"] and not g["logs"]


def test_validation_change_needs_logs():
    g = ci_plan.classify(["validation/turbmom_r101_couette_lm501.py"], HYP)
    assert g["logs"] and g["turbmom"]


def test_hyptran_side_runs_hyptran():
    assert ci_plan.classify(["src/hyptran/pse.py"], HYP)["hyptran"]
    assert ci_plan.classify(["tests/test_pse.py"], HYP)["hyptran"]
    assert ci_plan.classify(["data/new_dataset/x.csv"], HYP)["hyptran"]      # unknown data: run both


def test_environment_change_runs_everything():
    g = ci_plan.classify(["requirements-turbmom.txt"], HYP)
    assert g["turbmom"] and g["hyptran"]
    assert ci_plan.classify([".github/workflows/ci.yml"], HYP)["hyptran"]


def test_derived_json_is_not_docs():
    assert ci_plan.classify(["reports/turbmom_ops/progress_benchmark.json"], HYP)["turbmom"]


def test_hyptran_tests_found():
    assert "tests/test_pse.py" in ci_plan.hyptran_tests()
    assert "tests/test_r74_kl.py" not in ci_plan.hyptran_tests()


def test_checker_rules():
    assert check_repo.check_logs({"validation/turbmom_new.py"}) == ["validation/turbmom_new.py: no committed .log"]
    assert check_repo.check_logs({"validation/turbmom_r95_common.py"}) == []
    assert len(check_repo.check_sources(["data/sources/a.pdf", "data/x/paper.pdf", "reports/figures/f.pdf"])) == 2
    assert check_repo.check_citations(["data/a/x.csv", "data/b/x.csv", "data/b/README.md"]) == \
        ["data/a/: no README (citation and conversions)"]
    assert check_repo.MODEL_ID.search("served by claude-" + "opus-5-5")
    assert check_repo.EMAIL.search("someone" + "@gmail.com")
    assert not check_repo.EMAIL.search("noreply@anthropic.com")


def test_ledger_short_names():
    rows = check_repo.ledger_names("| 89 | turbmom_r89_step1, zsf | PASS | d | p | n |\n| x | r65_y | FAIL | | | |")
    assert ("turbmom_zsf", ["turbmom_zsf", "turbmom_r89_zsf"]) in rows and len(rows) == 2


def test_repository_passes_its_rules():
    r = subprocess.run([sys.executable, "tools/check_repo.py", "--no-derived"], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout
