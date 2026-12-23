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
    g.close(dropped="the test wanted it")
    assert "row 1 1 times" in lines[-1] and "1 STOPPED near a row: the test wanted it" in lines[-1]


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


# ---------------------------------------------------------------- what slipped by on 2026-12-23

def test_an_unknown_outcome_reads_cannot_tell_yet_and_never_clear(path, lines):
    """annulus with the pressure gradient given and the bulk velocity found"""
    g = guard(path, lines)
    with pytest.raises(G.NearRow, match="annulus_axial row 4"):
        with g.solve("annulus", own_term=True, alpha=0.985, Re_tau=150.0) as s:
            assert "CAN'T TELL YET" in lines[-1] and "annulus_axial row 4 (R_b unknown)" in lines[-1] and "clear" not in lines[-1]
            s.result(R_b=6050.0, Re_b=3025.0)
    with g.solve("annulus", own_term=True, alpha=0.5, Re_tau=150.0) as s:                 # another radius ratio: decided at once
        assert "clear" in lines[-1]
        s.result(R_b=6000.0, Re_b=3000.0)


def test_a_range_settles_it_and_an_outcome_outside_is_reported(path, lines):
    g = guard(path, lines)
    with g.solve("plane", Re_tau=500, expect=dict(Re_b=(9100, 9900))) as s:
        assert "CAN'T TELL YET: open_channel row 1 (Re_b unknown)" in lines[-1]
        s.result(Re_b=9500)
    with g.solve("plane", Re_tau=500, expect=dict(Re_b=(9400, 9900))) as s:
        assert "clear" in lines[-1]
        s.result(Re_b=9300)
    assert any("OUTSIDE the stated range" in ln for ln in lines)
    with pytest.raises(ValueError, match="range"):
        g.solve("plane", Re_tau=500, expect=dict(Re_b=(2, 1)))


def test_a_guess_given_as_an_input_is_pointed_out(path, lines):
    with guard(path, lines).solve("plane", Re_tau=500, Re_b=8000) as s:
        s.result(Re_b=9500)
    assert any("use expect=, not a guess" in ln for ln in lines)


def test_every_point_of_a_root_finder_is_compared(path, lines):
    """the end of a bracket lies on a row; start and answer don't"""
    from scipy.optimize import brentq
    computed = []

    def f(Re_tau):
        computed.append(Re_tau)
        return Re_tau - 620.0, dict(Re_b=18 * Re_tau)
    with pytest.raises(G.NearRow, match="channel row 0"):
        brentq(guard(path, lines).each("plane", f, "Re_tau"), 560, 705)
    assert 705 not in computed                                        # stopped before it was computed
    assert brentq(guard(path, lines).each("plane", f, "Re_tau"), 560, 660) == pytest.approx(620)


def test_a_law_without_a_pipe_term_is_the_channel_under_another_name(path, lines):
    g = guard(path, lines)
    with pytest.raises(G.NearRow, match="channel row 0"):
        with g.solve("pipe", Re_b=22000, Re_tau=700):
            raise AssertionError("the solve was reached")
    with pytest.raises(G.NearRow, match="open_channel row 1"):
        with g.solve("pipe", Re_b=22000, Re_tau=500) as s:
            s.result(plane_Re_b=9000)
    with g.solve("pipe", own_term=True, Re_b=22000, Re_tau=700) as s:
        s.result()
    with g.solve("pipe", Re_b=22000) as s:                            # nothing said, number missing: a line, no stop
        s.result()
    assert "CAN'T TELL as a plane" in lines[-1]
    with pytest.raises(G.Incomplete, match="plane_Re_b"):
        with g.solve("pipe", own_term=False, Re_b=22000) as s:
            s.result()


def test_the_wide_limit_of_the_annulus_is_a_pipe(path, lines):
    with pytest.raises(G.NearRow, match="pipe row 2"):
        with guard(path, lines).solve("annulus", own_term=True, alpha=0.01, R_b=15000):
            pass


def test_numbers_come_from_the_case_and_every_row_is_reached_that_way(path, lines):
    sys.path.insert(0, str(ROOT / "src"))
    from turbmom import b1d_rows_map as M
    rows = {i: sides[0] for i, _, sides in G.read_rows() if i is not None}
    frozen = json.loads(G.ROWS.read_text())["wall"]
    for i, (problem, numbers) in rows.items():
        if frozen[i]["flow"] == "rough_wall_transitional":
            continue                                                  # its case is built from the row's parameters, not from its inputs
        case = M.case_inputs(dict(case_inputs=frozen[i]["inputs"], flow=frozen[i]["flow"], quantity_group=""))
        name, convert = G.CASES[case["flow"]]
        assert name == problem and convert(case) == pytest.approx(numbers), (i, case)
    g = guard(path, lines)
    solved = []
    with pytest.raises(G.NearRow, match="channel row 0"):
        g.run(solved.append, dict(flow="channel", Re_tau=701.0), lambda got: {})
    assert not solved
    assert g.run(lambda case: 18.0, dict(flow="channel", Re_tau=600.0), lambda Ub: dict(Re_b=600 * Ub)) == 18.0
    with pytest.raises(ValueError, match="unknown here"):
        g.case(dict(flow="injection", Re_m=1.0))


