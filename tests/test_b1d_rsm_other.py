"""tools/b1d_rsm_other.py: its rows are frozen rows, its stand-ins are not, and no route solves a row without the
permission. Run in subprocesses, because the tool puts its flows in place of the six for the whole process."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECK = """
import sys
sys.path.insert(0, "tools")
import b1d_rsm_other as O
O.install()
rows, stand = O.T.the_rows(True), O.T.the_rows(False)
assert {r["flow"] for r in rows.values()} == set(O.FLOWS) and len(rows) == 38, len(rows)
assert all(O.R.is_frozen(i, r) for i, r in rows.items())
assert not any(O.R.is_frozen(i, r) for i, r in stand.items())
assert len(O.T.cases(stand)) == len(O.TRIAL)
assert all(f in O.T.SOURCES for f in O.EXTRA_SOURCES)
"""


def run(args, tmp_path):
    env = {"PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": str(tmp_path)}      # no permission file anywhere
    return subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, env=env)


def test_rows_frozen_and_stand_ins_not(tmp_path):
    done = run(["-c", CHECK], tmp_path)
    assert done.returncode == 0, done.stderr


def test_no_route_solves_a_row_without_permission(tmp_path):
    (tmp_path / "list").touch()
    base = ["--out", str(tmp_path / "o"), "--ledger", str(tmp_path / "list"), "--run-rows"]
    for command in (["start"], ["shard", "--shard", "1/4"], ["part", "--index", "0"]):
        done = run(["tools/b1d_rsm_other.py", *command, *base], tmp_path)
        assert done.returncode != 0 and "without the permission" in done.stderr, done.stderr
    assert not (tmp_path / "o" / "rsm_records").exists() and (tmp_path / "list").read_text() == ""
