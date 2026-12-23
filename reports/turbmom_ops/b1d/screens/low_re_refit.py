"""Test S-DAMP-4: the driving-eddy form with A refitted once (ideas/v2_low_re_damping.md, section 15).  Screen-grade.
Written and committed before the fit.  Why a fit: A was fitted inside another damping and has no meaning in this one.
kappa, p, q, s keep version 1's values.  One fit, one form.  If any line F, H, C or B misses, this form is finished.

Step "fit": A alone, on channel Re_tau 1000 and 5200 (Lee & Moser 2015).  Objective, the one version 1 was fitted with: mean over the
  two flows of (rms of U+ - U+_sim on the simulation's points)^2.  Rounded to 0.1 and frozen in low_re_refit_A.json.
Step "predict": run only after the frozen A is committed.  Reads no simulation of the blind flows; writes low_re_refit_predictions.json.
Step "check": run only after the predictions are committed.  Opens the blind flows.

Lines (friction: C_f at equal bulk Reynolds number, % error; shares: U_b+ error at equal Re_tau, % of U_b)
  F1  the two fitted flows: friction within 1.5%.
  F2  the two fitted flows: |share from y+ 5 to 30| and |share above 30| each at most version 1's own there plus 0.25: the fit may
      not buy friction with a wrong profile.
  H1  pipe 361, 550, 1000: |friction error| at most version 1's plus 0.5.
  H2  no data: channel and pipe at Re_tau 10000: friction within 1% of version 1's.
  H3  zero-pressure-gradient layer at Re_tau 252 and 359: length over y+ 5 to 15 falls by at most 3 points more than simulated.
  C1  check, not prediction (seen, third attempt): friction within 2% at channel 150, pipe 181 and 361, 3% at channel 109.
  C2  check: share from y+ 5 to 30 within 1 of its value in the pipe at Re_tau 1000, at the four low-Re flows.
  B1  blind: annulus, eta 0.5 at Re_f 2450, eta 0.1 at Re_f 2450 and 3062 (Wang, Zhang & Zhao 2026): friction of each wall within 3%.
  B2  blind: plane channel at Re_f 2450 (same paper) within 3%; at Re_tau 100 (Kuroda, Kasagi & Hirata, CH12__PG.WL2) within 4%.
  B3  blind: mean |friction error| over the eight blind values below version 1's.
Chosen from set-up alone; no result of these flows was read by this session.  Not untouched by the project: Results 40 and 87 ran
version 1 on the annuli.  They are not rows.  The channel at 100 is an early simulation from the laboratory of the 109 and 150 cases.
Sensitivity, never used to choose: edge value 0.8 and 1.25 instead of 1, with the same frozen A."""
raise RuntimeError("closed 2026-12-23: this script solves candidates at channel Re_tau 1000 (open-channel row 19) without the row guard, also when it is only "
                   "imported. Reason: reports/turbmom_ops/b1d/screens/low_re_unguarded.md. The version that made the committed output: commit b9253d58.")
import contextlib
import io
import json
import re
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(HERE))
step = sys.argv[1]
KASAGI = ROOT / "data/sources/kasagi"
sys.argv = ["", str(KASAGI)]
with contextlib.redirect_stdout(io.StringIO()), np.errstate(all="ignore"):
    import low_re_driver_damping as third
E, V, first, cause = third.E, third.E.V, third.first, third.cause
A_FILE, P_FILE = HERE / "low_re_refit_A.json", HERE / "low_re_refit_predictions.json"
ANNULI = ((0.5, 2450.0), (0.1, 2450.0), (0.1, 3062.0))


def lee_moser(n):
    m = np.loadtxt(cause.B / f"channel_lee_moser/LM_Channel_{n}_mean_prof.dat", comments="%")
    Rt = m[-1, 1] / m[-1, 0]
    half = np.trapezoid(m[:, 2], m[:, 1])
    return dict(Rt=Rt, half=half, y=m[:, 1], U=m[:, 2], yf=m[:, 1], S=m[:, 3], pipe=False)


def friction(d, form, A=None, edge=1.0, n=1600):
    with E.rule(form, A, edge):
        return E.wall_stress_change(E.friction_at_bulk(d["half"], d["Rt"], n, d["pipe"], form), d["Rt"])


