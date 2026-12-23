"""The homogeneous shear solver: exact properties on small grids (the full checks: validation/turbmom_hst_dns_*.py)."""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from turbmom import hst_dns  # noqa: E402

L = (2 * np.pi, 3.0, np.pi)


def case(**kw):
    kw = dict(dict(S=1.0, Omega=0.2, nu=0.02, workers=1), **kw)
    return hst_dns.HST((24, 24, 24), L, **kw).random_field(7, 4.0, 0.4)


def vec(row, name):
    return np.array([row[f"{name}_{n}"] for n in hst_dns.NAMES])


def test_every_budget_closes_and_the_field_stays_solenoidal_through_remeshing():
    sim = case()
    for _ in range(200):
        sim.step(dt=0.02)
        if sim.remeshes and sim.steps % 20 == 0:
            r = sim.sample()
            assert np.abs(vec(r, "residual")).max() <= 1e-10 * max(np.abs(vec(r, "P")).max(), r["eps"])
            assert abs(vec(r, "Pi_rapid")[:3].sum()) < 1e-12 and abs(vec(r, "Pi_slow")[:3].sum()) < 1e-12
    assert sim.remeshes >= 1
    assert sim.divergence() < 1e-12


def test_one_mode_follows_exact_rapid_distortion_without_pressure():
    """k along y, u along x: no pressure, the amplitude is fixed and dv = 0; k along z, v: u = u0 - S t v0."""
    sim = hst_dns.HST((12, 12, 12), (2 * np.pi,) * 3, S=1.0, Omega=0.0, nu=0.0, nonlinear=False, workers=1)
    sim.u[1, 0, 1, 0] = 0.3                                  # v(k = z)
    for _ in range(50):
        sim.step(dt=0.01)
    assert np.isclose(sim.u[1, 0, 1, 0], 0.3, atol=1e-12) and np.isclose(sim.u[0, 0, 1, 0], -0.15, atol=1e-12)


def test_remeshing_keeps_the_field():
    """the same physical wavevector before and after."""
    sim = hst_dns.HST((24, 24, 24), (2 * np.pi,) * 3, S=1.0, nu=0.0, nonlinear=False, workers=1)
    sim.u[2, 3, 0, 2] = 1.0                                   # n = 3, m = 2
    sim.tau = 0.5
    before = sim.ky_at(sim.tau)[3, 0, 2]
    sim.remesh()
    assert sim.u[2, 1, 0, 2] == 1.0 and np.isclose(sim.ky_at(sim.tau)[1, 0, 2], before)
    assert np.all(sim.dropped == 0)


def test_resume_is_bit_identical(tmp_path):
    whole = case()
    rows = [whole.sample()]
    for _ in range(60):
        whole.step(cfl=0.8, dt_max=0.05)
        rows.append(whole.sample())
    part = case()
    first = [part.sample()]
    for _ in range(27):
        part.step(cfl=0.8, dt_max=0.05)
        first.append(part.sample())
    hst_dns.save_checkpoint(str(tmp_path / "c.npz"), part, first)
    again, series = hst_dns.load_checkpoint(str(tmp_path / "c.npz"), case())
    for _ in range(33):
        again.step(cfl=0.8, dt_max=0.05)
        series.append(again.sample())
    assert np.array_equal(again.u, whole.u) and again.t == whole.t and again.tau == whole.tau
    assert np.array_equal(again.dropped, whole.dropped) and whole.remeshes >= 1
    assert [sorted(r.items()) for r in series] == [sorted(r.items()) for r in rows]


def test_the_run_driver_resumes(tmp_path):
    import hst_dns_run
    args = ["--grid", "24", "24", "24", "--box", "6", "4", "2", "--re-z", "200", "--energy", "0.1", "--k-peak", "4",
            "--every", "0.1", "--workers", "1"]
    hst_dns_run.main(["--ckpt", str(tmp_path / "a.npz"), "--t-end", "2"] + args)
    hst_dns_run.main(["--ckpt", str(tmp_path / "b.npz"), "--t-end", "0.9"] + args)
    hst_dns_run.main(["--ckpt", str(tmp_path / "b.npz"), "--t-end", "2"] + args)
    with np.load(tmp_path / "a.npz") as a, np.load(tmp_path / "b.npz") as b:
        assert np.array_equal(a["u"], b["u"]) and np.array_equal(a["series"], b["series"])


