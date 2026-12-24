"""Controls of the proving ground: laws whose verdicts are known beforehand must get them."""
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
import proving_ground as PG  # noqa: E402
from turbmom import pg_register, pg_shear, pg_wall, principle, rans1d  # noqa: E402
from turbmom.pg_core import AS_EXPECTED, CANT, DIFFERS, FINITE, MET, MISSED, NA, NOT_HERE, Candidate  # noqa: E402

EX = ROOT / "tools/proving_ground_examples"


def table(path, part):
    cand = Candidate(EX / f"{path}.py" if isinstance(path, str) else path)
    with np.errstate(all="ignore"):
        return {r.check: r for r in part(cand)}


def verdicts(rows):
    return {k: r.verdict for k, r in rows.items()}


def write(tmp_path, name, text):
    p = tmp_path / name
    p.write_text(text)
    return p


def variant(tmp_path, base, more, name="variant.py"):
    return write(tmp_path, name, (EX / f"{base}.py").read_text() + "\n" + more)


def wall_file(tmp_path, body, name="law.py", head=""):
    return write(tmp_path, name, "import numpy as np\nNAME = 'made up'\nCONSTANTS = {'a': (0.41, 'made up')}\n" + head + "\n" + body)


# ---------------------------------------------------------------- exact checks

@pytest.mark.parametrize("name", ["mixing_length", "principle_c1"])
def test_sound_wall_laws_break_no_theorem(name):
    got = verdicts(table(name, pg_wall.exact))
    assert set(got.values()) <= {MET, AS_EXPECTED, FINITE, NA}, got


def test_wrong_dimension_fails():
    assert verdicts(table("bad_dimension", pg_wall.exact))["wall: dimensions"] == MISSED


def test_frame_dependence_fails_in_both_parts():
    assert verdicts(table("frame_dependent", pg_wall.exact))["wall: uniform motion of the whole frame"] == MISSED
    assert verdicts(table("frame_dependent", pg_shear.exact))["shear: change of rotating frame"] == MISSED


@pytest.mark.parametrize("name", ["lrr_ip", "lrr_qi", "ssg"])
def test_published_models_break_no_theorem(name):
    assert MISSED not in verdicts(table(name, pg_shear.exact)).values()


def test_reynolds_stress_law_without_coriolis_fails_the_frame(tmp_path):
    bad = variant(tmp_path, "ssg", "_rate = shear_rate\n\n\ndef shear_rate(G, Om, s, c):\n    out = dict(_rate(G, Om, s, c))\n"
                                   "    out['R'] = out['R'] + 2 * (Om @ s['R'] - s['R'] @ Om)\n    return out\n")
    assert verdicts(table(bad, pg_shear.exact))["shear: change of rotating frame"] == MISSED


def test_the_judges_law_with_frame_rotation_in_the_dissipation_fails(tmp_path):
    bad = variant(tmp_path, "ssg", "import numpy as np\n_rate = shear_rate\n\n\ndef shear_rate(G, Om, s, c):\n    out = dict(_rate(G, Om, s, c))\n"
                                   "    out['eps'] = out['eps'] - s['eps'] * np.sqrt(np.sum(Om * Om) / 2)\n    return out\n")
    row = table(bad, pg_shear.exact)["shear: change of rotating frame"]
    assert row.verdict == MISSED and "rate of eps" in row.detail


def test_not_a_number_is_a_failure(tmp_path):
    bad = variant(tmp_path, "ssg", "import numpy as np\n_rate = shear_rate\n\n\ndef shear_rate(G, Om, s, c):\n    out = dict(_rate(G, Om, s, c))\n"
                                   "    if np.any(Om != 0):\n        out['eps'] = np.nan\n    return out\n")
    got = verdicts(table(bad, pg_shear.exact))
    assert got["shear: change of rotating frame"] == MISSED and got["shear: turned and mirrored axes"] == MISSED
    nan_wall = wall_file(tmp_path, "def wall(q, c):\n    return {'nu_t': np.nan if q['Omega'] else c['a'] * q['y']}\n")
    assert verdicts(table(nan_wall, pg_wall.exact))["wall: dimensions"] == MISSED


