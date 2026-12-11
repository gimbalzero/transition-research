"""Research planner (tools/planner.py): item validation, gain arithmetic, dependency gating, generated file current."""
import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import planner  # noqa: E402

# Two families: "a" with 10 rows (4 passed; group g1 has 6 rows, 2 passed; g2 has 4 rows, 2 passed), "s" with none.
FAM = {
    "a": dict(name="A flows", n=10, passed=4, groups={"g1": (6, 2), "g2": (4, 2)}),
    "s": dict(name="S flows", n=0, passed=0, groups={}),
}


def item(i, **kw):
    base = dict(id=i, title=i, kind="law", families=["a"], blocks=[], p_success=0.5, p_basis="test",
                cost_hours=1.0, depends_on=[], status="open", evidence=[])
    base.update(kw)
    return base


def test_direct_gain_counts_only_failing_rows_of_named_groups():
    it = item("x", blocks=[{"family": "a", "rows": ["g1"]}], p_success=0.5)
    g = planner.gains([it], FAM)["x"]
    # g1 has 4 failing rows of 10: share 0.4; headroom 0.6; p 0.5 -> 0.2 of family a; F = 2 -> 0.1 of the bar
    assert g["vec"] == {"a": pytest.approx(0.2)}
    assert g["gain"] == pytest.approx(0.1)


def test_gain_capped_by_family_headroom():
    it = item("x", blocks=[{"family": "a", "rows": ["g1", "g2"]}, {"family": "a", "fraction": 0.5}], p_success=1.0)
    assert planner.gains([it], FAM)["x"]["vec"]["a"] == pytest.approx(0.6)


def test_unknown_group_counts_full_size():
    fam = copy.deepcopy(FAM)
    fam["a"]["groups"] = {"g1": (6, None), "g2": (4, None)}  # per-row log: group passes unknown
    it = item("x", blocks=[{"family": "a", "rows": ["g2"]}], p_success=1.0)
    assert planner.gains([it], fam)["x"]["vec"]["a"] == pytest.approx(0.4)


def test_capability_inherits_discounted_and_sums_disjoint_dependents():
    cap = item("cap", kind="capability", families=["s"], p_success=0.5)
    l1 = item("l1", families=["s"], blocks=[{"family": "s", "fraction": 0.2}], p_success=0.5, depends_on=["cap"])
    l2 = item("l2", families=["s"], blocks=[{"family": "s", "fraction": 0.4}], p_success=0.25, depends_on=["cap"])
    g = planner.gains([cap, l1, l2], FAM)
    assert g["l1"]["vec"]["s"] == pytest.approx(0.1)
    assert g["l2"]["vec"]["s"] == pytest.approx(0.1)
    assert g["cap"]["vec"]["s"] == pytest.approx(0.5 * 0.2)
    assert g["cap"]["source"]["s"] == "l1, l2"
    # chains discount again
    data = item("d", kind="data", p_success=0.5)
    cap["depends_on"] = ["d"]
    assert planner.gains([data, cap, l1, l2], FAM)["d"]["vec"]["s"] == pytest.approx(0.05)


def test_done_or_dropped_dependents_pass_no_gain():
    cap = item("cap", kind="capability", p_success=1.0)
    law = item("law", blocks=[{"family": "a", "fraction": 0.1}], depends_on=["cap"], status="dropped")
    assert planner.gains([cap, law], FAM)["cap"]["gain"] == 0.0


def test_dependency_gating_and_ranking():
    cap = item("cap", kind="capability", status="running", cost_hours=10)
    law = item("law", blocks=[{"family": "a", "fraction": 0.5}], depends_on=["cap"], p_success=0.5)
    cheap = item("cheap", blocks=[{"family": "a", "fraction": 0.1}], p_success=1.0, cost_hours=0.5)
    dear = item("dear", blocks=[{"family": "a", "fraction": 0.3}], p_success=1.0, cost_hours=10)
    zero = item("zero", kind="benchmark", cost_hours=1)
    ready, running, blocked = planner.plan([cap, law, cheap, dear, zero], FAM)
    assert [r["item"]["id"] for r in ready] == ["cheap", "dear", "zero"]  # 0.1/0.5 > 0.3/10 > 0
    assert [r["item"]["id"] for r in running] == ["cap"]
    assert [r["item"]["id"] for r in blocked] == ["law"] and blocked[0]["waiting"] == ["cap"]
    cap["status"] = "done"
    ready, _, blocked = planner.plan([cap, law, cheap, dear, zero], FAM)
    assert "law" in [r["item"]["id"] for r in ready] and not blocked


def test_dropped_dependency_is_flagged():
    dep = item("dep", status="dropped")
    law = item("law", blocks=[{"family": "a", "fraction": 0.1}], depends_on=["dep"])
    _, _, blocked = planner.plan([dep, law], FAM)
    assert blocked[0]["dead"] == ["dep"]
    assert "DEPENDS ON DROPPED dep" in planner.why(blocked[0], FAM)


@pytest.mark.parametrize("bad,msg", [
    (dict(kind="wish"), "kind"),
    (dict(status="maybe"), "status"),
    (dict(p_success=1.5), "p_success"),
    (dict(cost_hours=0), "cost_hours"),
    (dict(p_basis=" "), "basis"),
    (dict(depends_on=["nope"]), "unknown id"),
    (dict(blocks=[{"family": "zz", "fraction": 0.1}]), "unknown family"),
    (dict(blocks=[{"family": "a", "rows": ["g9"]}]), "no row group"),
    (dict(blocks=[{"family": "s", "rows": ["g1"]}]), "use 'fraction'"),
    (dict(blocks=[{"family": "a", "fraction": 0.1, "rows": ["g1"]}]), "exactly one"),
    (dict(evidence=["no/such/path.md"]), "does not exist"),
])
def test_validation_rejects(bad, msg):
    with pytest.raises(planner.PlanError, match=msg):
        planner.validate([item("x", **bad)], FAM)


def test_validation_rejects_cycles_and_duplicates():
    with pytest.raises(planner.PlanError, match="cycle"):
        planner.validate([item("x", depends_on=["y"]), item("y", depends_on=["x"])], FAM)
    with pytest.raises(planner.PlanError, match="duplicate"):
        planner.validate([item("x"), item("x")], FAM)


def test_committed_items_are_valid_and_estimates_labelled():
    data = json.loads(planner.ITEMS.read_text())
    st = planner.family_state()
    planner.validate(data["items"], st["fam"])
    assert "ESTIMATES" in data["note"]
    # the bar's own numbers feed the planner: headroom matches progress.py's best rule
    assert 0 < st["best_total"] < 1


def test_planner_md_is_current():
    r = subprocess.run([sys.executable, str(ROOT / "tools/planner.py"), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
