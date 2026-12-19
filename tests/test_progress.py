"""The README progress bar must match what tools/progress.py computes from verified logs."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_readme_progress_block_is_current():
    r = subprocess.run([sys.executable, str(ROOT / "tools/progress.py"), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_progress_rules():
    sys.path.insert(0, str(ROOT / "tools"))
    import progress
    spec, res = progress.compute()
    sep = next(f for f in spec["families"] if f["key"] == "sep")
    assert sum(sep["rows"].values()) == 5            # v2: separated rows frozen before any solver exists
    for r in res:
        assert dict((f["key"], p) for f, p, _ in r["fam"])["sep"] == 0   # no solver can run them yet: failed
        assert 0.0 <= r["total"] <= 1.0
        assert r["total"] <= (len(spec["families"]) - 1) / len(spec["families"])


def test_excluded_quantities_are_not_counted(tmp_path, monkeypatch):
    import progress as P
    log = tmp_path / "x.log"
    log.write_text("| Row | Quantity | Target | Flag | A |\n|---|---|---|---|---|\n"
                   "| flow, a | err (fixed wall) | 1 | no | +0.1% ✓ |\n"
                   "| flow, a | err (moving wall) | 1 | no | +0.1% ✓ |\n\n")
    monkeypatch.setattr(P, "ROOT", tmp_path)
    fam = [{"key": "w", "rows": {"flow": 1}, "row_prefixes": ["flow"], "exclude_quantities": ["(moving wall)"]}]
    assert P.read_rows("x.log", "A", fam) == {"w": 1}


def test_extra_log_overrides_rows(tmp_path, monkeypatch):
    import progress as P
    head = "| Row | Quantity | Target | Flag | A |\n|---|---|---|---|---|\n"
    (tmp_path / "x.log").write_text(head + "| flow, a | S | 1 | no | 0.1 ✓ |\n| flow, b | S | 1 | no | 0.1 ✗ |\n\n")
    (tmp_path / "y.log").write_text(head + "| flow, a | S | 1 | no | 0.2† ✓ |\n\n")
    monkeypatch.setattr(P, "ROOT", tmp_path)
    fam = [{"key": "w", "rows": {"flow": 2}, "row_prefixes": ["flow"]}]
    assert P.read_rows("x.log", "A", fam) == {"w": 1}
    assert P.read_rows("x.log", "A", fam, [("y.log", "A")]) == {"w": 0}


def _vtext_without_r109():
    """verification.md without the R109 and R113 PASS rows: the earlier readings, which these tests exercise."""
    import progress as P
    return "\n".join(ln for ln in P.VERIFY.read_text().splitlines()
                     if "turbmom_r109_rescore" not in ln and "turbmom_r113_rescore" not in ln) + "\n"


def test_audited_reading_off_without_pass_row(monkeypatch):
    """R109 switch off (no PASS row): the v3 reading is printed, byte for byte the same as with no switch at all."""
    sys.path.insert(0, str(ROOT / "tools"))
    import json
    import progress as P
    monkeypatch.setattr(P, "bracket", lambda spec, vtext: None)   # the v6 reading is tested on its own below
    vt = _vtext_without_r109()
    spec = json.loads(P.SPEC.read_text())
    assert spec["version_audited_reading"] == 4 and spec["audited_reading"] == "turbmom_r109_rescore.json"
    assert P.audited(spec, vt) is None
    block, best = P.render(vt)
    assert f"(benchmark v{spec['version_without_audited_reading']}, best single rule:" in block
    assert "audited reading" not in block and "Before the numerics audit" not in block
    _, res = P.compute()
    assert best["total"] == max(r["total"] for r in res if not r["rule"].get("reference"))


def test_audited_reading_on_with_pass_row(monkeypatch):
    """R109 switch on (PASS row present): reading S is the bar, only audited columns are eligible, both readings and
    the not-audited held-out line are printed."""
    sys.path.insert(0, str(ROOT / "tools"))
    import json
    import progress as P
    monkeypatch.setattr(P, "bracket", lambda spec, vtext: None)
    vt = _vtext_without_r109() + "| 109 | turbmom_r109_rescore | PASS | test | test | |\n"
    spec = json.loads(P.SPEC.read_text())
    a = P.audited(spec, vt)
    assert a is not None and not a["stops"]
    block, best = P.render(vt)
    assert best["rule"]["label"] == a["bar"]["S"]["label"] == "K2B (c1.0)"
    assert abs(best["total"] - a["bar"]["S"]["total"]) < 1e-15 and round(100 * best["total"], 1) == 30.5
    assert "(benchmark v4, audited reading of Result 109, best single rule: K2B (c1.0))" in block
    assert "Before the numerics audit (v3)" in block and "Result 61" in block
    assert "Not audited: Result 52" in block and "not eligible" in block
    assert "1/8 checks (Result 61, not audited; leading column: no held-out log)" in block
    s = {c["label"]: c["counts"]["S"] for c in a["columns"].values()}
    assert s["Result 61"] == {"wall": 20, "bl": 7, "free": 1, "sep": 0}
    assert s["Spalart–Allmaras, reference model"] == {"wall": 10, "bl": 16, "free": 2, "sep": 0}


def test_audited_reading_refuses_stop_or_stale(tmp_path, monkeypatch):
    sys.path.insert(0, str(ROOT / "tools"))
    import json
    import pytest
    import progress as P
    spec = json.loads(P.SPEC.read_text())
    vt = _vtext_without_r109() + "| 109 | turbmom_r109_rescore | PASS | test | test | |\n"
    a = json.loads((ROOT / "validation" / spec["audited_reading"]).read_text())
    _, res = P.compute()
    a2 = json.loads(json.dumps(a))
    next(iter(a2["columns"].values()))["totals"]["committed"] += 0.01
    with pytest.raises(SystemExit):
        P.audited_view(spec, res, a2)
    (tmp_path / "validation").mkdir()
    (tmp_path / "validation" / spec["audited_reading"]).write_text(json.dumps(dict(a, stops=["x"])))
    monkeypatch.setattr(P, "ROOT", tmp_path)
    with pytest.raises(SystemExit):
        P.audited(spec, vt)


def test_audited_reading_column_added_later_shows_not_audited(monkeypatch):
    """A verified column that the R109 JSON does not score (e.g. added after R109) is shown as not audited, not dropped."""
    sys.path.insert(0, str(ROOT / "tools"))
    import json
    import progress as P
    spec = json.loads(P.SPEC.read_text())
    a = json.loads((ROOT / "validation" / spec["audited_reading"]).read_text())
    del a["columns"]["K1"]                                   # pretend K1 was added after R109
    monkeypatch.setattr(P, "bracket", lambda spec, vtext: None)
    monkeypatch.setattr(P, "audited", lambda spec, vtext: a)
    block, best = P.render(_vtext_without_r109())
    assert "Not audited: K1" in block and "Not audited: Result 52" in block
    assert best["rule"]["label"] == "K2B (c1.0)"


def test_planner_follows_audited_reading(tmp_path, monkeypatch):
    sys.path.insert(0, str(ROOT / "tools"))
    import progress as P
    import planner
    v = tmp_path / "verification.md"
    v.write_text(_vtext_without_r109())
    monkeypatch.setattr(P, "VERIFY", v)
    monkeypatch.setattr(P, "bracket", lambda spec, vtext: None)
    off = planner.render()                                   # switch off: the pre-audit reading
    assert "Bar now: **45.2%** (benchmark v3, best single rule: Result 61)" in off
    v.write_text(_vtext_without_r109() + "| 109 | turbmom_r109_rescore | PASS | test | test | |\n")
    on = planner.render()
    assert "Bar now: **30.5%** (benchmark v4, audited reading of Result 109, best single rule: K2B (c1.0))" in on


def test_current_reading_r113(tmp_path, monkeypatch):
    """R113 PASS row present: only the current reading is shown (owner instruction 2026-12-15): our best rule beside
    the two standard models, no history lines; without the row the audited R109 reading returns."""
    sys.path.insert(0, str(ROOT / "tools"))
    import progress as P
    import planner
    monkeypatch.setattr(P, "bracket", lambda spec, vtext: None)
    block, best = P.render()
    assert round(100 * best["total"], 1) == 32.6
    assert "reading of [Result 113]" in block and "Ours, fitted: Principle" in block
    assert "Standard model, fitted: k-ω (2006)" in block and "Standard model, fitted: Spalart–Allmaras" in block
    assert "Before the numerics audit" not in block and "K2B" not in block and "Result 61" not in block
    block2, _ = P.render(_vtext_without_r109() + "| 109 | turbmom_r109_rescore | PASS | test | test | |\n")
    assert "audited reading of Result 109" in block2 and "(benchmark v4," in block2
    assert "Bar now: **32.6%** (benchmark v5, reading of Result 113, best single rule: Principle)" in planner.render()



def test_bracket_reading_r116(monkeypatch):
    """v6 (Result 116): the lower end is the headline and the upper end is printed beside it; shown before the PASS
    row only by the owner_switch sentence, which drops once the row is PASS, and never when the row says FAIL."""
    sys.path.insert(0, str(ROOT / "tools"))
    import json
    import progress as P
    vt = P.VERIFY.read_text()
    block, best = P.render(vt)
    assert round(100 * best["total"], 1) == 39.2
    assert "up to 42% if every undecided cell passes; benchmark v7, reading of [Result 116]" in block
    assert "21/34 rows (up to 25)" in block
    assert "every flow family; never-seen rows 3/8" in block                       # v7: beside the headline
    assert "lower bounds, partly unverified" in block                            # rev1 finding 4
    assert "one data set, the KKH Couette-Poiseuille fixed-wall rows" in block   # referee v7 item 2
    assert "not benchmark conventions" in block
    spec = json.loads(P.SPEC.read_text())
    passed = vt + "\n| R116 | turbmom_r116_rescore | PASS | test | test | |\n"
    assert P.bracket(spec, passed)["pending"] is None
    assert "Shown before its replay is complete" not in P.render(passed)[0]
    failed = vt + "\n| R116 | turbmom_r116_rescore | FAIL | test | test | |\n"
    assert P.bracket(spec, failed) is None



# ------------------------------------------------------------------------------------------------ v7 calibration rows
def _spec():
    import json
    return json.loads((ROOT / "reports/turbmom_ops/progress_benchmark.json").read_text())


def test_every_benchmark_row_has_one_id():
    """Each counted row of the per-row log maps to exactly one scorer id; with the separated rows, 76 ids."""
    sys.path.insert(0, str(ROOT / "tools"))
    import progress as P
    spec = _spec()
    for col in spec["calibration"]["columns"]:
        marks = P.chain_marks(spec, col)
        assert len(marks) == sum(sum(f["rows"].values()) for f in spec["families"]) == 76


def test_chain_reproduces_bracket_reading():
    """chain_marks raises if its per-family lo/hi differ from R116; check the sums directly as well."""
    import json
    import progress as P
    spec = _spec()
    ref = json.loads((ROOT / "validation" / spec["calibration"]["chain"][-1]).read_text())["columns"]
    for col in spec["calibration"]["columns"]:
        marks = P.chain_marks(spec, col)
        for f in spec["families"]:
            k = f["key"]
            assert sum(v[1] for v in marks.values() if v[0] == k) == ref[col]["lo"][k]
            assert sum(v[2] for v in marks.values() if v[0] == k) == ref[col]["hi"][k]


def test_declarations_name_only_benchmark_rows():
    import json
    import progress as P
    spec = _spec()
    for col, path in spec["calibration"]["columns"].items():
        d = json.loads((ROOT / path).read_text())
        ids, ns = set(d["calibration_row_ids"]), set(d["never_seen_row_ids"])
        marks = set(P.chain_marks(spec, col))
        assert ids <= marks and ns <= marks and not ids & ns and ids | ns == marks, col
        assert d["column"] == col


def test_never_seen_split_v7():
    """The declared split on the R116 reading, one data-set-level standard (judge/benchmark_v7_audit.md finding 1)."""
    import progress as P
    s = P.calibration_split(_spec())
    p = s["Principle"]
    assert (p["cal_lo"], p["cal_hi"], p["cal_n"]) == (40, 44, 68)
    assert (p["ns_lo"], p["ns_hi"], p["ns_n"]) == (3, 3, 8)
    assert (s["k-w 2006"]["ns_lo"], s["k-w 2006"]["ns_n"]) == (18, 55)    # data-set level for every column
    assert (s["S-A"]["ns_lo"], s["S-A"]["ns_n"]) == (26, 60)


def test_chain_disagreement_raises(monkeypatch):
    """A chain that does not reproduce the bracket reading must not print a split."""
    import copy
    import progress as P
    spec = copy.deepcopy(_spec())
    spec["calibration"]["chain"] = spec["calibration"]["chain"][-1:]     # drop R109/R113/R115: sums no longer match
    import pytest
    with pytest.raises(SystemExit):
        P.chain_marks(spec, "Principle")


def test_no_split_without_calibration_block():
    import copy
    import progress as P
    spec = copy.deepcopy(_spec())
    spec.pop("calibration")
    assert P.calibration_split(spec) is None


def test_swapped_rows_refused(monkeypatch):
    """judge/benchmark_v7_audit.md finding 4: swapping the base marks of two untouched rows of one family (kkh:CP1 and
    couette509) keeps every family total; the row check against Result 106's committed marks must refuse."""
    import progress as P
    spec, real = _spec(), P.row_marks

    def swapped(log, column, families):
        m = real(log, column, families)
        a = next(k for k in m if k[1].endswith("CP1"))
        b = next(k for k in m if k[1] == "plane Couette, Re_tau 509")
        if column == "Principle":
            m[a], m[b] = m[b], m[a]
        return m
    monkeypatch.setattr(P, "row_marks", swapped)
    import pytest
    with pytest.raises(SystemExit, match="differ from turbmom_r106_verdict"):
        P.chain_marks(spec, "Principle")
    P.chain_marks(spec, "k-w 2006")                      # other columns untouched: no refusal


