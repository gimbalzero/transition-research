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
    g0, g1 = case["stretch_walls"]
    assert (g0 > g1) == (lo > hi), case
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


def test_equal_walls_give_the_one_wall_grid():
    sys.path.insert(0, str(ROOT / "src"))
    import numpy as np
    from turbmom import b1d_rsm, b1d_ssglrr as m, b1d_ssglrr_graded as G
    case = m.rotating_channel(20000, 1.0, 0.05)
    case.stretch_walls = [case.stretch, case.stretch]
    np.testing.assert_allclose(G.faces(case, 100), b1d_rsm.faces(case, 100), rtol=0, atol=1e-12)
    case.stretch_walls = [case.stretch, 0.5 * case.stretch]
    y = G.faces(case, 100)
    assert np.all(np.diff(y) > 0) and y[1] - y[0] < y[-1] - y[-2]