def test_forced_channel(path, lines):
    """another flow from 4% on, on the average of |d|/t; below, a plain channel too, at any Re_tau"""
    g = guard(path, lines)
    force = lambda a: lambda eta: (1 - eta) * (1 + a * eta)             # smooth, one sign over the height
    for Re_tau in (150.0, 550.0, 5000.0):
        assert G.apart(force(0.0), Re_tau) == 0
        assert G.apart(force(0.3), Re_tau) == pytest.approx(G.apart(force(-0.3), Re_tau), rel=1e-9) == pytest.approx(3 * G.apart(force(0.1), Re_tau), rel=1e-9)
        assert G.apart(force(0.3), Re_tau, 1000) == pytest.approx(G.apart(force(0.3), Re_tau), rel=5e-3)      # converged far beyond what a limit of 4% needs
    two_signs = lambda eta: (1 - eta) * (1 + 0.5 * eta * (0.6 - eta))
    assert G.apart(two_signs, 550.0) > 0.01
    big, small = force(1.0), force(0.05)
    with g.solve("forced_channel", Re_tau=700.0, stress=big) as s:
        assert "another flow" in lines[-1]
        s.result(Re_b=12000.0)
    with pytest.raises(G.NearRow, match="channel row 0"):
        with g.solve("forced_channel", Re_tau=700.0, stress=small):
            pass
    with g.solve("forced_channel", Re_tau=550.0, stress=small) as s:
        assert "CAN'T TELL YET" in lines[-1]
        s.result(Re_b=9900.0)
    with pytest.raises(ValueError, match="stress"):
        g.solve("forced_channel", Re_tau=550.0)
    with pytest.raises(ValueError, match="stress\\(0\\)"):
        with g.solve("forced_channel", Re_tau=550.0, stress=lambda eta: 2 - eta):
            pass


# ---------------------------------------------------------------- a colleague's attempts to get past it, 2026-12-23

def test_1_a_forgotten_with_block(path, lines):
    g = guard(path, lines)
    with pytest.raises(G.NearRow):
        g.solve("plane", Re_tau=700)                                   # compared at once
    g.solve("plane", Re_tau=600)
    with pytest.raises(G.Incomplete, match="without a `with` block.*use check"):
        g.close()
    g.close(dropped="announced for planning, never run")


def test_2_a_swallowed_stop_shows_at_close(path, lines):
    g = guard(path, lines)
    with pytest.raises(G.NearRow):
        try:
            with g.solve("plane", Re_tau=600) as s:
                s.result(Re_b=9000)
        except RuntimeError:                                           # what a handler for solver failures looks like
            pass
    with pytest.raises(G.NearRow, match="1 solves were stopped"):
        g.close()


@pytest.mark.parametrize("problem, inputs, row", [
    ("rotating_channel", dict(Re_b=9000, Ro=0.6), "open_channel row 1"), ("rotating_pipe", dict(Re_b=30000, N=1.0), "pipe row 2"),
    ("curved_channel", dict(Re_b=18000, R=5.0), "open_channel row 1"), ("annulus", dict(alpha=0.5, R_b=18000), "open_channel row 1")])
def test_3_and_4_a_law_without_the_term_is_the_simpler_flow(path, lines, problem, inputs, row):
    with pytest.raises(G.NearRow, match=row + ".*say own_term=True"):          # the message names the honest way on
        guard(path, lines).solve(problem, **inputs)
    guard(path, lines).solve(problem, own_term=True, **inputs)


def test_4_a_pipe_is_never_clear_while_the_channel_is_open(path, lines):
    g = guard(path, lines)
    with g.solve("pipe", Re_b=22000) as s:
        assert "(as such)" in lines[-2] and "CAN'T TELL as a plane" in lines[-1]
        s.result()
    g.close()
    assert "1 NOT compared as a channel" in lines[-1]
    with pytest.raises(ValueError, match="say own_term"):
        g.run(lambda case: 1.0, dict(flow="pipe", Re_b=22000), lambda got: {})
    with pytest.raises(ValueError, match="say own_term"):
        g.each("annulus", None, "R_b", alpha=0.5)


