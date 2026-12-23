"""Controls of the proving ground: laws whose verdicts are known beforehand must get them."""
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
import proving_ground as PG  # noqa: E402
from turbmom import pg_pressure_strain, pg_shear, pg_wall, principle, rans1d  # noqa: E402
from turbmom.pg_core import CANT, MET, MISSED, NOT_HERE, Candidate  # noqa: E402

EX = ROOT / "tools/proving_ground_examples"


def table(name, part):
    cand = Candidate(EX / f"{name}.py")
    with np.errstate(all="ignore"):
        return {r.check: r for r in part(cand)}


def verdicts(rows):
    return {k: r.verdict for k, r in rows.items()}


@pytest.mark.parametrize("name", ["mixing_length", "principle_c1"])
def test_sound_wall_laws_meet_every_exact_limit(name):
    got = verdicts(table(name, pg_wall.exact))
    assert all(v == MET for k, v in got.items() if k != "wall: realisability"), got


def test_wrong_dimension_fails():
    got = verdicts(table("bad_dimension", pg_wall.exact))
    assert got["wall: dimensions"] == MISSED


def test_frame_dependence_fails_in_both_parts():
    assert verdicts(table("frame_dependent", pg_wall.exact))["wall: uniform motion of the whole frame"] == MISSED
    assert verdicts(table("frame_dependent", pg_shear.exact))["shear: change of rotating frame"] == MISSED


def test_reynolds_stress_law_without_coriolis_fails_the_frame(tmp_path):
    bad = tmp_path / "no_coriolis.py"
    bad.write_text((EX / "ssg.py").read_text() + "\nimport numpy as np\n_rate = shear_rate\n\n\n"
                   "def shear_rate(G, Om, s, c):\n    out = dict(_rate(G, Om, s, c))\n"
                   "    out['R'] = out['R'] + 2 * (Om @ s['R'] - s['R'] @ Om)\n    return out\n")
    rows = {r.check: r.verdict for r in pg_shear.exact(Candidate(bad))}
    assert rows["shear: change of rotating frame"] == MISSED


# version 1: what is known from its calibration on channels (kappa, A, p) and a pipe (q)
def test_version_1_on_the_calibration_profiles():
    cand = Candidate(EX / "principle_c1.py")
    lines = []
    rows, tried = pg_wall.calibration(cand, lines.append)
    got = {r.check: r for r in rows}
    assert tried == 8
    assert got["channel Re_tau 5186 (Lee & Moser): C_f, solved"].verdict == MET
    assert all(r.verdict != CANT for r in rows), [r for r in rows if r.verdict == CANT]
    assert any("declared twins met: none" in ln for ln in lines) and not any("STOPPED" in ln for ln in lines)


def test_the_solver_agrees_with_the_projects_1d_solver():
    cand = Candidate(EX / "principle_c1.py")
    for fl in pg_wall.flows()[:5]:
        Re_tau = fl["Re_tau"]
        y, U, _ = pg_wall.march(cand, Re_tau, lambda y: 1 - y / Re_tau, fl["kind"], 240)
        eta = y / Re_tau
        Ub = 2 * np.trapezoid(U * (1 - eta), eta) if fl["kind"] == "pipe" else np.trapezoid(U, eta)
        other = rans1d.solve(principle.closure(const={"q": cand.c["q"]}), fl["kind"], Re_tau)["Ub"]
        assert abs(Ub / other - 1) < 1e-3, fl["name"]


def test_a_flow_on_a_scored_row_is_withheld(monkeypatch):
    y = np.linspace(0, 546.73907, 50)
    fake = dict(name="made up", kind="channel", Re_tau=546.73907, y=y, U=y * 0 + 1, S=y * 0 + 0.1, muv=y * 0, tau=1 - y / y[-1],
                Ub=1.0, Re_b=1.0, second=None)
    monkeypatch.setattr(pg_wall, "flows", lambda: [fake])
    rows, _ = pg_wall.calibration(Candidate(EX / "mixing_length.py"), lambda *_: None)
    got = {r.check: r for r in rows}["made up: C_f, solved"]
    assert got.verdict == CANT and "withheld" in got.detail and "C_f " not in got.detail


