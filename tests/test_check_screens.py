"""tools/check_screens.py on made-up scripts: what it refuses, what it lets pass, and the list of old scripts."""
import hashlib
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_screens as C  # noqa: E402

GUARD = "from b1d_row_guard import RowGuard\ng = RowGuard('x')\ng.close()\n"


@pytest.mark.parametrize("text, says", [
    ("from turbmom import b1d_v1 as V\nV.solve(dict(flow='channel'), 400)\n", "b1d_v1.solve is used and RowGuard is not"),
    ("from turbmom.b1d_v1 import solve as s\ns({}, 400)\n", "b1d_v1.solve"),
    ("import turbmom.rans1d\nturbmom.rans1d.solve(1, 'pipe', 500)\n", "rans1d.solve"),
    ("from turbmom import b1d_ssglrr as m\nx = m.Solver(1)\n", "b1d_ssglrr.Solver"),
    (GUARD + "with g.solve('pipe', Re_b=1.0) as s:\n    pass\n", "own_term=True or False"),
    (GUARD + "with g.solve('pipe' if a else 'plane', Re_tau=1.0) as s:\n    pass\n", "own_term"),
    (GUARD + "f = g.each('annulus', h, 'Re_tau', alpha=0.5)\n", "annulus"),
    (GUARD + "def run(x, guard=True):\n    pass\n", "can switch a guard off"),
    (GUARD + "run(1, guard=False)\n", "guard=False"),
    ("def broken(:\n", "can't be read"),
    ("from b1d_row_guard import RowGuard\ng = RowGuard('x')\nf = open('a')\nf.close()\n", "never closed"),
    ("from turbmom import b1d_rough as R\nR.channel({}, 400)\n", "b1d_rough.channel"),
    ("from turbmom import b1d_rows_map as M\nM.run_case({}, [], 'sa')\n", "b1d_rows_map.run_case"),
    ("from turbmom import b1d\npool.map(b1d.solve, cases)\n", "b1d.solve"),
    ("from turbmom import b1d\nf = b1d.solve\nf(1)\n", "b1d.solve"),
    ("from turbmom.scorecard import score\nscore('sa')\n", "scorecard.score"),
])
def test_refused(text, says):
    assert any(says in p for p in C.problems(text)), C.problems(text)


@pytest.mark.parametrize("text", [
    GUARD + "from turbmom import b1d_v1 as V\nwith g.solve('plane', Re_tau=1.0) as s:\n    V.solve({}, 400)\n",
    GUARD + "with g.solve('pipe', own_term=False, Re_b=1.0) as s:\n    pass\n",
    GUARD + "with g.solve('pipe', **settings) as s:\n    pass\n",
    "from turbmom import b1d_v1 as V\nprint(V.length)\n",                            # no solve
    "from turbmom import b1d_free as F\nF.solve(1)\n",                              # free shear: the guard doesn't cover it
    "import numpy as np\nnp.linalg.solve(a, b)\n",
    "from turbmom import b1d_rough as R\nR.shift(3.0)\n",
    "import atexit\nfrom b1d_row_guard import RowGuard\ng = RowGuard('x')\natexit.register(g.close)\n",
    "import b1d_row_guard as G\ndef f():\n    guard = G.RowGuard('x')\n    guard.close(dropped='y')\n",
])
def test_passes(text):
    assert C.problems(text) == []


def test_a_shared_module_may_be_closed_by_the_script_beside_it():
    text = "from b1d_row_guard import RowGuard\nG_ = RowGuard('x')\n"
    assert C.problems(text, "from lib import *\nG_.close()\n") == [] and C.problems(text, "f.close()\n")


def test_only_screen_folders_and_not_the_old_list(tmp_path):
    bad = "from turbmom import b1d_v1 as V\nV.solve({}, 1)\n"
    names = ["reports/turbmom_ops/b1d/screens/new.py", "reports/turbmom_ops/ideas/deep/new.py", "validation/turbmom_x.py", "reports/turbmom_ops/b1d/screens/old.py"]
    for n in names:
        (tmp_path / n).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / n).write_text(bad)
    got = C.check(names, tmp_path, old={names[3]: hashlib.sha256(bad.encode()).hexdigest()}, most=1)
    assert [x.split(",")[0] for x in got] == names[:2]
    assert "at most 1 allowed" in C.check([], tmp_path, old={"a": "1", "b": "2"}, most=1)[0]
    (tmp_path / names[3]).write_text(bad + "# edited\n")
    assert len(C.check(names[3:], tmp_path, old={names[3]: hashlib.sha256(bad.encode()).hexdigest()}, most=1)) == 1


def test_this_repository_passes_and_its_old_list_is_still_needed():
    files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    assert C.check(files) == []
    old = C.old_scripts()
    assert len(old) == C.OLD_MOST
    for f in old:
        if (ROOT / f).is_file():                                                       # one of them is still on another branch
            assert C.problems((ROOT / f).read_text()), f"{f} passes now: take it off the list and lower OLD_MOST"