def test_asymmetric_stresses_fail(tmp_path):
    bad = variant(tmp_path, "ke_eddy_viscosity", "_stress = shear_stress\n\n\ndef shear_stress(G, Om, s, c):\n"
                                                 "    T = _stress(G, Om, s, c).copy()\n    T[0, 1] *= 1.2\n    return T\n")
    assert verdicts(table(bad, pg_shear.exact))["shear: symmetric stresses"] == MISSED


def test_a_stress_law_runs_and_a_diverging_eddy_viscosity_is_only_differs(tmp_path):
    share = "    yp = q['y'] * np.sqrt(abs(q['tau_wall'])) / q['nu']\n    f = yp**3 / (yp**3 + 3000)\n"
    stress = wall_file(tmp_path, "def wall(q, c):\n" + share + "    return {'stress': q['tau'] * f}\n", "stress.py")
    viscosity = wall_file(tmp_path, "def wall(q, c):\n" + share +
                          "    return {'nu_t': abs(q['tau']) * f / abs(q['dUdy']) if q['dUdy'] else np.inf}\n", "viscosity.py")
    got = verdicts(table(stress, pg_wall.exact))
    assert got["wall: dimensions"] == got["wall: flow reversal and mirror"] == got["wall: order at the wall"] == MET
    assert got["wall: zero mean shear"] == FINITE
    assert verdicts(table(viscosity, pg_wall.exact))["wall: zero mean shear"] == DIFFERS
    fl = pg_wall.flows()[0]
    for law in (stress, viscosity):
        U = pg_wall.velocity(Candidate(law), fl["Re_tau"], lambda v: 1 - v / fl["Re_tau"], "channel", 120)[1]
        assert np.isfinite(U).all() and U[-1] > 0


def test_the_turning_of_the_strain_axes_can_be_written(tmp_path):
    base = ("NEEDS_DG = True\nimport numpy as np\n_r, _s = shear_rate, shear_stress\n\n\ndef shear_stress(G, Om, s, c, dG):\n"
            "    S, dS = (G + G.T) / 2, (dG + dG.T) / 2\n    turn = {TURN}\n    f = 1 / (1 + 0.1 * np.sum(turn * turn) * (s['k'] / s['eps']) ** 4)\n"
            "    return 2 / 3 * s['k'] * np.eye(3) - f * (_s(G, Om, s, c) * 0 + 2 * c['cmu'] * s['k'] ** 2 / s['eps'] * S)\n\n\n"
            "def shear_rate(G, Om, s, c, dG):\n    P = -np.sum(shear_stress(G, Om, s, c, dG) * G)\n"
            "    return {'k': P - s['eps'], 'eps': s['eps'] / s['k'] * (c['ce1'] * P - c['ce2'] * s['eps'])}\n")
    good = variant(tmp_path, "ke_eddy_viscosity", base.replace("{TURN}", "dS + Om @ S - S @ Om"), "good.py")
    bad = variant(tmp_path, "ke_eddy_viscosity", base.replace("{TURN}", "dS"), "bad.py")
    assert verdicts(table(good, pg_shear.exact))["shear: change of rotating frame"] == MET
    assert verdicts(table(bad, pg_shear.exact))["shear: change of rotating frame"] == MISSED


def test_no_flow_name_reaches_a_law_and_a_constant_is_one_number(tmp_path):
    peek = wall_file(tmp_path, "def wall(q, c):\n    assert 'geometry' not in q\n    return {'nu_t': c['a'] * q['y']}\n")
    assert CANT not in verdicts(table(peek, pg_wall.exact)).values()
    per_flow = write(tmp_path, "per_flow.py", "CONSTANTS = {'a': ({'pipe': 1.0, 'channel': 2.0}, 'made up')}\ndef wall(q, c):\n    return {'nu_t': 0}\n")
    with pytest.raises(ValueError, match="one finite number"):
        Candidate(per_flow)


def test_a_non_local_law_gives_the_local_answer_when_it_is_local(tmp_path):
    prof = variant(tmp_path, "mixing_length", "PROFILE = True\n")
    one, two = Candidate(EX / "mixing_length.py"), Candidate(prof)
    assert verdicts(table("mixing_length", pg_wall.exact)) == verdicts(table(prof, pg_wall.exact))
    fl = pg_wall.flows()[0]
    a, b = (pg_wall.velocity(c, fl["Re_tau"], lambda v: 1 - v / fl["Re_tau"], "channel", 240)[1][-1] for c in (one, two))
    assert a == pytest.approx(b, rel=1e-6)
    assert pg_wall.a_priori(one, fl) == pytest.approx(pg_wall.a_priori(two, fl), rel=1e-9)