def test_counts_list_mismatch_refused(monkeypatch, tmp_path):
    """A per-row mark that disagrees with the bracket reading's counts lists is refused even if totals agree."""
    import json
    import shutil
    import progress as P
    spec = _spec()
    (tmp_path / "validation").mkdir()
    for name in spec["calibration"]["chain"] + [spec["calibration"]["row_check"]]:
        shutil.copy(ROOT / "validation" / name, tmp_path / "validation" / name)
    shutil.copy(ROOT / spec["calibration"]["base_log"], tmp_path / spec["calibration"]["base_log"])
    f = tmp_path / "validation" / spec["calibration"]["chain"][-1]
    d = json.loads(f.read_text())
    c = d["columns"]["Principle"]["counts"]
    a, b = c["DECIDED IN"][0], c["DECIDED OUT"][0]       # swap statuses; same family (bl), totals unchanged
    assert d["cells"]["Principle|" + a]["family"] == d["cells"]["Principle|" + b]["family"]
    c["DECIDED IN"][0], c["DECIDED OUT"][0] = b, a
    f.write_text(json.dumps(d))
    monkeypatch.setattr(P, "ROOT", tmp_path)
    import pytest
    with pytest.raises(SystemExit, match="counts on rows"):
        P.chain_marks(spec, "Principle")


def test_no_fitted_once_claim_in_block():
    """judge/benchmark_v7_audit.md finding 5: the block must not say the constants were each fitted once."""
    import progress as P
    block, _ = P.render(P.VERIFY.read_text())
    assert "fitted once" not in block
