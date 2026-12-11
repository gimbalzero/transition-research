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


# ---- row cache, mixing-layer convergence option, unconverged-solve report (infrastructure, 2026-12-10)
def test_relevant_options_axis_only_axisymmetric():
    m = SC.resolve("r61"); m2 = dict(m, axis="none")
    for kind, case in (("sim", "plane_jet"), ("sim", "plane_wake"), ("parallel", "channel550"), ("zpg", None),
                       ("apg", "b1n"), ("mix", 0.6), ("walljet", None), ("kkh", "CP1")):
        assert SC.row_key(m, kind, case, SC.FULL) == SC.row_key(m2, kind, case, SC.FULL), (kind, case)
    assert SC.row_key(m, "sim", "round_jet", SC.FULL) != SC.row_key(m2, "sim", "round_jet", SC.FULL)
    assert SC.row_key(m, "sim", "plane_jet", SC.FULL) != SC.row_key(dict(m, beta=0.4), "sim", "plane_jet", SC.FULL)
    # Result 60 vs 61 share the parallel rows (only r60 acts there)
    assert SC.row_key(SC.resolve("r60"), "parallel", "pipe496", SC.FULL) == SC.row_key(m, "parallel", "pipe496", SC.FULL)
    assert SC.row_key(_const, "parallel", "pipe496", SC.FULL) is None          # callables are never cached
    # cfg entries a job does not read do not change its key; ones it reads do
    assert SC.row_key(m, "zpg", None, SC.FULL) == SC.row_key(m, "zpg", None, dict(SC.FULL, mix_n=4801, par=()))
    assert SC.row_key(m, "zpg", None, SC.FULL) != SC.row_key(m, "zpg", None, dict(SC.FULL, zpg_dx=0.01))


def test_code_fingerprint_follows_imports(monkeypatch):
    assert "principle" in SC._module_closure(("unify",)) and "sigma" not in SC._module_closure(("unify",))
    a = SC.code_fingerprint("r52", "sim")
    real = SC._hash_file
    monkeypatch.setattr(SC, "_hash_file", lambda p: "changed" if p.name == "unify.py" else real(p))
    assert SC.code_fingerprint("r52", "sim") != a                    # unify.py edited: similarity rows re-run
    assert SC.code_fingerprint("r52", "kkh") == SC.code_fingerprint("r52", "kkh")


def test_row_cache_reuse_and_bypass(tmp_path, monkeypatch):
    cfg = dict(ONLY, par=("channel550",))
    p = tmp_path / "rows.json"
    a = SC.score("principle", "fast", cfg=cfg, processes=1, row_cache=p)
    assert SC.LAST_RUN["run"] == 1 and SC.LAST_RUN["reused"] == 0 and p.exists()
    b = SC.score("principle", "fast", cfg=cfg, processes=1, row_cache=p)
    assert SC.LAST_RUN["run"] == 0 and SC.LAST_RUN["reused"] == 1
    assert a["values"] == b["values"] and b["raw"]["parallel|channel550"]["_cached"]
    SC.score("principle", "fast", cfg=cfg, processes=1)                 # opt-in: no row_cache, no reuse
    assert SC.LAST_RUN["run"] == 1
    monkeypatch.setenv("UNIFY_FRESH", "1")
    SC.score("principle", "fast", cfg=cfg, processes=1, row_cache=p)   # verify_logs: always solve
    assert SC.LAST_RUN["run"] == 1 and SC.LAST_RUN["row_cache"] is None


def test_mix_conv_richardson_and_jobs():
    J = SC.jobs(dict(SC.FULL, **SC.MIX_CONV))
    assert [j for j in J if j[0] == "mix"] == [] and ("mixn", (0.6, 4801)) in J and ("mixn", (0.0, 2401)) in J
    assert SC.MODES["full"] is SC.FULL and "mix_conv" not in SC.FULL               # published table unchanged
    qs = [dict(S=0.0613, n=2401, p=1, conv=True), dict(S=0.0562, n=4801, p=1, conv=True)]
    x = SC.richardson(qs)
    assert x["S"] == pytest.approx(2 * 0.0562 - 0.0613) and x["spread"] == pytest.approx(0.0562 / 0.0613 - 1)
    V = SC.values({("mixn", (0.6, 2401)): qs[0], ("mixn", (0.6, 4801)): qs[1]})
    assert V["S:mix0.6"][0] == pytest.approx(2 * 0.0562 - 0.0613)