def test_the_plan_s_rotation_number_is_converted_in_one_place():
    """R = -1 is zero absolute mean vorticity, which in this frame is 2 Omega = +S."""
    assert hst_dns.omega_from_R(-1.0, 1.0) == 0.5 and hst_dns.omega_from_R(0.1, 2.0) == -0.1
    sim = hst_dns.HST((12, 12, 12), L, S=1.0, Omega=hst_dns.omega_from_R(-1.0))
    assert 2 * sim.Omega - sim.S == 0.0                                  # the inertial mean vorticity
    # linear theory's sense: R in (-1, 0) grows fastest, a cyclonic R > 0 less than no rotation
    grow = {R: _line_growth(R) for R in (-0.5, 0.0, 0.1)}
    assert grow[-0.5] > grow[0.0] > grow[0.1]


def _line_growth(R, T=3.0):
    sim = hst_dns.HST((12, 12, 12), (2 * np.pi,) * 3, S=1.0, Omega=hst_dns.omega_from_R(R), nu=0.0, nonlinear=False,
                      workers=1)
    sim.u[0, 0, 1, 0] = sim.u[0, 0, -1, 0] = 1.0
    sim.u[1, 0, 1, 0] = sim.u[1, 0, -1, 0] = -1.0
    while sim.t < T - 1e-9:
        sim.step(dt=min(0.01, T - sim.t))
    return sim.stresses()[:3].sum()


def test_the_runaway_mode_without_x_and_y_dependence():
    """u(z), v(z), w = 0 at R = -0.5: exact nonlinear solution, amplitude grows at S sqrt(-R (1 + R)) - nu (2 pi / Lz)^2,
    no pressure-strain.  Lz is the box's full span."""
    R, nu, Lz = -0.5, 0.02, np.pi
    sim = hst_dns.HST((12, 12, 12), (2 * np.pi, 3.0, Lz), S=1.0, Omega=hst_dns.omega_from_R(R), nu=nu, workers=1)
    a = 0.1
    sim.u[0, 0, 1, 0] = sim.u[0, 0, -1, 0] = a
    sim.u[1, 0, 1, 0] = sim.u[1, 0, -1, 0] = -a                          # the growing eigenvector at R = -0.5: v = -u
    T = 4.0
    while sim.t < T - 1e-9:
        sim.step(dt=min(0.01, T - sim.t))
    rate = np.sqrt(-R * (1 + R)) - nu * (2 * np.pi / Lz) ** 2
    assert np.isclose(sim.u[0, 0, 1, 0].real, a * np.exp(rate * T), rtol=1e-8)
    assert np.isclose(sim.u[1, 0, 1, 0], -sim.u[0, 0, 1, 0], rtol=1e-8) and abs(sim.u[2]).max() < 1e-14
    r = sim.sample()
    assert np.isclose(r["line_share"], 1.0, atol=1e-12) and np.isclose(r["R_line_12"], r["R_12"], rtol=1e-12)
    assert max(abs(r[f"Pi_{p}_{n}"]) for p in ("rapid", "slow") for n in hst_dns.NAMES) < 1e-12 * r["k"]


