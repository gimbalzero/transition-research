"""The table of distances agrees with the published counts and never touches the final-check flow."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import b1d_distance as T  # noqa: E402


def test_counts_and_page():
    text = T.table()
    assert "| **all** | 115 | 32 / 13 / 60 / 10 | 11 of 52 |" in text                 # judge/v1r_audit.md: 32 of 115, 11 of 52
    assert "| S-A | 27 | 22 | 66 | 0 | 14 of 52 |" in text                             # the same audit: S-A 14
    assert text in T.PAGE.read_text(encoding="utf-8")
    assert "injection" not in text