def test_unconverged_report():
    r = SC._result("x", "fast", {}, {("sim", "plane_wake"): dict(S=0.0663, conv=False, S_min=0.0660, S_max=0.0666, n_last=10),
                                     ("sim", "plane_jet"): dict(S=0.105, conv=True)})
    L = SC.unconverged(r)
    assert len(L) == 1 and "sim|plane_wake" in L[0] and "0.06600 to 0.06660" in L[0]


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


def test_row_cache_bit_identical_and_invalidated(tmp_path, monkeypatch):
    """Parent's accuracy guard: a cached row equals the fresh row bit for bit; editing any source file the row's
    solver imports, or an option acting on the row, makes it re-solve."""
    cfg = dict(ONLY, par=("channel550",), kkh=("CP1",))
    p = tmp_path / "rows.json"
    fresh = SC.score("r61", "fast", cfg=cfg, processes=1)                         # no cache
    SC.score("r61", "fast", cfg=cfg, processes=1, row_cache=p)                    # fill
    cached = SC.score("r61", "fast", cfg=cfg, processes=1, row_cache=p)
    assert SC.LAST_RUN["reused"] == 2 and SC.LAST_RUN["run"] == 0
    for k in ("parallel|channel550", "kkh|CP1"):
        a, b = fresh["raw"][k], cached["raw"][k]
        assert {x: v for x, v in a.items() if x != "_sec"} == {x: v for x, v in b.items() if x not in ("_sec", "_cached")}
    assert fresh["values"] == cached["values"]
    # every module the parallel row imports, edited in turn: the row re-solves
    for mod in SC._module_closure(SC._ROOTS["r52"]["parallel"]):
        real = SC._hash_file
        monkeypatch.setattr(SC, "_hash_file", lambda q, mod=mod, real=real: "edited" if q.name == f"{mod}.py" else real(q))
        SC.score("r61", "fast", cfg=dict(ONLY, par=("channel550",)), processes=1, row_cache=p)
        assert SC.LAST_RUN["run"] == 1, mod
        monkeypatch.setattr(SC, "_hash_file", real)
    # the harness's job code is part of the key too
    monkeypatch.setattr(SC, "_HARNESS", SC._HARNESS + ("_row_cache_path",))
    SC.score("r61", "fast", cfg=dict(ONLY, par=("channel550",)), processes=1, row_cache=p)
    assert SC.LAST_RUN["run"] == 1
    monkeypatch.undo()
    # an option acting on the parallel row (r60) re-solves it; one that does not (axis, beta) reuses it
    SC.score(dict(SC.MODELS["r61"], axis="none", beta=0.5), "fast", cfg=dict(ONLY, par=("channel550",)), processes=1, row_cache=p)
    assert SC.LAST_RUN["reused"] == 1
    SC.score(dict(SC.MODELS["r61"], r60=False), "fast", cfg=dict(ONLY, par=("channel550",)), processes=1, row_cache=p)
    assert SC.LAST_RUN["run"] == 1


def test_nut_option_keys():
    m = SC.resolve("r63"); m61 = SC.resolve("r61")
    assert SC.row_key(m, "sim", "plane_jet", SC.FULL) != SC.row_key(m61, "sim", "plane_jet", SC.FULL)
    assert SC.row_key(m, "walljet", None, SC.FULL) != SC.row_key(m61, "walljet", None, SC.FULL)
    assert SC.row_key(m, "zpg", None, SC.FULL) == SC.row_key(m61, "zpg", None, SC.FULL)    # bl.march takes no nut