def test_5_a_bulk_number_on_the_wrong_length(path, lines):
    with pytest.raises(G.NearRow, match="other length.*open_channel row 1"):
        guard(path, lines).solve("plane", Re_tau=500, Re_b=18000)
    with pytest.raises(G.NearRow, match="pipe row 2"):
        guard(path, lines).solve("pipe", own_term=True, Re_tau=830, Re_b=15000)
    lines.clear()
    guard(path, lines).solve("plane", Re_tau=1000, Re_b=20000)
    assert len(lines) == 1                                             # an ordinary channel raises no question


@pytest.mark.parametrize("problem, inputs, row", [
    ("couette", dict(Re_c=-2000), "couette row 3"), ("rotating_channel", dict(Re_b=7000, Ro=-0.6), "rotating_channel row 5"),
    ("couette_poiseuille", dict(Re_d=-4000, G=-0.002), "couette_poiseuille row 6"),                      # 6: mirror images
    ("couette_poiseuille", dict(Re_d=8000, G=1e-12), "couette row 3"), ("rough_pipe", dict(Re_b=30000, ks_over_R=1e-7), "pipe row 2"),       # 8
    ("couette_poiseuille", dict(Re_d=1.0, Re_q=18000), "open_channel row 1")])
def test_6_and_8_mirrored_and_nearly_simple_flows(path, lines, problem, inputs, row):
    with pytest.raises(G.NearRow, match=row):
        guard(path, lines).solve(problem, own_term=True, **inputs)


def test_7_a_forced_channel_must_have_a_stress_free_centre(path, lines):
    with pytest.raises(ValueError, match="stress\\(1\\) must be 0"):
        guard(path, lines).solve("forced_channel", Re_tau=700, stress=lambda eta: 1.0)


def test_9_a_result_outside_its_block(path, lines):
    g = guard(path, lines)
    with pytest.raises(G.Incomplete, match="with guard.solve"):
        g.solve("plane", Re_tau=500).result(Re_b=8500)


def test_10_flows_without_rows_need_all_their_numbers(path, lines):
    with pytest.raises(G.Incomplete, match="a_plus, delta_over_a"):
        guard(path, lines).solve("cylinder", a_plus=20.0)
    guard(path, lines).solve("boundary_layer", Re_theta=4000)
    assert "no comparable row" in lines[-1]


def _in_a_worker(Re_tau):
    with FORKED.solve("plane", Re_tau=Re_tau) as s:
        s.result(Re_b=18.0 * Re_tau)
    return Re_tau


def test_11_forked_workers_are_counted(path, lines):
    import multiprocessing
    global FORKED
    FORKED = guard(path, lines)
    with multiprocessing.get_context("fork").Pool(2) as pool:
        assert pool.map(_in_a_worker, [550.0, 600.0, 650.0]) == [550.0, 600.0, 650.0]
        with pytest.raises(G.NearRow):
            pool.map(_in_a_worker, [600.0, 700.0])
    with pytest.raises(G.NearRow):
        FORKED.close()
    assert "4 solves compared" in lines[-1] and "1 STOPPED" in lines[-1]
    g = guard(path, lines)
    g.close()
    assert "NOTHING was compared" in lines[-1]


def test_a_to_e_what_stopped_people_wrongly(path, lines):
    np = pytest.importorskip("numpy")
    g = guard(path, lines, declared={np.int64(1): "a twin"})
    for v in (np.int64(500), np.float32(500), np.array(500.0), np.array([500.0]), 500):                  # a
        with g.solve("plane", Re_tau=v) as s:
            s.result(Re_b=np.array([8800]))
    with g.solve("plane", Re_tau=500) as s:                                                              # c
        with pytest.raises(G.Incomplete, match="failed"):
            s.result(Re_b=float("nan"))
        s.failed("no convergence")
    g.solve("plane", Re_tau=500, expect=dict(Re_b=(17000, 19000)))                                       # d
    assert "clear, GIVEN Re_b in 17000 to 19000" in lines[-1]
    with pytest.raises(ValueError, match="must be a row's number"):                                      # e
        guard(path, lines, declared={"1": "x"})


def test_the_limit_itself_stops(path, lines):
    for f in (1.02, 0.98):
        with pytest.raises(G.NearRow):
            guard(path, lines).solve("plane", Re_tau=700 * f)


# ---------------------------------------------------------------- found while answering which scripts the old holes could have touched