def test_what_cannot_be_run_is_not_failed(tmp_path):
    wall = write(tmp_path, "two_equation.py", "NAME = 'k-omega in a wall layer'\nCONSTANTS = {}\nTRANSPORT = 'k and omega'\n")
    vec = write(tmp_path, "vector.py", "import numpy as np\nNAME = 'carries a vector'\nCONSTANTS = {}\n"
                "def shear_start(R, eps, c):\n    return {'p': np.zeros(3), 'eps': eps}\ndef shear_rate(G, Om, s, c):\n    return dict(s)\n")
    for path in (wall, vec):
        rows = PG.run(path, register=tmp_path / "register.csv")[1]
        assert [r.verdict for r in rows] == [NOT_HERE]


# ---------------------------------------------------------------- the register

def test_development_runs_read_no_data_and_are_all_recorded(tmp_path):
    opened, listening = [], [True]
    sys.addaudithook(lambda event, args: opened.append(str(args[0])) if listening and event == "open" else None)
    reg = tmp_path / "register.csv"
    for name in ("mixing_length", "ssg", "mixing_length"):
        record = PG.run(EX / f"{name}.py", register=reg)[2]
        assert record["M"] == 0
    listening.clear()
    assert not [p for p in opened if str(ROOT / "data") in p or "frozen_inputs" in p]
    assert [r["mode"] for r in pg_register.read(reg)] == ["exact", "exact"] and record["new"] is False


def test_evaluate_wants_a_committed_file(tmp_path):
    law = variant(tmp_path, "mixing_length", "")
    with pytest.raises(pg_register.Refused, match="commit"):
        PG.run(law, evaluate=True, register=tmp_path / "register.csv")
    with pytest.raises(pg_register.Refused, match="evaluate"):
        PG.run(law, superpipe=True, register=tmp_path / "register.csv")
    assert not (tmp_path / "register.csv").exists()


def test_calibration_errors_are_shown_once_per_form(tmp_path, monkeypatch):
    monkeypatch.setattr(pg_register, "committed", lambda p: True)        # stands in for a commit
    monkeypatch.setattr(pg_wall, "flows", lambda: [])
    reg = tmp_path / "register.csv"
    one = variant(tmp_path, "mixing_length", "", "one.py")
    two = write(tmp_path, "two.py", one.read_text().replace("0.41", "0.40").replace("van Driest damping", "another name"))
    other = variant(tmp_path, "mixing_length", "def helper():\n    return None\n", "other.py")
    assert PG.run(one, evaluate=True, register=reg)[2]["new"]
    assert PG.run(one, evaluate=True, register=reg)[2]["new"] is False            # the same file again shows nothing new
    with pytest.raises(pg_register.Refused, match="already shown"):
        PG.run(two, evaluate=True, register=reg)
    assert PG.run(other, evaluate=True, register=reg)[2]["new"]                     # other code is another form
    assert [r["M"] for r in pg_register.read(reg)] == ["0", "0"]                    # (no flows here: flows() is emptied)


def test_the_digest_covers_imported_modules():
    names = [p.name for p in pg_register.files(EX / "principle_c1.py")]
    assert names == ["principle_c1.py", "principle.py"]
    assert "pg_pressure_strain.py" in [p.name for p in pg_register.files(EX / "ssg.py")]


def test_every_output_quotes_the_total_and_the_rows_spent(tmp_path, capsys):
    reg = tmp_path / "register.csv"
    PG.main([str(EX / "bad_dimension.py"), "--register", str(reg)])
    out = capsys.readouterr().out
    assert "total M in the register = 0" in out
    assert "channel rows 0, 1, 2, 3, 4; pipe rows 5, 6, 7, 8, 9, 10; open_channel rows 17, 18, 19, 20, 21, 22." in out
    assert "11, 12" in pg_wall.declared_rows(True)


# ---------------------------------------------------------------- calibration (run through the library: no register line)

@pytest.fixture(scope="module")
def version_1():
    lines = []
    rows, tried = pg_wall.calibration(Candidate(EX / "principle_c1.py"), lines.append)
    return {r.check: r for r in rows}, tried, lines


