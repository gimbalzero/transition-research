"""tools/b1d_free_holes.py on invented records."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import b1d_free_holes as H  # noqa: E402

ROW = "free_shear.S.plane_jet"


def record(v=((0.7, 0.7), (0.7, 0.7)), labels=(), grids=(400, 800, 3200), pair=True):
    starts = [dict(start=i + 1, grids=[400, 800], values=list(x), **({"value_tight": x[1]} if pair else {})) for i, x in enumerate(v)]
    return dict(model="sa", rows={ROW: dict(solves=dict(main=dict(starts=starts)), finer_grids=dict(
        main=[dict(start=i + 1, grids=list(grids), values=[9.0] * len(grids), labels=list(labels)) for i in (0, 1)]))})


def run(tmp_path, capsys, rec):
    p = tmp_path / "r.json"
    p.write_text(json.dumps(rec))
    H.main([str(p)])
    return capsys.readouterr().out


def test_categories_and_no_value(tmp_path, capsys):
    out = run(tmp_path, capsys, record())
    assert out.strip().endswith("stands") and "0.7" not in out and "9.0" not in out
    assert "SPEC status applies" in run(tmp_path, capsys, record(v=((0.7, 0.7), (0.9, 0.9))))
    assert "SPEC status applies" in run(tmp_path, capsys, record(v=((0.7, 0.9), (0.7, 0.9))))
    assert "SPEC status applies" in run(tmp_path, capsys, record(pair=False))
    assert "named to the judge" in run(tmp_path, capsys, record(labels=["finer grid failed"]))
    assert "finest below 3200 yes" in run(tmp_path, capsys, record(grids=(400, 800, 1600)))
    assert "SPEC status applies" in run(tmp_path, capsys, record(v=((0.7, float("nan")), (0.7, 0.7))))
