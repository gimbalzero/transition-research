"""Short checks of the 1-D benchmark solver (the full checks are validation/turbmom_b1d_solver_*.py)."""
import json
import math
from pathlib import Path

import pytest

from turbmom import b1d, b1d_rows_map

CASES = json.loads((Path(__file__).resolve().parents[1] / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]


def test_laminar_pipe():
    run = b1d.CaseRun(CASES["pipe"], "lam", tol=1e-9)
    assert run.level(400)["lambda"] == pytest.approx(64 / CASES["pipe"]["Re_b"], rel=1e-4)


@pytest.mark.parametrize("model", b1d.MODELS)
def test_turbulent_channel_converges_with_the_grid(model):
    run = b1d.CaseRun(CASES["channel"], model)
    a, b = run.level(200)["Ub_plus"], run.level(400)["Ub_plus"]
    assert run.ok and run.nut_ratio() > 10
    assert abs(a / b - 1) < 1e-3 and 15 < b < 25


def test_every_row_maps_to_a_case_without_solving():
    cases = b1d_rows_map.cases()
    assert len(cases) == 82 and sum(len(rows) for _, rows in cases) == 108
    for case, rows in cases:
        su = b1d.setup(case)
        assert su.nu > 0 and all(u > 0 for u in su.utau) and math.isfinite(su.x1)
        limit = b1d_rows_map.limits(rows)
        assert all(limit(b1d_rows_map.quantity_key(r), 1.0) > 0 for r in rows)


def test_transitional_rows_map_to_cases_without_solving():
    cases = b1d_rows_map.cases(b1d_rows_map.ROWS.with_name("rows_f7_f5t.json"))
    assert len(cases) == 6
    assert sorted(c["measure"] for c, _ in cases) == ["bulk"] * 2 + ["centre"] * 4
    for case, _ in cases:
        assert b1d.setup(case).ks == case["ks_over_delta"]