def test_the_run_driver_prints_nothing_that_gives_a_mean(tmp_path, capsys):
    import hst_dns_run
    hst_dns_run.main(["--ckpt", str(tmp_path / "p.npz"), "--grid", "24", "24", "24", "--box", "6", "4", "2", "--re-z",
                      "200", "--energy", "0.1", "--k-peak", "4", "--every", "0.1", "--t-end", "2", "--R", "-1",
                      "--save-minutes", "0", "--workers", "1"])
    said = capsys.readouterr().out
    assert "share of -uv" in said and "k_max eta" in said and "steps per shear time" in said
    for word in ("Re_lambda", "P_over_eps", "Sk_over_eps", "S k/eps", " k 0.", "P/(S k)", "eps/(S k)"):
        assert word not in said
    with np.load(tmp_path / "p.npz") as z:
        keys, series = list(z["keys"]), z["series"]
    mean = {n: series[:, keys.index(n)].mean() for n in ("k", "R_12", "eps")}
    for secret in (mean["k"], mean["R_12"] / (2 * mean["k"]), mean["eps"] / mean["k"]):
        assert f"{abs(secret):.2e}" not in said and f"{abs(secret):.3f}" not in said.split("fluctuation")[0]


def test_a_pause_at_any_step_changes_neither_field_nor_samples(tmp_path, capsys):
    """pause after step n, for every n of the run's first 39 (samples fall due at some of them), then finish."""
    import hst_dns_run
    args = ["--grid", "24", "24", "24", "--box", "6", "4", "2", "--re-z", "200", "--energy", "0.1", "--k-peak", "4",
            "--every", "0.1", "--workers", "1", "--t-end", "1.5"]
    hst_dns_run.main(["--ckpt", str(tmp_path / "a.npz")] + args)
    capsys.readouterr()                                              # the whole run's own "done:" line
    with np.load(tmp_path / "a.npz") as a:
        u, series = a["u"], a["series"]
    for n in range(1, 40):
        ckpt = str(tmp_path / f"p{n}.npz")
        hst_dns_run.main(["--ckpt", ckpt, "--max-steps", str(n)] + args)
        assert "paused:" in capsys.readouterr().out
        hst_dns_run.main(["--ckpt", ckpt] + args)
        assert "done:" in capsys.readouterr().out
        with np.load(ckpt) as b:
            assert np.array_equal(b["u"], u) and np.array_equal(b["series"], series), f"paused after step {n}"


def test_the_wall_time_pause(tmp_path, capsys):
    import hst_dns_run
    args = ["--ckpt", str(tmp_path / "w.npz"), "--grid", "24", "24", "24", "--box", "6", "4", "2", "--re-z", "200",
            "--energy", "0.1", "--k-peak", "4", "--workers", "1", "--t-end", "1.5", "--wall-minutes", "1e-9"]
    hst_dns_run.main(args)
    assert "paused: " in capsys.readouterr().out


def test_the_line_mode_s_dissipation():
    """only the line mode present: its dissipation tensor is the whole one, 2 nu kz^2 of its stresses."""
    Lz, nu = np.pi, 0.02
    sim = hst_dns.HST((12, 12, 12), (2 * np.pi, 3.0, Lz), S=1.0, nu=nu, workers=1)
    sim.u[0, 0, 1, 0] = sim.u[0, 0, -1, 0] = 0.1
    sim.u[1, 0, 1, 0] = sim.u[1, 0, -1, 0] = -0.05
    r = sim.sample()
    for n in ("11", "22", "12"):
        assert np.isclose(r[f"eps_line_{n}"], r[f"eps_{n}"], rtol=1e-12)
        assert np.isclose(r[f"eps_line_{n}"], 2 * nu * (2 * np.pi / Lz) ** 2 * r[f"R_line_{n}"], rtol=1e-12)


def test_a_checkpoint_with_fewer_columns_still_resumes(tmp_path, capsys):
    """a run started before a column was added keeps its columns."""
    import hst_dns_run
    ckpt = str(tmp_path / "o.npz")
    args = ["--ckpt", ckpt, "--grid", "24", "24", "24", "--box", "6", "4", "2", "--re-z", "200", "--energy", "0.1",
            "--k-peak", "4", "--every", "0.1", "--workers", "1"]
    hst_dns_run.main(args + ["--t-end", "0.7"])
    with np.load(ckpt) as z:
        old = dict(z)
    keep = [i for i, k in enumerate(old["keys"]) if not k.startswith("eps_line_")]
    old["keys"], old["series"] = old["keys"][keep], old["series"][:, keep]
    np.savez(ckpt, **old)
    hst_dns_run.main(args + ["--t-end", "1.5"])
    with np.load(ckpt) as z:
        assert list(z["keys"]) == list(old["keys"]) and len(z["series"]) > len(old["series"])
    assert "done:" in capsys.readouterr().out


