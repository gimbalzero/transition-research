"""tools/b1d_rsm_walls_add.py: the six rows it takes, their wall values, and no row without the permission."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECK = """
import sys
sys.path.insert(0, "tools")
import b1d_rsm_walls_add as X
X.install()
rows, stand = X.T.the_rows(True), X.T.the_rows(False)
assert len(rows) == 6 and len(X.T.cases(rows)) == 6
assert all(X.R.is_frozen(i, r) for i, r in rows.items())
assert not any(X.R.is_frozen(i, r) for i, r in stand.items())
for case, group in X.T.cases(rows) + X.T.cases(stand):
    lo, hi = case["utau_walls"]
    assert 0 < lo < 0.2 and 0 < hi < 0.2 and lo != hi, case
"""


def run(args, tmp_path):
    env = {"PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": str(tmp_path)}
    return subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, env=env)


def test_six_rows_and_their_walls(tmp_path):
    done = run(["-c", CHECK], tmp_path)
    assert done.returncode == 0, done.stderr


def test_no_row_without_the_permission(tmp_path):
    (tmp_path / "list").touch()
    done = run(["tools/b1d_rsm_walls_add.py", "start", "--out", str(tmp_path / "o"), "--ledger",
                str(tmp_path / "list"), "--run-rows"], tmp_path)
    assert done.returncode != 0 and "without the permission" in done.stderr, done.stderr
