"""The row guard on made-up rows; the real file is only checked for being readable."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_row_guard as G  # noqa: E402

MADE_UP = [
    ("channel", dict(Re_tau=700.0)), ("open_channel", dict(Re_b=9000.0)), ("pipe", dict(Re_b=30000.0)), ("couette", dict(Re_c=2000.0)),
    ("annulus_axial", dict(alpha=0.985, R_b=6000.0)), ("rotating_channel", dict(Re_b=7000.0, Ro=0.6)),
    ("couette_poiseuille", dict(Re_Uw_h_over_nu=1000.0, P=0.004)), ("rough_wall_transitional", dict(Re_tau=2000.0, k_s_over_delta=0.002)),
    ("injection_suction", dict(secret_name=123.456)), ("compressible_channel", dict(M_b=0.01, Re_b=50000.0)),
]


@pytest.fixture
def path(tmp_path):
    p = tmp_path / "rows.json"
    p.write_text(json.dumps(dict(wall=[dict(flow=f, inputs=c) for f, c in MADE_UP])))
    return p


@pytest.fixture
def lines():
    return []


def guard(path, lines, **kw):
    return G.RowGuard("test", rows=path, log=lines.append, **kw)


def test_stops_before_the_solve_on_an_input(path, lines):
    with pytest.raises(G.NearRow, match="channel row 0"):
        with guard(path, lines).solve("plane", Re_tau=710):
            raise AssertionError("the solve was reached")


def test_an_open_channel_twin_shows_only_in_the_outcome(path, lines):
    g = guard(path, lines)
    with pytest.raises(G.NearRow, match="open_channel row 1"):
        with g.solve("plane", Re_tau=500) as s:
            s.result(Re_b=9100)
    assert "STOPPED after" in lines[-1]


def test_just_outside_the_limit_is_clear(path, lines):
    g = guard(path, lines)
    with g.solve("plane", Re_tau=700 * 1.021) as s:
        s.result(Re_b=9000 * 1.03)
    g.close()
    assert "1 solves compared" in lines[-1]


@pytest.mark.parametrize("problem,inputs,out,row", [
    ("rotating_channel", dict(Re_b=9000, Ro=0.0), {}, "open_channel row 1"),
    ("rotating_channel", dict(Re_b=7050, Ro=0.605), {}, "rotating_channel row 5"),
    ("rotating_pipe", dict(Re_b=30000, N=0.0), {}, "pipe row 2"),
    ("compressible_channel", dict(M_b=0.0, Re_b=18000), {}, "open_channel row 1"),
    ("plane", dict(Re_b=3000), {}, "annulus_axial row 4"),
    ("plane", dict(Re_b=25000), {}, "compressible_channel row 9"),
    ("plane", dict(Re_tau=2000), {}, "rough_wall_transitional row 7"),
    ("couette_poiseuille", dict(Re_d=8000, G=0.0), {}, "couette row 3"),
    ("couette_poiseuille", dict(Re_d=4000, G=0.002), {}, "couette_poiseuille row 6"),
])
def test_twins_under_other_names(path, lines, problem, inputs, out, row):
    with pytest.raises(G.NearRow, match=row):
        with guard(path, lines).solve(problem, **inputs) as s:
            s.result(**out)


def test_one_equal_number_of_two_is_no_twin(path, lines):
    with guard(path, lines).solve("rotating_channel", Re_b=7000, Ro=1.2) as s:
        s.result()


def test_declared_twin_is_logged_and_passes_but_only_that_row(path, lines):
    g = guard(path, lines, declared={1: "calibration channel, Re_tau 480"})
    assert "DECLARED IN ADVANCE: open_channel row 1" in lines[0]
    with g.solve("plane", Re_tau=480) as s:
        s.result(Re_b=9000)
    assert "declared in advance" in lines[-1]
    with pytest.raises(G.NearRow, match="channel row 0"):
        with g.solve("plane", Re_tau=700):
            pass
    g.close()
    assert "row 1 1 times" in lines[-1]


def test_nothing_about_the_closed_flow_is_said(path, lines):
    g = guard(path, lines)
    with pytest.raises(G.NearRow) as near:
        with g.solve("closed flow", secret_name=123.0):
            pass
    with pytest.raises(G.Incomplete) as less:
        with g.solve("closed flow", other=1.0) as s:
            s.result()
    with g.solve("closed flow", secret_name=500.0) as s:
        s.result()
    said = "\n".join(lines) + str(near.value) + str(less.value)
    assert "closed flow" in said
    assert not any(word in said for word in ("secret", "123", "500", "injection", "row 8"))
    with pytest.raises(ValueError):
        guard(path, lines, declared={8: "x"})


def test_a_solve_that_cannot_be_compared_is_refused(path, lines):
    g = guard(path, lines)
    with pytest.raises(G.Incomplete, match="Re_b"):
        with g.solve("plane", Re_tau=500) as s:
            s.result()
    with pytest.raises(G.Incomplete, match="without result"):
        with g.solve("plane", Re_tau=500):
            pass
    with pytest.raises(G.Incomplete):
        with g.solve("plane", Re_tau=500) as s:
            s.result(Re_b=float("nan"))
    with pytest.raises(ValueError, match="unknown numbers"):
        with g.solve("plane", Re=500):
            pass
    with pytest.raises(ValueError, match="unknown problem"):
        g.solve("channel", Re_tau=500)


def test_failed_solves_are_counted(path, lines):
    g = guard(path, lines)
    with g.solve("plane", Re_tau=500) as s:
        s.failed("no convergence")
    with pytest.raises(ZeroDivisionError):
        with g.solve("plane", Re_tau=500):
            1 / 0
    g.close()
    assert "2 solves compared, 2 of them without a result" in lines[-1]


def test_an_unknown_kind_of_row_stops_everything(tmp_path):
    p = tmp_path / "rows.json"
    p.write_text(json.dumps(dict(wall=[dict(flow="new_flow", inputs=dict(x=1.0))])))
    with pytest.raises(G.Incomplete, match="new_flow row 0"):
        G.read_rows(p)


def test_every_frozen_row_is_placed_and_stops_its_own_inputs():
    rows = G.read_rows()
    assert len(rows) == len(json.loads(G.ROWS.read_text())["wall"])
    g = G.RowGuard("own inputs", log=lambda line: None)
    for i, flow, sides in rows:
        with pytest.raises(G.NearRow):
            g._compare(*sides[0], "before")


def test_same_cases_as_the_solvers_row_map():
    """gap, viscosity and pressure gradient of the Couette-Poiseuille conversions, from the case set-up of the solver itself"""
    sys.path.insert(0, str(ROOT / "src"))
    from turbmom import b1d
    for case, c in ((dict(flow="cp_kkh", Re_w=3000.0, P=0.004), dict(Uw_delta_over_nu=3000.0, minus_dP_dx_delta_over_rhoUw2=0.004)),
                    (dict(flow="cp_cpqs", Re=3000.0, P=0.004), dict(Re_Uw_h_over_nu=3000.0, P=0.004)),
                    (dict(flow="cp_flowrate", Re_q=5000.0, Re_w=4000.0), dict(Re_q=5000.0, Re_w=4000.0))):
        su = b1d.setup(case)
        got = G.ROW_KINDS[("couette_poiseuille", " ".join(sorted(c)))][1](c)
        gap, speed = su.x1 - su.x0, abs(su.ubc[1] - su.ubc[0])
        assert got["Re_d"] == pytest.approx(speed * gap / su.nu)
        if "G" in got:
            assert got["G"] == pytest.approx(su.G * gap / speed**2)


def test_a_single_cylinder_has_no_row_but_its_flat_limit_is_a_channel(path, lines):
    """no scored row is a cylinder with a stress-free outer edge; with a radius far above the layer it is an open channel"""
    assert G.faces("cylinder", dict(a_plus=20.0, delta_over_a=11.0)) == [("cylinder", dict(a_plus=20.0, delta_over_a=11.0))]
    assert G.faces("cylinder", dict(a_plus=1e5, delta_over_a=0.01))[1] == ("plane", dict(Re_tau=1000.0))
    g = G.RowGuard("cylinder", rows=path, log=lines.append)
    with g.solve("cylinder", a_plus=20.0, delta_over_a=11.0) as s:
        s.result(Re_tau=220.0)
    assert "no comparable row" in lines[-1]
