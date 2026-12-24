#!/usr/bin/env python3
"""tools/b1d_score.py and tools/b1d_publish.py on the FIRST edition of the rows (reports/turbmom_ops/b1d/edition1/).

    python tools/b1d_score_edition1.py score answers.json [--md tables.md] [--json tables.json]
    python tools/b1d_score_edition1.py publish answers.json --run DIR -o scores.md [--publish-log FILE]

Neither file is changed, so the SHA-256 each table prints for the scorer is the one it printed before; the row files
keep their names.  This only points the scorer at the first edition.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1d_score as S  # noqa: E402  (frozen; imported, never edited)

FIRST = S.B1D / "edition1"


def use_first_edition():
    """point the loaded scorer at the first edition's row files."""
    S.ROW_FILES = (FIRST / "rows.json", FIRST / "rows_f7_f5t.json")
    S.load_rows.__defaults__ = (S.ROW_FILES,)
    return S


def main(argv):
    if not argv or argv[0] not in ("score", "publish"):
        print(__doc__, file=sys.stderr)
        return 2
    use_first_edition()
    if argv[0] == "score":
        return S.main(argv[1:])
    import b1d_publish
    return b1d_publish.main(argv[1:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
