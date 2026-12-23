"""Controls of the proving ground: laws whose verdicts are known beforehand must get them."""
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
import proving_ground as PG  # noqa: E402
from turbmom import pg_pressure_strain, pg_shear, pg_wall, principle, rans1d  # noqa: E402
from turbmom.pg_core import CANT, MET, MISSED, Candidate  # noqa: E402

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
