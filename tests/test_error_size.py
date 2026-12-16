"""tools/error_size.py: the error-size score beside the pass/fail bar (z per row, summaries, missing values)."""
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import error_size as E  # noqa: E402


def test_z_is_zero_inside_the_band_and_on_its_edges():
    for v in (-3.0, -1.2, 0.0, 2.9, 3.0):
        assert E.zscore(v, -3.0, 3.0) == 0.0
    assert E.zscore(0.105, 0.100, 0.110) == 0.0


def test_z_sign_and_size_outside_the_band():
    assert E.zscore(6.0, -3.0, 3.0) == pytest.approx(1.0)        # one half-width above the upper edge
    assert E.zscore(-9.0, -3.0, 3.0) == pytest.approx(-2.0)      # two half-widths below the lower edge
    assert E.zscore(0.12, 0.100, 0.110) == pytest.approx(2.0)    # half-width 0.005, 0.010 above
    assert E.zscore(0.095, 0.100, 0.110) == pytest.approx(-1.0)


def test_relative_error_against_the_band_centre():
    assert E.rel_error(-6.3, -3.0, 3.0, error_pct=True) == pytest.approx(-0.063)
    assert E.rel_error(0.1155, 0.100, 0.110, error_pct=False) == pytest.approx(0.1)


def test_missing_value_gets_no_z_and_is_counted():
    assert E.zscore(None, -3.0, 3.0) is None
    assert E.zscore(float("nan"), -3.0, 3.0) is None
    assert E.zscore(1.0, None, None) is None                      # band not printed: no z
    assert E.rel_error(None, -3.0, 3.0, True) is None
    s = E.summarize([dict(z=0.0), dict(z=-2.0), dict(z=None), dict(z=1.0)])
    assert (s["n_value"], s["n_none"]) == (3, 1)
    assert s["median"] == pytest.approx(1.0)
    assert E.summarize([dict(z=None)]) == dict(n_value=0, n_none=1, median=None, p75=None)


def test_weighted_quantile_weights_families_equally():
    assert E.quantile([0.0, 1.0, 2.0], 0.5) == pytest.approx(1.0)
    # one family of three zeros and one family of one large value: unweighted, the large value cannot reach the
    # median; with equal family weights it does (midpoint rule: positions 1/12, 3/12, 5/12, 9/12 -> 1.0)
    assert E.quantile([0.0, 0.0, 0.0, 4.0], 0.5) == 0.0
    assert E.quantile([0.0, 0.0, 0.0, 4.0], 0.5, [1 / 3] * 3 + [1.0]) == pytest.approx(1.0)


def test_band_parsing_does_not_invent_bands():
    assert E.band_of("DNS (±3%)") == (-3.0, 3.0)
    assert E.band_of("LES (±5%)") == (-5.0, 5.0)
    assert E.band_of("0.06-0.11") == (0.06, 0.11)
    assert E.band_of("Re_tau 148") == (None, None)


def test_reproduces_the_current_reading_and_files_are_current():
    spec, cells = E.build()                     # stops if pass counts differ from Result 113
    assert len(cells) == 3 * sum(sum(f["rows"].values()) for f in spec["families"])
    assert all(c["z"] is not None or c["reason"] for c in cells)
    assert all(c["z"] == 0.0 for c in cells if c["passed"] and c["z"] is not None)
    r = subprocess.run([sys.executable, str(ROOT / "tools/error_size.py"), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_verified_matches_whole_names_only():
    led = ("| x | turbmom_scorecard_k_r61 | PASS | d |\n"
           "| y | turbmom_r113_rescore | FAIL | d |\n"
           "| R106 (audit) | no law | PASS as an audit: all 11 logs OK (R0, verdict) |\n")
    assert not E.verified("turbmom_scorecard_k", led)             # the _r61 row does not count
    assert not E.verified("turbmom_r113_rescore", led)            # not PASS
    assert E.verified("verdict", led, "R106 (")
    assert E.verified("turbmom_scorecard_k", led + "| z | turbmom_scorecard_k; tests 20 passed | PASS | d |\n")


def test_penalised_quantile_and_band_kinds():
    assert E.quantile([0.0, float("inf")], 0.75) == float("inf")
    assert E.quantile([0.0, 0.0, 0.0, float("inf")], 0.5) == 0.0
    assert E.band_kind("DNS (±3%)") == "tolerance"
    assert E.band_kind("0.100-0.110") == "measured range"
    assert E.band_kind("Re_tau 148") == "not printed"


def test_three_statistics_and_counts():
    spec, cells = E.build()
    st = E.stats(spec, cells)
    for col, s in st.items():
        o = s["overall"]
        assert o["n_value"] + o["n_none"] == 76
        assert o["dropped"]["n_rows"] == o["n_value"]
        assert o["shared"]["n_rows"] <= o["n_value"]
        assert o["penalised"]["n_inf"] == sum(1 for c in cells if c["model"] == col and c["z"] is None
                                              and c["family"] != "sep" and c["reason"] in E.PENALISED)
    assert spec["fitted_constants"]["Principle"] == 6
    assert "the Principle 6" in E.OUT_MD.read_text()


def test_rows_without_a_printed_band_are_left_out_for_every_model():
    """Judge finding B1 (ladder_and_error_size_v1_audit.md): the KKH fixed-wall rows print no band, so no model's cell
    there counts in the penalised statistic, S-A (no solver) included."""
    spec, cells = E.build()
    kkh = [c for c in cells if c["key"].startswith("kkh:")]
    assert len(kkh) == 9 and all(c["reason"] == E.NO_BAND and c["z"] is None for c in kkh)
    o = E.stats(spec, cells)["S-A"]["overall"]["penalised"]
    assert (o["n_rows"], o["n_inf"]) == (68, 10)