# ------------------------------------------------------------------------------------------------
# K-series rows and paths (infra task reports/turbmom_ops/infra_scorecard_baselines.md)
# ------------------------------------------------------------------------------------------------
def test_rows_k_opt_in():
    """The K-series rows are a separate list: ROWS, GROUPS and the default tables are unchanged."""
    assert len(SC.ROWS) == 74 and not set(SC.ROW) & set(SC.ROW_K)
    assert [r.key for r in SC.ROWS_K] == ["bhi:cf:15000", "bhi:cf:27000", "bhi:cf:50000", "bhi:H:15000", "bhi:H:27000",
                                          "bhi:H:50000", "rm:mix0.6", "rm:mix0.9"]
    assert SC.ROWS_ALL == SC.ROWS + SC.ROWS_K
    raw = {("zpghi", None): dict(Re_theta=[15000, 27000, 50000], cf_err=[0.01, -0.02, 0.0], H_err=[0.0, 0.03, 0.0]),
           ("mix", 0.6): dict(S=0.07, rm=0.015, conv=True)}
    V = SC.values(raw)
    assert V["bhi:cf:27000"][0] == pytest.approx(-2.0) and V["rm:mix0.6"][0] == 0.015
    T = {t["row"].key: t for t in SC.table(V, SC.ROWS_ALL)}
    assert T["bhi:cf:15000"]["passed"] and not T["bhi:cf:27000"]["passed"] and not T["bhi:H:27000"]["passed"]
    assert T["rm:mix0.6"]["passed"] and T["S:mix0.6"]["passed"]
    assert len(SC.table(V)) == 74                                             # default row list
    r = SC._result("x", "full", {}, raw)
    assert SC.markdown({"x": r}).count("\n") == len(SC.GROUPS) + 2
    assert "rm:mix0.6" not in SC.jobs(SC.FULL) and ("zpghi", None) not in SC.jobs(SC.FULL)
    assert ("zpghi", None) in SC.jobs(dict(SC.FULL, zpghi=True))


def test_parallel_grid_option_default_identical():
    """cfg par_n absent = the unchanged default grids (600 for the principle, komega's own 400)."""
    m = SC.resolve("principle")
    assert SC._job(m, "parallel", "channel550", dict(SC.FULL)) == SC._job(m, "parallel", "channel550", dict(SC.FULL, par_n=600))
    k = SC.resolve("komega")
    assert SC._job(k, "parallel", "channel550", dict(SC.FULL)) == SC._job(k, "parallel", "channel550", dict(SC.FULL, par_n=400))


def test_kl_ducts_reproduce_results_96_97():
    """K1 (R96 ducts json), K2 c 1.0 (R97 ducts json, both readings) and the R74 constants (D7, R94) channel 550:
    bulk-velocity errors converted to drag errors."""
    drag = lambda e_ub: (1 + e_ub / 100) ** -2 - 1
    cfg = dict(SC.FULL, **SC.KL_CFG)
    v = lambda m: SC._job(m, "parallel", "channel550", cfg)["err"]
    assert v(SC.resolve("k1")) == pytest.approx(drag(3.8996557018092792), abs=1e-6)
    assert v(SC.k2(1.0)) == pytest.approx(drag(6.862143171427326), abs=1e-6)
    assert v(SC.k2(1.0, damped=True)) == pytest.approx(drag(1.4170203447896101), abs=1e-6)
    assert v(SC.resolve("r74")) == pytest.approx(drag(0.91), abs=2e-4)
    assert SC._job(SC.k2(1.0), "parallel", "couette509", cfg) is None              # cpflow has no share option
    assert SC._job(SC.k2(1.0), "kkh", "CP1", cfg) is None


def test_kl_shared_jobs_run_once():
    """K2 at two caps shares its free-shear jobs (the cap acts only on walls): one similarity solve."""
    cfg = dict(ONLY, sim=("plane_wake",), kl_sim_n=401)
    res = SC.score_many({"a": SC.k2(1.0), "b": SC.k2(1.65)}, "full", cfg=cfg, processes=1, rows=SC.ROWS_ALL)
    assert SC.LAST_RUN["run"] == 1
    assert res["a"]["values"]["S:plane_wake"] == res["b"]["values"]["S:plane_wake"]