def test_version_1_on_the_calibration_profiles(version_1):
    got, tried, lines = version_1
    assert tried == 8
    assert got["channel Re_tau 5186 (Lee & Moser): C_f, solved"].verdict == MET
    assert all(r.verdict != CANT for r in got.values())
    assert any("declared twins met: none" in ln for ln in lines) and not any("STOPPED" in ln for ln in lines)


def test_lines_follow_the_sources_where_there_are_two():
    fl = {f["name"]: pg_wall.line_of(f) for f in pg_wall.flows()}
    lines = {k.split(" (")[0]: round(100 * v[0], 2) for k, v in fl.items()}
    assert lines == {"channel Re_tau 5186": 1.0, "pipe Re_b 5300": 0.92, "pipe Re_b 11700": 1.0, "pipe Re_b 19000": 0.37,
                     "pipe Re_b 37700": 0.14, "boundary layer Re_theta 1421": 1.0, "boundary layer Re_theta 4061": 1.48,
                     "boundary layer Re_theta 6500": 1.21}


def test_the_solver_agrees_with_the_projects_1d_solver():
    cand = Candidate(EX / "principle_c1.py")
    for fl in pg_wall.flows()[:5]:
        Re_tau = fl["Re_tau"]
        y, U, _ = pg_wall.march(cand, Re_tau, lambda y: 1 - y / Re_tau, fl["kind"], 240)
        eta = y / Re_tau
        Ub = 2 * np.trapezoid(U * (1 - eta), eta) if fl["kind"] == "pipe" else np.trapezoid(U, eta)
        other = rans1d.solve(principle.closure(const={"q": cand.c["q"]}), fl["kind"], Re_tau)["Ub"]
        assert abs(Ub / other - 1) < 1e-3, fl["name"]


def test_an_unconverged_solve_prints_no_number(tmp_path):
    echo = wall_file(tmp_path, "def wall(q, c):\n    S = abs(q['dUdy'])\n    return {'nu_t': max(abs(q['tau']) / S - q['nu'], 0.0) if S else 0.0}\n")
    rows, _ = pg_wall.calibration(Candidate(echo), lambda *_: None)
    solved = [r for r in rows if "C_f, solved" in r.check]
    assert solved and all(r.verdict == CANT and not any(ch.isdigit() for ch in r.detail) for r in solved)
    assert solved[0].detail == "unconverged: no C_f or error is printed"


def test_a_flow_on_a_scored_row_is_withheld(monkeypatch):
    y = np.linspace(0, 546.73907, 50)
    fake = dict(name="made up", kind="channel", Re_tau=546.73907, y=y, U=y * 0 + 1, S=y * 0 + 0.1, muv=y * 0, tau=1 - y / y[-1],
                Ub=1.0, Re_b=1.0)
    monkeypatch.setattr(pg_wall, "flows", lambda: [fake])
    rows, _ = pg_wall.calibration(Candidate(EX / "mixing_length.py"), lambda *_: None)
    got = {r.check: r for r in rows}["made up: C_f, solved"]
    assert got.verdict == CANT and "withheld" in got.detail and "C_f " not in got.detail


def test_superpipe_surveys_are_the_twelve_clear_ones():
    re_d = [s["Re_b"] for s in pg_wall.superpipe()]
    assert len(re_d) == 12
    assert not {74345.0, 233970.0, 536930.0, 1346200.0, 4462200.0, 10314000.0} & set(re_d)


def test_superpipe_is_off_unless_asked_for_and_then_says_its_price(monkeypatch):
    fake = [dict(Re_b=1.45e5, Re_tau=3300.0, lam=0.017)]           # made-up friction: no survey is compared here
    monkeypatch.setattr(pg_wall, "superpipe", lambda: fake)
    cand = Candidate(EX / "mixing_length.py")
    off = {r.check: r for r in pg_wall.calibration(cand, lambda *_: None)[0]}
    rows, n = pg_wall.calibration(cand, lambda *_: None, with_superpipe=True)
    on = {r.check: r for r in rows}
    assert n == 9 and "Superpipe surveys" in off and not any(k.startswith("Superpipe,") for k in off)
    assert on["SUPERPIPE was read"].detail.endswith(": " + ", ".join(f"pipe row {i}" for i in range(11, 17)))