def split(d, form, A=None):
    with E.rule(form, A):
        return third.split(d, form)


def annulus(eta, Re_f, form, A=None, edge=1.0, n=1600):
    """Re_tau of the inner and outer wall (half gap)."""
    with E.rule(form, A, edge):
        out = V._annular(dict(flow="annulus_axial", alpha=eta, R_b=2 * Re_f), n, 1, 1e-9, None, 0.06)[0]
    return [Re_f * (out[k] / 2) ** 0.5 for k in ("Cf_inner", "Cf_outer")]


def channel_bulk(half, form, A=None, edge=1.0, n=1600):
    with E.rule(form, A, edge):
        return E.friction_at_bulk(half, 155.0, n, False, form)


def predictions(form, A, edge=1.0, n=1600):
    out = {f"annulus {e} {R:.0f}": annulus(e, R, form, A, edge, n) for e, R in ANNULI}
    out["channel Re_f 2450"] = [channel_bulk(2450.0, form, A, edge, n)]
    with E.rule(form, A, edge):
        out["channel Re_tau 100, half Re_b"] = [100.0 * E.linear_stress(100.0, n, False, form)[3]]
    return out


if step == "fit":
    flows = [lee_moser(1000), lee_moser(5200)]

    def objective(A):
        total = 0.0
        for d in flows:
            with E.rule("driver", A):
                y, U, _, _ = E.linear_stress(d["Rt"], 3200, False, "driver")
            keep = d["y"] > 0
            total += np.mean((np.interp(d["y"][keep], y, U) - d["U"][keep]) ** 2) / len(flows)
        return total

    best = minimize_scalar(objective, bounds=(18, 34), method="bounded", options=dict(xatol=1e-4)).x
    A = round(float(best), 1)
    A_FILE.write_text(json.dumps({"A": A, "unrounded": round(float(best), 3)}) + "\n")
    print(f"A = {best:.3f}, frozen at {A}; rms of U+ {objective(A) ** 0.5:.3f}, with 25.2 {objective(25.2) ** 0.5:.3f}")
    ok = True
    for name, d in zip(("channel 1000", "channel 5200"), flows):
        v1, new = split(d, False), split(d, "driver", A)
        f1, f2 = friction(d, False), friction(d, "driver", A)
        good = abs(f2) <= 1.5, abs(new[0]) <= abs(v1[0]) + 0.25 and abs(new[1]) <= abs(v1[1]) + 0.25
        print(f"{name}: friction version 1 {f1:+.2f}%, form {f2:+.2f}% (F1 {'held' if good[0] else 'MISSED'}) | shares y+ 5-30 "
              f"{v1[0]:+.2f} -> {new[0]:+.2f}, above 30 {v1[1]:+.2f} -> {new[1]:+.2f} (F2 {'held' if good[1] else 'MISSED'})")

if step == "predict":
    A = json.loads(A_FILE.read_text())["A"]
    rows = {"version 1": predictions(False, None), "form": predictions("driver", A),
            "form, 800 intervals": predictions("driver", A, n=800), "form, edge 0.8": predictions("driver", A, 0.8),
            "form, edge 1.25": predictions("driver", A, 1.25)}
    P_FILE.write_text(json.dumps(rows, indent=1) + "\n")
    print(f"A = {A}.  Re_tau (annulus: inner, outer, half gap); last column: half-gap Re_b at Re_tau 100")
    for k, v in rows.items():
        print(f"{k:20s}", " | ".join(" ".join(f"{x:8.2f}" for x in q) for q in v.values()))