class _Sim:
    """what public() asks of a solver."""

    def kmax_eta(self, eps):
        return 1.5


def _made_up(series_11_22, dt=0.5):
    """sample rows with k = 1 and the given (Pi_rapid_11 - Pi_rapid_22) / (S k); nothing else moves."""
    rows = []
    for i, x in enumerate(series_11_22):
        r = dict(t=i * dt, k=1.0, eps=0.3, line_share=0.1, R_line_12=-0.01)
        for n in hst_dns.NAMES:
            r.update({f"{name}_{n}": 0.0 for name in ("R", "P", "residual", "dropped", "Pi_rapid", "Pi_slow", "eps")})
        r.update(R_11=1.0, R_22=0.6, R_33=0.4, R_12=-0.3, Pi_rapid_11=x / 2, Pi_rapid_22=-x / 2)
        rows.append(r)
    return rows


def test_fluctuation_and_decorrelation_of_the_rapid_11_minus_22():
    """a made-up series with known standard deviation and integral time (first-order autoregression)."""
    import hst_dns_run
    rng = np.random.default_rng(5)
    a, sd, n, dt = 0.9, 0.02, 40000, 0.5
    x = np.empty(n)
    x[0] = 0.0
    for i in range(1, n):
        x[i] = a * x[i - 1] + sd * np.sqrt(1 - a * a) * rng.standard_normal()
    line = next(s for s in hst_dns_run.public(_made_up(0.05 + x, dt), 1.0, _Sim()) if "Pi_rapid_11-22/Sk" in s)
    std, time = float(line.split("(std) ")[1].split(";")[0]), float(line.split("decorrelation S t ")[1])
    assert abs(std / sd - 1) < 0.05
    assert abs(time / ((1 + a) / (1 - a) * dt) - 1) < 0.15              # 9.5 shear times
    assert "0.05" not in line                                             # the mean is not in it


def test_the_pilot_s_drift_test():
    """plan section 5: against the same calculation done as the plan's reference does it (one sample per shear time), on
    made-up records without and with a known drift in ln k."""
    import hst_dns_run
    from scipy.stats import ttest_ind
    rng = np.random.default_rng(3)
    noise = rng.normal(0, 0.1, 300)
    for drift, passes in ((0.0, True), (0.5, False)):
        lnk = noise + drift * np.linspace(0, 1, 300)
        rows = _made_up(np.zeros(300), dt=1.0)
        for i, r in enumerate(rows):
            r["t"], r["k"] = 100.0 + i, float(np.exp(lnk[i]))
        b = lnk.reshape(10, 30).mean(1)
        want = ttest_ind(b[:5], b[5:]).pvalue
        got = hst_dns_run.drift_p(rows, 1.0, 100.0)
        assert np.isclose(got, want, rtol=1e-10) and (got > 0.01) == passes
        line = next(s for s in hst_dns_run.public(rows, 1.0, _Sim(), 100.0) if "drift test" in s)
        assert f"p = {want:.3g}" in line and ("pass" if passes else "FAIL") in line and f"{lnk.mean():.3f}" not in line
    short = rows[:250]
    assert hst_dns_run.drift_p(short, 1.0, 100.0) is None and hst_dns_run.drift_p(rows, 1.0, 0.0) is None
    longer = rows + [dict(rows[-1], t=100.0 + 500)]
    assert hst_dns_run.drift_p(longer, 1.0, 100.0) is None
    assert "not applicable" in next(s for s in hst_dns_run.public(short, 1.0, _Sim(), 100.0) if "drift test" in s)