def test_a_plane_gap_with_a_stress_free_wall_is_a_flow_of_its_own_row(tmp_path, lines):
    p = tmp_path / "rows.json"
    p.write_text(json.dumps(dict(wall=[dict(flow="couette_poiseuille", inputs=dict(Re=5000.0))])))
    g = G.RowGuard("t", rows=p, log=lines.append)
    Re_d = 16000.0
    Re_q = Re_d / 2 + 2 * (5000.0**2 - (Re_d / 4)**2) ** 0.5               # hypot(Re_d/4, (Re_q - Re_d/2)/2) = 5000
    for signs in (dict(Re_d=Re_d, Re_q=Re_q), dict(Re_d=-Re_d, Re_q=-Re_q), dict(Re_d=-Re_d, Re_q=Re_q - Re_d)):          # and the observer on the other wall
        with pytest.raises(G.NearRow, match="row 0"):
            with g.solve("couette_poiseuille", G=0.004) as s:
                s.result(stress_ratio=0.0, **signs)
    with pytest.raises(G.Incomplete, match="stress_ratio"):
        with g.solve("couette_poiseuille", G=0.004) as s:
            s.result(Re_d=Re_d, Re_q=Re_q)
    with g.solve("couette_poiseuille", G=0.004) as s:
        s.result(Re_d=Re_d, Re_q=Re_q, stress_ratio=0.4)
    with g.solve("couette_poiseuille", G=0.004) as s:                                    # far from the row: no question asked
        s.result(Re_d=Re_d, Re_q=2 * Re_q)


def test_the_moving_wall_seen_from_the_other_wall(tmp_path, lines):
    p = tmp_path / "rows.json"
    p.write_text(json.dumps(dict(wall=[dict(flow="couette_poiseuille", inputs=dict(Re_q=5000.0, Re_w=4000.0))])))
    g = G.RowGuard("t", rows=p, log=lines.append)
    for numbers in (dict(Re_d=4000, Re_q=5000, G=0.01), dict(Re_d=4000, Re_q=-1000, G=-0.01), dict(Re_d=-4000, Re_q=1000, G=0.01)):
        with pytest.raises(G.NearRow, match="row 0"):
            g.solve("couette_poiseuille", **numbers)
    g.solve("couette_poiseuille", Re_d=4000, Re_q=1000, G=0.01)


# ---------------------------------------------------------------- the second colleague's attempts, 2026-12-23

@pytest.mark.parametrize("wrong", [dict(), dict(Re_B=9500), dict(Re_b=None), dict(Re_b="9500")])
def test_a_comparison_that_breaks_off_is_not_forgotten(path, lines, wrong):
    g = guard(path, lines)
    try:
        with g.solve("plane", Re_tau=500) as s:
            s.result(**wrong)
    except (RuntimeError, ValueError):
        pass
    with pytest.raises(G.Incomplete, match="1 comparisons broke off"):
        g.close(dropped="x")


def test_a_result_can_be_given_again_after_a_slip(path, lines):
    g = guard(path, lines)
    with g.solve("plane", Re_tau=500) as s:
        with pytest.raises(G.Incomplete):
            s.result()
        s.result(Re_b=9500)
    g.close()


def test_a_missing_number_does_not_hide_a_near_row(tmp_path, lines):
    p = tmp_path / "rows.json"                                         # the row that lacks a number comes first
    p.write_text(json.dumps(dict(wall=[dict(flow="open_channel", inputs=dict(Re_b=9000.0)), dict(flow="channel", inputs=dict(Re_tau=700.0))])))
    g = G.RowGuard("t", rows=p, log=lines.append)
    with pytest.raises(G.NearRow, match="channel row 1"):
        with g.solve("plane", Re_tau=600) as s:
            s.result(Re_tau=700)


@pytest.mark.parametrize("problem, Re_tau, Re_b, fine", [
    ("plane", 500, 18.0, False), ("plane", 500, 9.5e6, False), ("pipe", 500, 18.0, False), ("plane", 500, 9500, True), ("pipe", 500, 18000, True),
    ("plane", 30, 300, True), ("plane", 3, 3, True), ("pipe", 40, 800, True), ("plane", 400, 53333, True), ("plane", 500, 2600, True)])   # laminar; very rough
def test_what_no_flow_has_for_a_bulk_number(path, lines, problem, Re_tau, Re_b, fine):
    g = guard(path, lines)
    if fine:
        with g.solve(problem, own_term=True, Re_tau=Re_tau) if problem == "plane" else g.solve(problem, own_term=True, Re_tau=Re_tau, Re_b=Re_b) as s:
            s.result(Re_b=Re_b)
    else:
        with pytest.raises(G.Incomplete, match="no such flow"):
            g.solve(problem, own_term=True, Re_tau=Re_tau, Re_b=Re_b)