if step == "check":
    A = json.loads(A_FILE.read_text())["A"]
    low = dict(third.flows)
    base = split(low["pipe 1000"], "driver", A)[0]
    print("flow          friction %: version 1, form | edge 0.8, 1.25 | share y+ 5-30, above 30, core (form)")
    for name, d in low.items():
        f = friction(d, False), friction(d, "driver", A), friction(d, "driver", A, 0.8), friction(d, "driver", A, 1.25)
        s = split(d, "driver", A)
        line = []
        if name in ("channel 109", "channel 150", "pipe 181", "pipe 361"):
            line += [("C1", abs(f[1]) <= (3 if name == "channel 109" else 2)), ("C2", abs(s[0] - base) <= 1)]
        if name in ("pipe 361", "pipe 550", "pipe 1000"):
            line.append(("H1", abs(f[1]) <= abs(f[0]) + 0.5))
        print(f"{name:12s} {f[0]:+7.2f} {f[1]:+7.2f} | {f[2]:+6.2f} {f[3]:+6.2f} | {s[0]:+6.2f} {s[1]:+6.2f} {s[2]:+6.2f} |",
              ", ".join(f"{k} {'held' if v else 'MISSED'}" for k, v in line))
    for pipe in (False, True):
        with E.rule(False):
            half = 1e4 * E.linear_stress(1e4, 3200, pipe)[3]
        c = friction(dict(half=half, Rt=1e4, pipe=pipe), "driver", A, n=3200)
        print(f"H2 {'pipe' if pipe else 'channel'} Re_tau 10000: {c:+.3f}% from version 1, {'held' if abs(c) <= 1 else 'MISSED'}")
    m = np.loadtxt(cause.B / "channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
    f = np.loadtxt(cause.B / "channel_lee_moser/LM_Channel_5200_vel_fluc_prof.dat", comments="%")
    for name in ("0670", "1000"):
        t = np.loadtxt(ROOT / f"data/bl_dns/vel_{name}_dns.prof", comments="%")
        sim = 100 * (1 - np.mean(cause.reading(t[:, 1], t[:, 12], t[:, 6])[0] / cause.ref[0]))
        with E.rule("driver", A):
            mine = 100 * (1 - np.mean(third.on_data(t[:, 1], t[:, 12], t[:, 6], "driver")
                                      / third.on_data(m[:, 1], m[:, 3], f[:, 5], "driver")))
        print(f"H3 layer Re_tau {t[-1, 1] / t[-1, 0]:.0f}: simulation {sim:+.1f}, form {mine:+.1f}, "
              f"{'held' if mine - sim <= 3 else 'MISSED'}")
    # the blind flows are opened here
    table = {}
    for s in (ROOT / "data/annulus_wang2026/wang2026_cases.dat").read_text().splitlines():
        if s.strip() and not s.startswith("#"):
            c = s.split()
            table[float(c[1]), float(c[3])] = float(c[4]), float(c[5])
    text = (KASAGI / "CH12__PG.WL2").read_text(errors="replace")
    half100 = float(re.search(r"Re_m\s*=\s*2\*?\s*delta\*\w+/nu\s*=\s*([\d.]+)", text).group(1)) / 2
    P = json.loads(P_FILE.read_text())
    print("blind flows, friction error %: version 1, form | edge 0.8, 1.25")
    errors = {k: [] for k in P}
    for name in P["form"]:
        for i in range(len(P["form"][name])):
            e = {}
            for k in P:
                if name.startswith("channel Re_tau"):       # equal bulk Reynolds number, solved from the measured one
                    form, A_, edge = {"version 1": (False, None, 1.0), "form": ("driver", A, 1.0), "form, 800 intervals": ("driver", A, 1.0),
                                      "form, edge 0.8": ("driver", A, 0.8), "form, edge 1.25": ("driver", A, 1.25)}[k]
                    with E.rule(form, A_, edge):
                        e[k] = E.wall_stress_change(E.friction_at_bulk(half100, 100.0, 1600, False, form), 100.0)
                else:
                    key = (1.0, 2450.0) if name.startswith("channel") else tuple(float(v) for v in name.split()[1:])
                    e[k] = E.wall_stress_change(P[k][name][i], table[key][i])
                errors[k].append(e[k])
            limit = 4 if name.startswith("channel Re_tau") else 3
            wall = (" inner", " outer")[i] if name.startswith("annulus") else ""
            print(f"{name + wall:36s} {e['version 1']:+7.2f} {e['form']:+7.2f} | {e['form, edge 0.8']:+6.2f} {e['form, edge 1.25']:+6.2f} | "
                  f"{'held' if abs(e['form']) <= limit else 'MISSED'}")
    a, b = (np.mean(np.abs(errors[k])) for k in ("version 1", "form"))
    print(f"B3 mean |error|: version 1 {a:.2f}, form {b:.2f}, {'held' if b < a else 'MISSED'}")