# Reynolds-stress models against reports/turbmom_ops/judge/v2_ten_ideas.md, finding 2
@pytest.mark.parametrize("name, beta1, beta16, lo, hi", [("lrr_ip", 2.25, 2.86, -0.81, 0.23), ("lrr_qi", 2.44, 2.95, -0.73, 0.22),
                                                          ("ssg", 3.52, 4.04, -1.07, 0.18)])
def test_published_models_match_the_judges_numbers(name, beta1, beta16, lo, hi):
    m = pg_shear.Model(Candidate(EX / f"{name}.py"))
    b1, a, b = pg_shear.window(m, 1.0)
    assert b1 == pytest.approx(beta1, abs=0.02)
    assert (a, b) == (pytest.approx(lo, abs=0.02), pytest.approx(hi, abs=0.02))
    assert pg_shear.window(m, 1.6)[0] == pytest.approx(beta16, abs=0.02)


def test_eddy_viscosity_blind_to_rotation_fails_the_hint():
    rows, _ = pg_shear.hint(Candidate(EX / "ke_eddy_viscosity.py"))
    ratios = [r for r in rows if "over R = 0" in r.check]
    assert len(ratios) == 2
    assert all(r.detail.startswith("law 1.00 to 1.00") and r.detail.endswith(": outside") for r in ratios)


def test_plain_shear_data_are_the_requirement_lists():
    src = np.array(list(pg_shear.plain_shear_sources().values()))
    assert len(src) == 7
    assert src.mean(0)[:3] == pytest.approx([0.212, -0.157, -0.156], abs=0.001)
    assert src.std(0, ddof=1)[:3] == pytest.approx([0.049, 0.035, 0.010], abs=0.001)


def test_count_file_and_register_line(tmp_path, capsys):
    out = tmp_path / "count.txt"
    PG.main([str(EX / "bad_dimension.py"), "--count-file", str(out)])
    PG.main([str(EX / "bad_dimension.py"), "--count-file", str(out), "--no-count"])
    lines = out.read_text().splitlines()
    assert len(lines) == 1 and lines[0].endswith("M = 8") and lines[0] in capsys.readouterr().out


def test_superpipe_surveys_are_the_twelve_clear_ones():
    re_d = [s["Re_b"] for s in pg_wall.superpipe()]
    assert len(re_d) == 12
    assert not {74345.0, 233970.0, 536930.0, 1346200.0, 4462200.0, 10314000.0} & set(re_d)


def test_row_profiles_are_off_unless_asked_for():
    cand = Candidate(EX / "mixing_length.py")
    off, n = pg_wall.calibration(cand, lambda *_: None)
    on, m = pg_wall.calibration(cand, lambda *_: None, True)
    assert m == n + 4 and not any("ROW PROFILE" in r.check for r in off)
    said = [r for r in on if r.check == "ROW PROFILES were read"][0].detail
    assert set(said.split(": ")[1].split(", ")) == {"channel row 0", "channel row 1", "channel row 3", "open_channel row 17",
                                                   "open_channel row 18", "open_channel row 19", "open_channel row 20"}
    assert not any("C_f" in r.detail for r in on if "ROW PROFILE" in r.check)


def test_a_non_local_law_gives_the_local_answer_when_it_is_local(tmp_path):
    prof = tmp_path / "profile_mixing.py"
    prof.write_text((EX / "mixing_length.py").read_text() + "\nPROFILE = True\n")
    one, two = Candidate(EX / "mixing_length.py"), Candidate(prof)
    got = [{r.check: r.verdict for r in pg_wall.exact(c)} for c in (one, two)]
    assert got[0] == got[1]
    fl = pg_wall.flows()[0]
    a, b = (pg_wall.velocity(c, fl["Re_tau"], lambda v: 1 - v / fl["Re_tau"], "channel", 240)[1][-1] for c in (one, two))
    assert a == pytest.approx(b, rel=1e-6)
    assert pg_wall.a_priori(one, fl) == pytest.approx(pg_wall.a_priori(two, fl), rel=1e-9)