def test_a_guard_that_is_never_closed_says_so_at_the_end(path):
    import subprocess
    code = f"import sys; sys.path.insert(0, {str(ROOT / 'tools')!r})\nimport b1d_row_guard as G\ng = G.RowGuard('x', rows={str(path)!r})\n"
    solve = "with g.solve('plane', Re_tau=500) as s: s.result(Re_b=9500)\n"
    said = lambda text: subprocess.run([sys.executable, "-c", text], capture_output=True, text=True, check=True).stderr
    assert "NEVER CLOSED" in said(code + solve)
    assert said(code + solve + "g.close()\n") == said(code) == ""


def test_without_the_gradient_both_walls_are_tried(tmp_path, lines):
    p = tmp_path / "rows.json"
    p.write_text(json.dumps(dict(wall=[dict(flow="couette_poiseuille", inputs=dict(Re_q=5000.0, Re_w=4000.0))])))
    with pytest.raises(G.NearRow):
        G.RowGuard("t", rows=p, log=lines.append).solve("couette_poiseuille", Re_d=4000, Re_q=-1000)


def test_looking_ahead_announces_nothing(path, lines):
    g = guard(path, lines)
    assert g.check("rotating_channel", own_term=True, Re_b=9500, Ro=0.6) is True and g.check("plane", Re_tau=701) is False and not lines
    assert g.check("plane", Re_tau=600) is None                        # the open channel's row needs the bulk number
    g.close()
    assert "NOTHING was compared" in lines[-1]


def test_a_pipe_law_without_the_term_can_hand_over_its_profile(path, lines):
    g = guard(path, lines)
    eta = [i / 100 for i in range(101)]
    with pytest.raises(G.NearRow, match="open_channel row 1"):
        with g.solve("pipe", own_term=False, Re_b=16000, Re_tau=500) as s:
            s.result(profile=(eta, [18.0 for _ in eta]))                  # plane_Re_b = 9000
    with pytest.raises(G.Incomplete, match="eta = y/R"):
        with g.solve("pipe", own_term=False, Re_b=16000, Re_tau=500) as s:
            s.result(profile=(eta[:50], eta[:50]))
    centres = [(i + 0.5) / 20 for i in range(20)]
    assert G._Solve._bulk_of((centres, [18.0] * 20), 500) == pytest.approx(9000, rel=0.02)


def test_a_misspelt_range_and_a_quiet_search(path, lines):
    g = guard(path, lines)
    with pytest.raises(ValueError, match="unknown numbers"):
        g.solve("plane", Re_tau=500, expect=dict(Re_B=(1, 2)))
    for Re_tau in (500, 510, 520):
        with g.solve("plane", Re_tau=Re_tau) as s:
            s.result(Re_b=19 * Re_tau)
    assert sum("CAN'T TELL YET" in ln for ln in lines) == 1


@pytest.mark.parametrize("bad", [float("nan"), float("inf")])
def test_a_diverged_solve_is_a_failed_one_and_close_still_works(path, lines, bad):
    g = guard(path, lines)
    f = g.each("plane", lambda Re_tau: (0.0, dict(Re_b=bad if Re_tau > 510 else 9500.0)), "Re_tau")
    for Re_tau in (500, 520):
        try:
            f(Re_tau)
        except RuntimeError:
            pass
    g.close()
    assert "2 solves compared, 1 of them without a result" in lines[-1]


def test_a_range_is_turned_with_the_flow(tmp_path, lines):
    p = tmp_path / "rows.json"
    p.write_text(json.dumps(dict(wall=[dict(flow="couette_poiseuille", inputs=dict(Re_q=5000.0, Re_w=4000.0)), dict(flow="couette", inputs=dict(Re_c=2000.0))])))
    g = G.RowGuard("t", rows=p, log=lines.append)
    see = lambda **k: g.check("couette_poiseuille", **k)
    assert see(Re_d=4000, G=0.01, expect=dict(Re_q=(4900, 5100))) is None
    assert see(Re_d=4000, G=-0.01, expect=dict(Re_q=(-1100, -900))) is None           # the same flow from the other wall
    assert see(Re_d=-4000, G=0.01, expect=dict(Re_q=(900, 1100))) is None
    assert see(Re_d=4000, expect=dict(Re_q=(-1100, -900))) is None                    # no gradient: either wall
    assert see(Re_d=4000, G=0.01, expect=dict(Re_q=(-1100, -900))) is True
    assert see(Re_d=4000, G=-0.01, expect=dict(Re_q=(4900, 5100))) is True
