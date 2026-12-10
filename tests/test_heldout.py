"""Standard held-out set (src/turbmom/heldout.py): Result 61's definitions, targets and numbers."""
import json
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import heldout as H, unify  # noqa: E402

R61 = json.loads((ROOT / "validation" / "turbmom_unify_r61.json").read_text())
BETA = 0.3906038890506286                       # scorecard model 'r61'


def test_flags_from_r61_numbers():
    """The four tests applied to Result 61's published numbers give its published flags."""
    S, P = R61["S"], R61["prof"]
    f = {**H.test_a(P["round jet"]), **H.test_b(P["plane wake"], S["plane wake"]),
         **H.test_c(R61["ml"]["0.9|9601"]["rm"]), **H.test_d(S["round wake"], S["plane wake"])}
    assert f == R61["held_out"]
    assert H.ML_N[0.9][-1] == 9601 and H.S_HCG == 0.094 and set(H.TARGETS) == set(f)


def test_model_mapping_r61():
    b, sym, ml = H.unify_kwargs("r61")
    assert b == BETA
    assert sym == dict(tau_ref="work", r60=True, W_measure="geometric", axis="production")
    assert ml == dict(tau_ref="work", r60=False)        # geometric W: Result 52's mixing layer, as Result 61's script
    with pytest.raises(NotImplementedError):
        H.unify_kwargs("principle")


@pytest.mark.parametrize("rr", [0.0, 0.9])
def test_mixing_layer_r61_coarse(rr):
    """Result 61's mixing layer at n 1201 (about 1 s): S and r_m as published."""
    q = H.ml_metrics(unify.mixing_layer(BETA, rr, n=1201, r60=False), rr)
    ref = R61["ml"][f"{rr}|1201"]
    for k in ("S", "rm", "dm_D", "dw_dm"):
        assert q[k] == pytest.approx(ref[k], rel=1e-6)


def test_committed_heldout_log_reproduces_r61():
    """validation/turbmom_heldout_r61.py (verify_logs reproduces its log) agrees with Result 61 on every number."""
    j = json.loads((ROOT / "validation" / "turbmom_heldout_r61.json").read_text())
    assert j["differ"] == [] and j["compared"] >= 70
    assert j["flags"] == R61["held_out"]


@pytest.mark.skipif(os.environ.get("TURBMOM_SLOW") != "1", reason="about 25 min on 4 cores; TURBMOM_SLOW=1 to run")
def test_run_r61_full():
    out = H.run("r61")
    assert out["flags"] == R61["held_out"]
    for lab in ("round jet", "plane wake", "round wake"):
        assert out["S"][lab] == pytest.approx(R61["S"][lab], rel=1e-2)
    assert out["ml"]["0.9|9601"]["rm"] == pytest.approx(R61["ml"]["0.9|9601"]["rm"], rel=1e-2)
