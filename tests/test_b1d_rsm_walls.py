"""Own-wall starts (b1d_ssglrr_walls) and their runner: off-row cases only, no row solved."""
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402
from turbmom import b1d_ssglrr_walls as W  # noqa: E402


def cases():
    yield m.rotating_channel(20000, 1.0, 0.05)
    yield m.curved_channel(30000, 5.0, 0.055)


def test_without_the_option_the_start_is_the_same_bit_for_bit():
    for case in cases():
        assert np.array_equal(m.Solver(case, 40).start(10), W.OwnWalls(case, 40).start(10))


def test_each_wall_takes_its_own_value_and_equal_values_give_the_old_start():
    for case in cases():
        old = m.Solver(case, 40).start(1)
        case.utau_walls = [case.utau, case.utau]
        np.testing.assert_allclose(W.OwnWalls(case, 40).start(1), old, rtol=1e-6, atol=1e-12)
        case.utau_walls = [1.3 * case.utau, 0.7 * case.utau]
        new = W.OwnWalls(case, 40).start(1)
        assert new[1, 2] > old[1, 2] and new[-2, 2] < old[-2, 2]


CHECK = """
import sys
sys.path.insert(0, "tools")
import b1d_rsm_walls as T
T.install()
rows, stand = T.T.the_rows(True), T.T.the_rows(False)
assert all(T.R.is_frozen(i, r) for i, r in rows.items())
assert not any(T.R.is_frozen(i, r) for i, r in stand.items())
assert len(rows) == 47 and len(T.T.cases(rows)) == 24
for case, group in T.T.cases(rows) + T.T.cases(stand):
    lo, hi = case["utau_walls"]
    assert 0 < lo < 1 and 0 < hi < 1, (case["flow"], lo, hi)
"""


def test_the_runner_takes_two_wall_cases_only_and_needs_the_permission(tmp_path):
    env = {"PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": str(tmp_path)}
    done = subprocess.run([sys.executable, "-c", CHECK], cwd=ROOT, capture_output=True, text=True, env=env)
    assert done.returncode == 0, done.stderr
    (tmp_path / "list").touch()
    done = subprocess.run([sys.executable, "tools/b1d_rsm_walls.py", "part", "--index", "0", "--out",
                           str(tmp_path / "o"), "--ledger", str(tmp_path / "list"), "--run-rows"], cwd=ROOT,
                          capture_output=True, text=True, env=env)
    assert done.returncode != 0 and "without the permission" in done.stderr, done.stderr