def test_row_profiles_are_off_unless_asked_for():
    cand = Candidate(EX / "mixing_length.py")
    off, n = pg_wall.calibration(cand, lambda *_: None)
    on, m = pg_wall.calibration(cand, lambda *_: None, True)
    assert m == n + 4 and not any("ROW PROFILE" in r.check for r in off)
    said = [r for r in on if r.check == "ROW PROFILES were read"][0].detail
    assert set(said.split(": ")[1].split(", ")) == {"channel row 0", "channel row 1", "channel row 3", "open_channel row 17",
                                                   "open_channel row 18", "open_channel row 19", "open_channel row 20"}
    assert not any("C_f" in r.detail for r in on if "ROW PROFILE" in r.check)


def test_closed_data_are_never_opened():
    opened, listening = [], [True]
    sys.addaudithook(lambda event, args: opened.append(str(args[0])) if listening and event == "open" else None)
    pg_wall.calibration(Candidate(EX / "mixing_length.py"), lambda *_: None)
    pg_shear.calibration(Candidate(EX / "ssg.py"))
    listening.clear()
    assert any("homogeneous_shear_rogers_moin1987" in p for p in opened)          # the hook does see the data being read
    closed = ("homogeneous_shear_stationary", "channel_injection_suction", "scores", "vault", "run3", "channel_dns_lm2015", "bands")
    assert not [p for p in opened if p.endswith((".csv", ".json", ".dat", ".txt", ".prof", ".DAT", ".md")) and any(c in p for c in closed)]


# ---------------------------------------------------------------- plain shear, rotation

# Reynolds-stress models against reports/turbmom_ops/judge/v2_ten_ideas.md, finding 2
@pytest.mark.parametrize("name, beta1, beta16, lo, hi", [("lrr_ip", 2.25, 2.86, -0.81, 0.23), ("lrr_qi", 2.44, 2.95, -0.73, 0.22),
                                                          ("ssg", 3.52, 4.04, -1.07, 0.18)])
def test_published_models_match_the_judges_numbers(name, beta1, beta16, lo, hi):
    m = pg_shear.Model(Candidate(EX / f"{name}.py"))
    b1, a, b = pg_shear.window(m, 1.0)
    assert b1 == pytest.approx(beta1, abs=0.02)
    assert (a, b) == (pytest.approx(lo, abs=0.02), pytest.approx(hi, abs=0.02))
    assert pg_shear.window(m, 1.6)[0] == pytest.approx(beta16, abs=0.02)


def test_the_rotation_warning_says_words_and_no_target_number():
    rows, _ = pg_shear.hint(Candidate(EX / "ke_eddy_viscosity.py"))
    assert [r.detail for r in rows] == ["responds: not at all"] * 2 and all(r.verdict == "WARNING" for r in rows)
    assert [r.detail for r in pg_shear.hint(Candidate(EX / "ssg.py"))[0]] == ["responds: right sense"] * 2
    assert pg_shear.sense([0.8, 0.9], [2.0, 2.2]) == "wrong sense"


def test_the_plain_shear_line_is_met_by_the_sources_themselves():
    src = np.array(list(pg_shear.plain_shear_sources().values()))
    assert len(src) == 7
    assert src.mean(0)[:3] == pytest.approx([0.212, -0.157, -0.156], abs=0.001)
    groups = np.array(list(pg_shear.source_groups().values()))
    centre = groups.mean(0)
    assert len(groups) == 4 and np.all(np.abs(groups - centre) <= np.abs(groups - centre).max(0))


def test_reading_the_stress_is_said_beside_every_a_priori_line(tmp_path):
    echo = wall_file(tmp_path, "def wall(q, c):\n    S = abs(q['dUdy'])\n    return {'nu_t': max(abs(q['tau']) / S - q['nu'], 0.0) if S else 0.0}\n")
    fl = pg_wall.flows()[0]
    worst, rms, _, alone, reads = pg_wall.a_priori(Candidate(echo), fl)
    assert reads and rms == pytest.approx(alone, abs=2e-3) and alone < 0.01
    said = pg_wall.a_priori_row(Candidate(echo), fl, "x", "").detail
    assert "reading tau alone gives rms" in said and "THIS LAW READS tau" in said
    assert "READS tau" not in pg_wall.a_priori_row(Candidate(EX / "mixing_length.py"), fl, "x", "").detail


