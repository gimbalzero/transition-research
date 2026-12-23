"""The value-free list of accepted pairs, on invented records of real row ids."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1d_rc_pairs as P  # noqa: E402
from test_b1d_rc_table import PIPE, ROWS, T, centre, rec, start  # noqa: E402

R3 = T.R3_ROWS[1]


def test_counts_fit_and_reasons(tmp_path, capsys):
    value = centre(R3)
    none = rec(value, pairs=(False, False))
    none["solves"]["main"]["starts"][1] = dict(start=2, grids=[12800, 25600], values=[value, 1.5 * value], tol=1e-7)
    assert P.check(R3, ROWS[R3], "sst_vrc", none, None)[0::3] == (0, False)
    assert P.check(R3, ROWS[R3], "sst_vrc", rec(value, pairs=(True, False)), None)[0::3] == (1, True)
    assert P.check(PIPE, ROWS[PIPE], "sa_rc", rec(centre(PIPE)), None) == (2, False, "no label", True)
    apart = dict(start(1, value), values=[value, 1.5 * value])
    assert "differ by more" in P.why(apart, ROWS[R3])
    assert "did not finish (last grid 25600); attempts: x" in P.why(start(1, value, pair=False), ROWS[R3])
    (tmp_path / "side_records").mkdir()
    record = dict(format="b1d-rc-side-1", model="sst_vrc", trial=False, provenance=dict(commit="723cddba"),
                  rows={R3: none, T.R3_ROWS[0]: rec(centre(T.R3_ROWS[0]), pairs=(True, False))})
    (tmp_path / "side_records" / "sst_vrc_013.json").write_text(json.dumps(record))
    P.main(tmp_path)
    out = capsys.readouterr().out
    assert "record rows 2; misfits 1" in out and "step 2 (two grids within the limit) not met" in out
    assert f"{value:.6g}" not in out and f"{1.5 * value:.6g}" not in out