def test_a_law_that_looks_across_the_layer_runs(tmp_path):
    f = tmp_path / "supply.py"
    f.write_text("import numpy as np\nNAME = 'made up: stress share from the whole layer'\nCONSTANTS = {'a': (0.07, 'made up')}\n"
                 "PROFILE = True\n\ndef wall(q, c):\n    y, tau = q['y'], np.abs(q['tau'])\n"
                 "    mean = np.trapezoid(tau, y) / y[-1]\n    u = np.sqrt(abs(q['tau_wall']))\n"
                 "    return {'nu_t': c['a'] * np.sqrt(mean) * q['delta'] * (y * u / q['nu'])**3 / ((y * u / q['nu'])**3 + 3000)}\n")
    cand = Candidate(f)
    got = {r.check: r for r in pg_wall.exact(cand)}
    assert got["wall: dimensions"].verdict == MET and got["wall: order at the wall"].verdict == MET
    fl = pg_wall.flows()[0]
    assert np.isfinite(pg_wall.velocity(cand, fl["Re_tau"], lambda v: 1 - v / fl["Re_tau"], "channel", 120)[1]).all()


def test_what_cannot_be_run_is_not_failed(tmp_path):
    wall = tmp_path / "two_equation.py"
    wall.write_text("NAME = 'k-omega in a wall layer'\nCONSTANTS = {}\nTRANSPORT = 'k and omega'\n")
    vec = tmp_path / "vector.py"
    vec.write_text("import numpy as np\nNAME = 'carries a vector'\nCONSTANTS = {}\n"
                   "def shear_start(R, eps, c):\n    return {'p': np.zeros(3), 'eps': eps}\n"
                   "def shear_rate(G, Om, s, c):\n    return dict(s)\n")
    for path in (wall, vec):
        _, rows, flows, _ = PG.run(path)
        assert [r.verdict for r in rows] == [NOT_HERE] and flows == []


def test_closed_data_are_never_opened():
    opened, listening = [], [True]
    sys.addaudithook(lambda event, args: opened.append(str(args[0])) if listening and event == "open" else None)
    for name in ("mixing_length", "ssg"):
        PG.run(EX / f"{name}.py")
    listening.clear()
    assert any("homogeneous_shear_rogers_moin1987" in p for p in opened)          # the hook does see the data being read
    closed = ("homogeneous_shear_stationary", "channel_injection_suction", "scores", "vault", "run3", "channel_dns_lm2015", "bands")
    assert not [p for p in opened if p.endswith((".csv", ".json", ".dat", ".txt", ".prof", ".DAT", ".md")) and any(c in p for c in closed)]


def test_superpipe_is_off_unless_asked_for_and_then_says_its_price(monkeypatch):
    fake = [dict(Re_b=1.45e5, Re_tau=3300.0, lam=0.017)]           # made-up friction: no survey is compared here
    monkeypatch.setattr(pg_wall, "superpipe", lambda: fake)
    cand = Candidate(EX / "mixing_length.py")
    off = {r.check: r for r in pg_wall.calibration(cand, lambda *_: None)[0]}
    rows, n = pg_wall.calibration(cand, lambda *_: None, with_superpipe=True)
    on = {r.check: r for r in rows}
    assert n == 9 and "Superpipe surveys" in off and not any("solved" in k and k.startswith("Superpipe,") for k in off)
    assert on["SUPERPIPE was read"].detail.endswith(": " + ", ".join(f"pipe row {i}" for i in range(11, 17)))


def test_no_friction_for_a_pipe_near_a_row_without_the_switch(monkeypatch):
    y = np.linspace(0, 1000.0, 50)                                 # made up, 2.5% from the pipe row at Re_b 17000
    fake = dict(name="made up pipe", kind="pipe", Re_tau=1000.0, y=y, U=y * 0 + 1, S=y * 0 + 0.1, muv=y * 0, tau=1 - y / y[-1],
                Ub=1.0, Re_b=17425.0, second=None)
    monkeypatch.setattr(pg_wall, "flows", lambda: [fake])
    lines = []
    rows, _ = pg_wall.calibration(Candidate(EX / "mixing_length.py"), lines.append)
    got = {r.check: r for r in rows}["made up pipe: C_f, solved"]
    assert got.detail.startswith("not compared: within 3% of pipe row 5") and not any("before pipe" in ln for ln in lines)
    assert not [f["name"] for f in (pg_wall.pipe_el_khoury(n) for n in (180, 360, 550, 1000)) if pg_wall.pipe_rows(f["Re_b"])]
