"""Validation datasets in data/: every value is sourced, labelled and has units."""
import json

import pytest

from hyptran import data

NAMES = data.names()


def test_expected_datasets_present():
    assert set(NAMES) >= {
        "tunnel9_mach10_cone", "schuabb2025_hwt8_dns", "hwt8_onset", "hwt8_nozzle_noise_dns",
        "larc20_mach6_cone", "larc20_nozzle_noise_dns",
    }


@pytest.mark.parametrize("name", NAMES)
def test_file_parses_and_matches_schema(name):
    with open(data.DATA_DIR / f"{name}.json", encoding="utf-8") as fh:
        ds = json.load(fh)
    assert ds["id"] == name
    assert data.validate(ds) == []


@pytest.mark.parametrize("name", NAMES)
def test_every_record_has_source_label_and_units(name):
    ds = data.load(name)
    assert ds["records"]
    for r in ds["records"]:
        assert r["source"] in ds["sources"], r["id"]
        assert ds["sources"][r["source"]]["citation"], r["id"]
        assert r["locator"], r["id"]
        assert r["provenance"] in ("DIRECT", "DIGITIZABLE"), r["id"]
        assert r["units"] in data.UNITS, r["id"]
        if r["provenance"] == "DIGITIZABLE":
            assert "readoff_uncertainty" in r, r["id"]


def test_validate_catches_missing_fields():
    ds = data.load("hwt8_onset")
    bad = dict(ds, records=[dict(ds["records"][0])])
    del bad["records"][0]["units"]
    bad["records"][0]["provenance"] = "GUESSED"
    problems = data.validate(bad)
    assert any("units" in s for s in problems)
    assert any("provenance" in s for s in problems)


def test_unit_conversion_and_lookup():
    t9 = data.load("tunnel9_mach10_cone")
    r = data.get(t9, "3745/onset_S")
    assert r["value"] == 0.838 and r["uncertainty"] == 0.127
    (p,) = data.select(t9, "predicted_onset_surface_distance", run=3742, threshold_prms_over_ps=0.2)
    assert data.to_si(p) == pytest.approx(0.21)
    (re,) = data.select(data.load("schuabb2025_hwt8_dns"), "unit_reynolds_number")
    assert data.to_si(re) == pytest.approx(12.2e6)
    (rng,) = data.select(data.load("larc20_mach6_cone"), "transition_onset_x",
                         unit_reynolds_number_1e6_per_m=16.6)
    assert data.to_si(rng, "range") == (None, pytest.approx(0.222))


def test_schuabb_table1_matches_mean_flow_test_constants():
    # tests/test_meanflow.py hard-codes Table 1; keep the two in step.
    ds = data.load("schuabb2025_hwt8_dns")
    v = {r["id"]: r["value"] for r in ds["records"]}
    assert (v["table1/M1"], v["table1/p1"], v["table1/T1"]) == (8.08, 448.80, 43.90)
    assert (v["table1/M2"], v["table1/p2"], v["table1/T2"]) == (7.07, 1010.02, 56.14)
