"""Result 106 numerics options: off by default, and recording never changes a number.

Each scored solver is run small with the numerics state at its defaults and again with recording on (and with a cap
multiplier of 1): the outputs must be bit-identical in the same process.  The cap multiplier must reach the solver
(recorded cap = default x multiplier), and the scorecard's new cfg keys must reach the grids.
"""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import numerics as NUM, rans1d, komega, sa, sigma as SG, bl, klbl, klwidth, cpflow, unify, scorecard as SC  # noqa: E402


def _same(a, b):
    if isinstance(a, dict):
        return all(_same(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(_same(x, y) for x, y in zip(a, b))
    if isinstance(a, np.ndarray):
        return a.shape == b.shape and np.array_equal(a, b, equal_nan=True)
    if isinstance(a, float):
        return a == b or (a != a and b != b)
    return True


CASES = {
    "rans1d": lambda: rans1d.solve(unify.closure_parallel_r60({"q": 0.3524}), "channel", 550.0, yp=rans1d.grid(550.0, n=200)),
    "komega": lambda: komega.solve("channel", 550.0, yp=rans1d.grid(550.0, n=150), model="2006"),
    "sa": lambda: sa.solve("pipe", 500.0, yp=rans1d.grid(500.0, n=150), iters=400000),
    "sigma.parallel": lambda: SG.parallel(rans1d.grid(550.0, n=200), 1 - rans1d.grid(550.0, n=200) / 550.0, 1.0,
                                          "symmetry", None, closure="principle"),
    "parallel_komega": lambda: SG.parallel_komega(1 - np.cos(np.pi * np.linspace(0, 1, 201)),
                                                  4e-3 - 4.34e-3 * (1 - np.cos(np.pi * np.linspace(0, 1, 201))), 1 / 1800.0,
                                                  "wall", iters=40000, tol=1e-9),
    "similarity": lambda: SG.similarity("round_jet", closure="principle", n=201, iters=30),
    "similarity_kw": lambda: SG.similarity("plane_wake", closure="komega", n=201, iters=20),
    "mixing_layer_kl": lambda: SG.mixing_layer_kl(dict(C=0.1374, CD=0.8371), r=0.6, n=201),
    "march": lambda: SG.march(np.linspace(-1, 1, 201) * 0.6, 0.6 + 0.4 * 0.5 * (1 + np.tanh(np.linspace(-1, 1, 201) * 0.6 / 0.05)),
                              1e12, "stream", 1.0, U_lo=0.6, nu=1e-7, dx_frac=0.04, remesh=True, umin_rel=1e-2,
                              closure="principle", stop=lambda q: q is not None and q["x"] > 5.0),
    "symmetric": lambda: unify.symmetric("plane_wake", 0.39, iters=4, nxi=1500),
    "mixing_layer": lambda: unify.mixing_layer(0.39, 0.6, n=201, iters=3000),
    "klwidth": lambda: klwidth.solve("channel", 550.0, "tau", n=200, form="d7", nexp=2.0),
    "cpflow": lambda: cpflow.solve(Re=500.0, mode="tau", T1=1.0, G=0.0, U0=0, n=200, ret=500.0),
}


@pytest.mark.parametrize("name", sorted(CASES))
def test_recording_is_bit_identical(name):
    NUM.reset()
    a = CASES[name]()
    NUM.reset(record=True, mult={k: 1 for k in ("rans1d.solve", "komega.solve", "sa.solve", "sigma.parallel")})
    b = CASES[name]()
    rec, _ = NUM.collect()
    NUM.reset()
    assert _same(a, b)
    assert rec, "no loop recorded"


def test_bl_march_and_edge_option():
    y = bl.make_grid(n=120)
    u0 = np.clip(y / 800.0, 0, 1) ** (1 / 7); nut0 = np.zeros_like(y)
    kw = dict(cap=1.1, kappa=0.41, A=26.0, p=2 / 3, s=0.5)
    NUM.reset()
    a = bl.march(u0, nut0, y, 900.0, closure="stress_length", closure_kw=kw, dx_frac=0.1)
    NUM.reset(record=True)
    b = bl.march(u0, nut0, y, 900.0, closure="stress_length", closure_kw=kw, dx_frac=0.1)
    rec, _ = NUM.collect(); NUM.reset()
    assert _same(a["cf"], b["cf"]) and rec[0]["edge"] == "node" and rec[0]["n_y"] == 120
    c = bl.march(u0, nut0, y, 900.0, closure="stress_length", closure_kw=dict(kw, edge="interp"), dx_frac=0.1)
    assert not np.array_equal(a["cf"], c["cf"])                  # the option reaches the edge cap


def test_cap_multiplier_reaches_solver():
    NUM.reset(record=True, mult={"sigma.similarity": 10, "brentq": 10})
    SG.similarity("plane_jet", closure="principle", n=101, iters=3)
    unify.symmetric("plane_jet", 0.39, iters=1, nxi=500)
    rec, _ = NUM.collect(); NUM.reset()
    caps = {r["loop"]: r["cap"] for r in rec}
    assert caps["sigma.similarity"] == 30 and caps["brentq"] == 1000 and caps["unify.symmetric"] == 1
    assert NUM.cap("sigma.similarity", 3) == 3                    # reset: defaults again


def test_warm_start_and_save():
    NUM.reset(save=True)
    a = rans1d.solve(unify.closure_parallel_r60({"q": 0.3524}), "channel", 550.0, yp=rans1d.grid(550.0, n=200))
    _, st = NUM.collect()
    NUM.reset(record=True, init={"rans1d.solve": st["rans1d.solve"]})
    b = rans1d.solve(unify.closure_parallel_r60({"q": 0.3524}), "channel", 550.0, yp=rans1d.grid(550.0, n=200))
    rec, _ = NUM.collect(); NUM.reset()
    assert rec[0]["warm"] and rec[0]["it_max"] <= 2 and abs(b["Ub"] / a["Ub"] - 1) < 1e-9


def test_scorecard_grid_options_reach_the_grids():
    cfg = dict(SC.FULL, **SC.KL_CFG)
    NUM.reset(record=True)
    SC._job(SC.resolve("komega"), "parallel", "channel550", dict(cfg, par_n_path={"komega": 199}, par_yp1={"komega": 0.025}))
    SC._job(SC.resolve("r61"), "parallel", "channel550", dict(cfg, par_n_path={"r52": 299}))
    rec, _ = NUM.collect(); NUM.reset()
    assert rec[0]["n_y"] == 200 and rec[0]["y1"] == 0.025 and rec[1]["n_y"] == 300
