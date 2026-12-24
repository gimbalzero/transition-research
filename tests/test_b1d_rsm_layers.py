"""tools/b1d_rsm_layers.py: rows frozen and stand-ins not, no row without the permission, and the reader on made-up
records of the stand-ins (the sink's two quantities judged together). Nothing is solved."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECK = """
import sys
from pathlib import Path
sys.path.insert(0, "tools")
import b1d_rsm_layers as L
L.install()
rows, stand = L.T.the_rows(True), L.T.the_rows(False)
assert len(rows) == 13 and len(L.T.cases(rows)) == 10
assert all(L.R.is_frozen(i, r) for i, r in rows.items())
assert not any(L.R.is_frozen(i, r) for i, r in stand.items())

def start(i, row):
    s = dict(start=i, iteration_converged=True, tol=1e-7, tol_tight=1e-8, grids=[200, 400], values=[1.0, 1.0],
             value_tight=1.0, nut_max=50.0)
    if row["flow_kind"] == "sink":
        pair = dict(Re_theta=500.0, H=1.4)
        s.update(ambient_sequence=[pair, pair], domain_sequence=[pair, pair])
    return s

out = Path(sys.argv[1])
for n, (case, group) in enumerate(L.T.cases(stand)):
    recs = {r["row_id"]: dict(solves=dict(main=dict(starts=[start(1, r), start(2, r)])),
                              newton_correction=dict(main=1e-10), newton_shift=dict(main=0.0), failed_checks=[],
                              shear_ratio=[30.0, 30.0], failed_solves=[], beside=1.0) for r in group}
    prov = dict(commit="c" * 40, script=L.OWN_TOOL, source_sha256=dict(a="1"), tool_sha256={})
    L.T.R.write(L.T.part_path(out, n), dict(format=L.T.FORMAT, model=L.T.MODEL, column=L.T.COLUMN, trial=True,
                                             provenance=prov, rows=recs, run={}))
doc, text = L.build(out, True)
assert len(doc["answers"]) == 4 and {a["status"] for a in doc["answers"]} == {"turbulent"}
assert "shear-only production" in text and "p + rho R_nn" in text
checks = doc["columns"][L.T.COLUMN]["section8"]
assert all(c[k]["result"] == "pass" for c in checks.values() for k in c), checks
"""


def run(args, tmp_path):
    env = {"PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": str(tmp_path)}      # no permission file anywhere
    return subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, env=env)


def test_rows_and_reader(tmp_path):
    done = run(["-c", CHECK, str(tmp_path / "o")], tmp_path)
    assert done.returncode == 0, done.stderr


def test_no_row_without_the_permission(tmp_path):
    (tmp_path / "list").touch()
    base = ["--out", str(tmp_path / "o"), "--ledger", str(tmp_path / "list"), "--run-rows"]
    for command in (["part", "--index", "0"], ["start"]):
        done = run(["tools/b1d_rsm_layers.py", *command, *base], tmp_path)
        assert done.returncode != 0 and "without the permission" in done.stderr, done.stderr
