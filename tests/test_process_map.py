"""The process map's checker: refuses an edited old version, a missing history entry and a stale page."""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import process_map as pm  # noqa: E402


def copy(tmp_path):
    home = tmp_path / "process"
    shutil.copytree(pm.HOME, home)
    return home


def test_committed_map_is_consistent():
    assert pm.problems(pm.HOME) == []


def test_edited_old_version_is_refused(tmp_path):
    home = copy(tmp_path)
    f = home / "maps" / "v1.mmd"
    f.write_text(f.read_text().replace("Owner", "Someone"))
    assert any("v1 is closed" in p for p in pm.problems(home))


def test_editing_the_version_in_force_is_refused_too(tmp_path):
    home = copy(tmp_path)
    f = home / "maps" / f"v{pm.versions(home)[-1]}.mmd"
    f.write_text(f.read_text().replace("Owner", "Someone"))
    assert any("Restore it" in p for p in pm.problems(home))


def test_new_version_needs_history_and_a_fresh_page(tmp_path):
    home = copy(tmp_path)
    last = pm.versions(home)[-1]
    shutil.copy(home / "maps" / f"v{last}.mmd", home / "maps" / f"v{last + 1}.mmd")
    bad = " ".join(pm.problems(home))
    assert f"'## Version {last + 1}'" in bad and "README.md" in bad


def test_diff_and_paint_name_the_removed_box():
    new, changed, gone = pm.diff(pm.HOME, 5, 6)
    assert [n for n, _ in gone] == [6] and 28 in [n for n, _ in new] and 11 in [n for n, _, _ in changed]
    assert "class N6 gone" in pm.paint(pm.HOME, 5, 6)
