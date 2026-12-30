"""Conflict marks of an unfinished merge are refused; a heading underlined with equals signs is not."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_repo  # noqa: E402


def found(monkeypatch, tmp_path, text):
    (tmp_path / "a.md").write_text(text)
    monkeypatch.setattr(check_repo, "ROOT", tmp_path)
    return check_repo.check_text(["a.md"])


def test_conflict_marks(monkeypatch, tmp_path):
    assert found(monkeypatch, tmp_path, "x\n" + "<" * 7 + " HEAD\ny\n")
    assert found(monkeypatch, tmp_path, "x\n" + ">" * 7 + " main\n")
    assert not found(monkeypatch, tmp_path, "Title\n=======\ntext << 7 >> 8\n")
