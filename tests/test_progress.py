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
