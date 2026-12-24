"""tools/b1d_free_answers.py: the row list is cut to F7 and nothing is let through that is incomplete."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import b1d_free_answers as F  # noqa: E402


def test_only_the_five_scored_rows_and_the_patch_is_undone(tmp_path, capsys):
    full = F.A.S.load_rows()
    cut = F.free_rows(full)
    assert {r["family"] for r in cut.values()} == {"F7"} and sum(r["scored"] for r in cut.values()) == 5
    (tmp_path / "records").mkdir()
    out = tmp_path / "a.json"
    assert F.main(["--records", str(tmp_path / "records"), "-o", str(out)]) == 2
    assert "refused" in capsys.readouterr().err and not out.exists()
    assert len(F.A.S.load_rows()) == len(full)
