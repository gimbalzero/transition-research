"""Screen S-DAMP-3: the buffer layer set by one driving eddy (ideas/v2_low_re_damping.md, section 8).  Screen-grade.
Version 1's constants, unchanged.  Second candidate form; S-DAMP-1 was the first.  The form was written after S-DAMP-2 and the
split of S-DAMP-1 were read, so L2 is a check of consistency; L1 was not solved for this form before these lines.
Lines, written and committed before the first run:
  L1  friction at equal bulk Reynolds number within 2% (channel Re_tau 150, pipe Re_b 5300 and 11700), 3% (channel 109).
  L2  share of the U_b+ error from y+ 5 to 30, at equal Re_tau, within 1% of U_b of its own value in the pipe at Re_tau 1000, in
      all four low-Re flows: the inner error no longer depends on Reynolds number.
  L3  the core error, U_c+ - U+(half depth), no more than 0.5% of U_c+ above version 1's (the form does not repair the core).
  L4  no data: friction at equal bulk Reynolds number moves by at most 1% at Re_tau 1000 and 0.2% at 10000.
  L5  zero-pressure-gradient layer at Re_tau 252 and 359: the form's length on the measured stress falls, over y+ 5 to 15 and
      against channel Re_tau 5200, by no more than 3 points more than the simulation's.
Any line missed: the form is not the repair as it stands."""
raise RuntimeError("closed 2026-12-23: this script solves candidates at channel Re_tau 1000 (open-channel row 19) without the row guard, also when it is only "
                   "imported. Reason: reports/turbmom_ops/b1d/screens/low_re_unguarded.md. The version that made the committed output: commit b9253d58.")
import contextlib
import io
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / "src"), str(HERE)]
where = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "data/sources/kasagi")
from turbmom import eddy_damping as E  # noqa: E402

sys.argv = ["", where]
with contextlib.redirect_stdout(io.StringIO()), np.errstate(all="ignore"):
    import low_re_eddy_damping as first
    import low_re_length_cause as cause

FORMS = (("version 1", False), ("driver", "driver"))


def khoury(n, half):
    t = np.loadtxt(ROOT / f"data/wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
    y, S = t[:, 1], np.abs(t[:, 6])
    return dict(Rt=y.max() / t[:, 0].max(), half=half, y=y, yf=y, S=S, pipe=True,
                U=np.r_[0.0, np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])


def split(data, form):
    """U_b+ error by y+ band, % of U_b, and the core error, % of U_c, at the simulation's Re_tau."""
    Rt, pipe = data["Rt"], data["pipe"]
    y, U, S, _ = E.linear_stress(Rt, 3200, pipe, form)
    w = (1 - y / Rt) ** (2 if pipe else 1)
    Sd = np.interp(y, data["yf"], data["S"])
    run = lambda f: np.r_[0.0, np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(y))]  # noqa: E731
    err, Ub = run((S - Sd) * w), run(Sd * w)[-1]
    at = np.interp([5, 30, Rt], y, err)
    core = (U[-1] - np.interp(Rt / 2, y, U)) - (data["U"][-1] - np.interp(Rt / 2, data["y"], data["U"]))
    return 100 * (at[1] - at[0]) / Ub, 100 * (at[2] - at[1]) / Ub, 100 * core / data["U"][-1]


flows = [("channel 109", first.kasagi("CH12__PG.WL6")), ("channel 150", first.kasagi("CH12__PG.WL7")),
         ("pipe 181", khoury(180, 2650.0)), ("pipe 361", khoury(360, 5850.0)), ("pipe 550", khoury(550, 9500.0)),
         ("pipe 1000", khoury(1000, 18850.0))]
print("Screen S-DAMP-3 (screen-grade)")
print("flow         form        L1 friction % (800, 1600)  L2 error y+ 5-30  above 30, % of U_b  L3 core, % of U_c")
for label, data in flows:
    for form, key in FORMS:
        cf = [E.wall_stress_change(E.friction_at_bulk(data["half"], data["Rt"], n, data["pipe"], key), data["Rt"])
              for n in (800, 1600)]
        a, b, c = split(data, key)
        print(f"{label:12s} {form:10s}  {cf[0]:+8.2f} {cf[1]:+8.2f}  {a:16.2f}  {b:16.2f}  {c:18.2f}")
print("\nL4: friction change from version 1 at equal bulk Reynolds number")
for Rt in (1000.0, 10000.0):
    half = Rt * E.linear_stress(Rt, 3200)[3]
    out = [E.wall_stress_change(E.friction_at_bulk(half, Rt, n, False, "driver"), E.friction_at_bulk(half, Rt, n))
           for n in (1600, 3200)]
    print(f"  channel Re_tau {Rt:.0f}: {out[0]:+.3f}% (1600) {out[1]:+.3f}% (3200)")

print("\nL5: fall of the length over y+ 5 to 15 against channel Re_tau 5200, %: simulation, version 1, driver")


def on_data(y, S, uv, form):
    keep = y < 150
    y, S, uv = y[keep], S[keep], np.abs(uv[keep])
    return np.interp(cause.GRID, y, E.length(y, y, S + uv, 1.0, form))


m = np.loadtxt(cause.B / "channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
f = np.loadtxt(cause.B / "channel_lee_moser/LM_Channel_5200_vel_fluc_prof.dat", comments="%")
for name in ("0670", "1000", "2000"):
    t = np.loadtxt(ROOT / f"data/bl_dns/vel_{name}_dns.prof", comments="%")
    sim = 1 - np.mean(cause.reading(t[:, 1], t[:, 12], t[:, 6])[0] / cause.ref[0])
    mine = [1 - np.mean(on_data(t[:, 1], t[:, 12], t[:, 6], k) / on_data(m[:, 1], m[:, 3], f[:, 5], k)) for _, k in FORMS]
    print(f"  layer Re_tau {t[-1, 1] / t[-1, 0]:.0f}: {100 * sim:+.1f}  {100 * mine[0]:+.1f}  {100 * mine[1]:+.1f}")
print("\nOnset, from the form alone: d sqrt(1 - d/Re_tau) reaches A only for Re_tau above "
      f"{1.5 * np.sqrt(3) * E.V.A:.1f} (channel and pipe)")