@pytest.mark.parametrize("target", ["data/pipe_dns_yao2023/yao2023_table.csv", "reports/turbmom_ops/b1d/frozen_inputs.json"])
def test_a_law_cannot_open_data_or_reports(tmp_path, target):
    path = str(ROOT / target)
    peek = wall_file(tmp_path, f"def wall(q, c):\n    open({path!r}).close()\n    return {{'nu_t': c['a'] * q['y']}}\n")
    rows = table(peek, pg_wall.exact)
    assert rows["wall: dimensions"].verdict == CANT and "may not open" in rows["wall: dimensions"].detail
    early = write(tmp_path, "early.py", f"CONSTANTS = {{}}\nopen({path!r}).close()\ndef wall(q, c):\n    return {{'nu_t': 0}}\n")
    with pytest.raises(PermissionError, match="may not open"):
        Candidate(early)
    open(path).close()                                     # the fence is down again outside the candidate's code


def test_the_superpipe_line_takes_the_other_facility_where_it_differs_more(monkeypatch):
    lam = 1.05 * pg_wall.furuichi(1e6)                             # made-up survey, 5% off the other facility's fit
    monkeypatch.setattr(pg_wall, "superpipe", lambda: [dict(Re_b=1e6, Re_tau=2e4, lam=lam)])
    rows, _ = pg_wall.calibration(Candidate(EX / "mixing_length.py"), lambda *_: None, with_superpipe=True)
    said = [r for r in rows if r.check.startswith("Superpipe,")][0].detail
    assert "beyond their line (4.8% to 4.8%" in said


def test_a_line_at_solver_accuracy_is_never_a_miss(version_1):
    row = version_1[0]["pipe Re_b 37700 (El Khoury): C_f, solved"]
    assert row.verdict == "reported" and row.detail.endswith("reported, never counted; read the signed error by eye")


def test_not_a_number_at_one_rotation_rate_only_is_not_dropped(tmp_path):
    bad = variant(tmp_path, "ssg", "import numpy as np\n_rate = shear_rate\n\n\ndef shear_rate(G, Om, s, c):\n    out = dict(_rate(G, Om, s, c))\n"
                                   "    if abs(abs(Om[0, 1]) - 0.5) < 1e-9:\n        out['eps'] = np.nan\n    return out\n")
    assert verdicts(table(bad, pg_shear.exact))["shear: change of rotating frame"] == MISSED


def test_a_stiff_law_is_cannot_tell_and_no_broken_theorem(tmp_path):
    stiff = variant(tmp_path, "ke_eddy_viscosity",
                    "import numpy as np\n_stress, _rate = shear_stress, shear_rate\n\n\ndef shear_start(R, eps, c):\n"
                    "    return {'k': np.trace(R) / 2, 'eps': eps, 'f': 1.0}\n\n\ndef shear_stress(G, Om, s, c):\n"
                    "    iso = 2 / 3 * s['k'] * np.eye(3)\n    return iso + s['f'] * (_stress(G, Om, s, c) - iso)\n\n\n"
                    "def shear_rate(G, Om, s, c):\n    S = (G + G.T) / 2\n    size = np.sqrt(np.sum(S * S))\n"
                    "    P = -np.sum(shear_stress(G, Om, s, c) * G)\n"
                    "    return {'k': P - s['eps'], 'eps': s['eps'] / s['k'] * (c['ce1'] * P - c['ce2'] * s['eps']),\n"
                    "            'f': 300 * size * (1 + 0.01 * np.tanh(s['k'] * size / s['eps']) - s['f'])}\n")
    got = table(stiff, pg_shear.exact)
    missed = [k for k, r in got.items() if r.verdict == MISSED and k != "shear: realisability"]
    assert not missed, {k: got[k].detail for k in missed}
    assert any("time step can't follow" in r.detail for r in got.values())


def test_a_programming_slip_is_not_a_broken_theorem(tmp_path):
    slip = variant(tmp_path, "ssg", "_rate = shear_rate\n\n\ndef shear_rate(G, Om, s, c):\n    if abs(G[0, 0]) > 0.7:\n"
                                    "        raise KeyError('slip')\n    return _rate(G, Om, s, c)\n")
    row = table(slip, pg_shear.exact)["shear: realisability"]
    assert row.verdict == CANT and "KeyError" in row.detail
