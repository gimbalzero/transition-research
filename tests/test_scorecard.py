"""Shared unified scorecard (src/turbmom/scorecard.py): row list, scoring logic and the fast mode."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import scorecard as SC  # noqa: E402

ONLY = dict(par=(), kkh=(), zpg=False, apg=(), sim=(), wake_march=False, mix=(), walljet=False)


def test_rows():
    keys = [r.key for r in SC.ROWS]
    assert len(keys) == len(set(keys)) == 74
    assert all(r.lo < r.hi for r in SC.ROWS)
    assert sum(k.startswith("par:") for k in keys) == 23
    assert sum(k.startswith("zpg:") for k in keys) == 9
    assert sum(k.startswith("apg:") for k in keys) == 25
    assert (SC.ROW["S:plane_wake"].lo, SC.ROW["S:plane_wake"].hi) == (0.060, 0.105)       # Result 55
    assert (SC.ROW["ratio:wake_jet"].lo, SC.ROW["ratio:wake_jet"].hi) == (0.55, 1.05)
    assert (SC.ROW["ratio:round_plane"].lo, SC.ROW["ratio:round_plane"].hi) == (0.82, 1.0)
    assert set(SC.MODELS) >= {"principle", "r52", "r53", "r54", "r56", "komega"}


def test_values_and_pass():
    raw = {("parallel", "channel550"): dict(err=-0.017), ("parallel", "couette509"): dict(err=-0.07),
           ("sim", "plane_jet"): dict(S=0.105, conv=True), ("sim", "plane_wake"): dict(S=0.07, conv=False),
           ("sim", "round_jet"): dict(error="boom"), ("walljet", None): dict(S=0.075, ym=0.12)}
    T = {t["row"].key: t for t in SC.table(SC.values(raw))}
    assert T["par:channel550"]["passed"] and not T["par:couette509"]["passed"]
    assert T["S:plane_jet"]["passed"] and T["S:wall_jet"]["passed"] and not T["ym:wall_jet"]["passed"]
    assert T["S:plane_wake"]["note"] == "stop test not met"
    assert np.isnan(T["S:round_jet"]["value"]) and T["S:round_jet"]["note"].startswith("ERROR")
    assert T["ratio:wake_jet"]["value"] == pytest.approx(0.07 / 0.105) and T["ratio:wake_jet"]["passed"]
    assert T["par:pipe496"]["value"] is None and T["par:pipe496"]["passed"] is None


def _const(kind, case, cfg):                     # a callable model, scored on the same rows
    return dict(err=0.01) if kind == "parallel" else None


def test_callable_model():
    r = SC.score(_const, "fast", processes=1, cfg=dict(ONLY, par=("channel550", "pipe1132")))
    assert r["values"]["par:pipe1132"][0] == pytest.approx(1.0) and r["passed"] == r["scored"] == 2


def test_fast_principle():
    """The whole fast mode for the principle; numbers are the published ones where the fast grid is the full one."""
    r = SC.score("principle", "fast")
    v = {k: x[0] for k, x in r["values"].items()}
    assert v["par:channel550"] == pytest.approx(-1.67, abs=0.05)          # Result 50 log: -1.7%
    assert abs(v["kkh:CP1:fixed"]) < 0.5 and abs(v["kkh:CP1:moving"]) < 0.5            # Result 50: -0.1 / +0.1%
    assert v["S:plane_jet"] == pytest.approx(0.1814, rel=0.02)              # Result 18/50: 0.181
    assert v["S:plane_wake"] == pytest.approx(0.0695, rel=0.02)
    assert v["ratio:wake_jet"] == pytest.approx(0.38, abs=0.02)
    assert 0.05 < v["S:mix0.6"] < 0.07 and 0.06 < v["S:wall_jet"] < 0.08
    assert all(np.isfinite(x) for x in v.values())
    assert r["scored"] >= 18 and 0 < r["passed"] < r["scored"]
    md = SC.markdown({"Principle": r})
    assert md.count("\n") == len(SC.GROUPS) + 2 and "rows passed" in md


def test_options_dict_equals_named_model():
    cfg = dict(ONLY, par=("channel550", "couette509"))
    a = SC.score("principle", "fast", cfg=cfg, processes=1)["values"]
    b = SC.score(dict(closure="principle"), "fast", cfg=cfg, processes=1)["values"]
    assert a == b


def test_fast_other_paths():
    """One cheap row on each other code path: Results 52 and 56 (identity with the principle), 53/54, k-omega."""
    cfg = dict(ONLY, par=("channel550",))
    res = SC.score_many({m: m for m in ("principle", "r52", "r53", "r54", "r56", "komega")}, "fast", cfg=cfg)
    v = {m: res[m]["values"]["par:channel550"][0] for m in res}
    assert v["r52"] == pytest.approx(v["principle"], abs=1e-9)
    assert v["r56"] == pytest.approx(v["principle"], abs=1e-9)                    # Result 56: limit silent in the channel
    assert v["r53"] == pytest.approx(-1.2, abs=0.1) and v["r54"] == pytest.approx(-1.2, abs=0.1)   # Results 53/54 logs
    assert v["komega"] == pytest.approx(-0.5, abs=0.1)                                               # Result 50 log


def test_r61_model_and_round_wake_identity():
    """Result 61: model 'r61' resolves on the r52 path; the new 'round_wake' similarity kind differs from the plane
    wake only through geometry, so with q = 0 and no r weighting (r60=False) it is the plane wake exactly."""
    from turbmom import unify
    m = SC.resolve("r61")
    assert m["path"] == "r52" and m["geometric"] and m["axis"] == "production" and m["r60"]
    kw = dict(iters=8, relax=0.2, max_step=4e-3, nxi=2000)
    a = unify.symmetric("plane_wake", 0.3906, **kw)
    b = unify.symmetric("round_wake", 0.3906, q=0.0, **kw)
    assert b["S"] == pytest.approx(a["S"], rel=1e-12)


def test_r62_round_wake_transported_identity(monkeypatch):
    """Result 62: sigma.similarity('round_wake') differs from the plane wake only through the axisymmetric metric,
    a = 3 and the exponents; with the plane wake's substituted it reproduces the plane wake bit for bit (sigma and SA);
    likewise freeshear.symmetric_history."""
    from turbmom import sigma as SG, freeshear as FS
    kw = dict(n=201, iters=6)
    a = SG.similarity("plane_wake", closure="sigma", C=0.1, **kw)
    a2 = SG.similarity("plane_wake", closure="sa", inner=2, relax=0.2, **kw)
    monkeypatch.setitem(SG._EXP, "round_wake", dict(SG._EXP["plane_wake"]))
    monkeypatch.setitem(SG._WAKE_A, "round_wake", 2.0)
    monkeypatch.setattr(SG, "_AXI", ("round_jet",))
    b = SG.similarity("round_wake", closure="sigma", C=0.1, **kw)
    b2 = SG.similarity("round_wake", closure="sa", inner=2, relax=0.2, **kw)
    assert b["S"] == a["S"] and b2["S"] == a2["S"]
    h = FS.symmetric_history("plane_wake", hist="sigma", lam=7.36, iters=3, h=4e-3)
    # a = 3 n with n = -2/3 equals the plane wake's 2 n with n = -1
    monkeypatch.setattr(FS, "_hist_n", lambda k, hh: (-2.0 / 3.0) if k == "round_wake" else -1.0)
    g = FS.symmetric_history("round_wake", hist="sigma", lam=7.36, iters=3, h=4e-3)
    assert g["S"] == pytest.approx(h["S"], rel=1e-12)


def test_r63_region_nut_matches_closed_form():
    """Result 63: model 'r63' resolves on the r52 path with nut='region'; the uniform-nu plane wake is the Gaussian,
    so S = 2 ln2 nu_hat exactly, and its S agrees with the closed-form screen (validation/turbmom_unify_r63_screen.py)."""
    from turbmom import unify
    m = SC.resolve("r63")
    assert m["path"] == "r52" and m["nut"] == "region"
    r = unify.symmetric("plane_wake", m["beta"], r60=True, W_measure="geometric", axis="production", nut="region",
                        relax=0.5, iters=200, max_step=5e-3, nxi=3000)
    assert abs(r["S"] / (2 * np.log(2) * r["c_nu"] * np.sqrt(r["S"])) - 1) < 2e-3
    assert abs(r["S"] / 0.2397 - 1) < 0.02
