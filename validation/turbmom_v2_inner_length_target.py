"""The slope of the mean velocity at y+ 60 to 100 in every held source, and its band by SPEC section 5.  Rule fixed in
reports/turbmom_ops/b1d/v2_inner_length.md section 1 (commit a14f3a02) before this ran.  Data only: no model value is read."""
import glob
import re
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

D = Path(__file__).resolve().parents[1] / "data"
KAPPA, POWER, WINDOW = 0.401, 0.639, np.linspace(60, 100, 201)


def table(path):
    out = []
    for line in open(D / path, errors="replace"):
        try:
            out.append([float(v) for v in line.split()])
        except ValueError:
            continue
    n = max(set(map(len, out)), key=[len(r) for r in out].count)
    return np.array([r for r in out if len(r) == n and n > 3])


def sets():
    """(flow, source, y+, U+, dU/dy or None, -uv or None, Re_tau): wall outward, half width only."""
    for Re, folder, end in ((550, "channel_dns_lm2015", "txt"), (1000, "wall_budget_dns/channel_lee_moser", "dat"),
                            (2000, "channel_dns_lm2015", "txt"), (5200, "wall_budget_dns/channel_lee_moser", "dat")):
        a = table(f"{folder}/LM_Channel_{Re:04d}_mean_prof.{end}")
        uv = -table(f"{folder}/LM_Channel_{Re}_vel_fluc_prof.dat")[:, 5] if end == "dat" else None
        yield "channel", "Lee & Moser", a[:, 1], a[:, 2], a[:, 3], uv, a[-1, 1] / a[-1, 0]
    for Re in (550, 950, 2000):
        a = table(f"channel_dns/hoyas_jimenez_Re{Re}.prof")
        yield "channel", "Hoyas & Jimenez", a[:, 1], a[:, 2], a[:, 6], -a[:, 10], a[-1, 1] / a[-1, 0]
    a = table("channel_dns/lozano_jimenez_Re4200.prof")
    yield "channel", "Lozano-Duran & J.", a[:, 1], a[:, 2], a[:, 6], -a[:, 10], a[-1, 1] / a[-1, 0]
    for Re in (550, 1000, 2000, 4000):
        a = table(f"channel_dns_bpo2014/bpo_chann{Re}.dat")
        yield "channel", "Bernardini et al.", a[:, 1], a[:, 2], None, -a[:, 6], a[-1, 1] / a[-1, 0]
    for Re in (550, 1000, 2000, 3000, 6000):
        a = table(f"open_channel_dns/oc_Retau{Re}_profiles.dat")
        yield "open channel", "Pirozzoli 2023", a[:, 0], a[:, 1], None, a[:, 5], OC[Re]
    for Re in (550, 1000):
        a = table(f"wall_budget_dns/pipe_el_khoury/pipe_{Re}.dat")
        a = a[np.argsort(a[:, 1])]
        S = -a[:, 6]
        U = np.r_[0, np.cumsum(np.diff(a[:, 1]) * (S[1:] + S[:-1]) / 2)] + a[0, 1]
        yield "pipe", "El Khoury et al.", a[:, 1], U, S, a[:, 5], np.median(a[1:, 1] / a[1:, 0])
    for f in sorted(glob.glob(str(D / "pipe_dns/Pipe_profiles_Retau*.dat")), key=lambda f: int(re.findall(r"\d+", f)[-1])):
        a = table(Path(f).relative_to(D))
        Rt = float(re.search(r"Friction Reynolds number\s*=\s*([\d.E+]+)", open(f).read())[1])
        yield "pipe", "Pirozzoli 2024", a[:, 0], a[:, 1], None, a[:, 6], Rt
    for Re in (507, 986):
        a = table(f"couette_dns/coue{Re}.dat")
        yield "Couette", "Pirozzoli 2014", a[:, 1], a[:, 2], None, -a[:, 6], a[-1, 1] / a[-1, 0]
    a = table("couette_dns_lee_moser2018/LM_Couette_R0500_100PI_mean_prof.txt")
    uv = -table("couette_dns_lee_moser2018/LM_Couette_R0500_100PI_vel_fluc_prof.txt")[:, 5]
    yield "Couette", "Lee & Moser 2018", a[:, 1], a[:, 2], a[:, 3], uv, a[-1, 1] / a[-1, 0]
    for Re in (1000, 2000):
        a = table(f"couette_dns/Cou{Re}.16pi.avg.txt")
        a = a[a[:, 0] <= 1.0001]
        yield "Couette", "Hoyas & Oberlack", a[:, 1], a[:, 2], a[:, 7], -a[:, 6], a[-1, 1] / a[-1, 0]
    for Re in (2000, 3030, 4060):
        f = f"bl_dns/vel_{Re}_dns.prof"
        a = table(f)
        Rt = float(re.search(r"Re_\{\\tau\}\s*=\s*([\d.]+)", open(D / f).read())[1])
        yield "layer", "Schlatter & Orlu", a[:, 1], a[:, 2], a[:, 12], -a[:, 6], Rt
    for Re in (4000, 5000, 6500):
        a = np.genfromtxt(D / f"bl_zpg_sillero2013/profile_ReTheta_{Re}.csv", delimiter=",", comments="#", skip_header=1)
        a = a[np.isfinite(a[:, 1])]
        yield "layer", "Sillero et al.", a[:, 1], a[:, 2], a[:, 3], -a[:, 7], np.median(a[1:, 1] / a[1:, 0])


OC = {}
for Re in (550, 1000, 2000, 3000, 6000):
    OC[Re] = float(open(D / f"open_channel_dns/oc_Retau{Re}_flowprop.dat").read().splitlines()[-1].split()[1])


def measure(flow, y, U, S, uv, Rt):
    keep = np.r_[True, np.diff(y) > 0]
    y, U = y[keep], U[keep]
    spline = CubicSpline(y, U)
    given = None if S is None else CubicSpline(y, S[keep])
    slope = given or spline.derivative()
    tau = lambda x: np.ones_like(x) if flow == "Couette" else 1 - x / Rt
    beta = lambda x: x * slope(x)
    q1 = beta(WINDOW).mean()
    near = np.linspace(40, 150, 1101)
    low = int(np.argmin(beta(near)))
    q2 = np.nan
    if Rt >= 2990:
        log = np.geomspace(200, 0.1 * Rt, 400)
        q2 = q1 / beta(log).mean() - 1
    uvw = CubicSpline(y, uv[keep])(WINDOW) if uv is not None else None
    stress = uvw if flow == "layer" else tau(WINDOW) - slope(WINDOW)
    power = 0 if flow in ("Couette", "layer") else POWER
    q3 = (np.sqrt(stress) / (slope(WINDOW) * KAPPA * WINDOW * tau(WINDOW) ** power)).mean() - 1
    second = [np.nan if given is None else (WINDOW * spline(WINDOW, 1)).mean()]
    second.append(np.nan if uv is None or flow == "layer" else (WINDOW * (tau(WINDOW) - uvw)).mean())
    return dict(q1=q1, dip=beta(near)[low], at=near[low], q2=q2, q3=q3, spline=second[0], momentum=second[1])


def grid_check(rows):
    """Point 7 of the rule: does halving the radial spacing move the pipe of Pirozzoli 2024 toward El Khoury's?"""
    print("\nPIPE AT Re_tau 1132, SAME GROUP: grid and length")
    pipe = {r[2]: r[3]["q1"] for r in rows if r[1] == "El Khoury et al."}
    (x0, q0), (x1, q1) = sorted(pipe.items())
    ref = q1                                   # 999 is the nearest; 1132 lies outside El Khoury's span, so no interpolation is possible
    print(f"El Khoury Q1 {q0:.3f} at {x0:.0f}, {q1:.3f} at {x1:.0f}; reference: the value at {x1:.0f}")
    got = {}
    for name, f in (("base, 164 points", "pipe_dns/Pipe_profiles_Retau1140.dat"), ("328 points", "pipe_dns/checks_retau1140/Pipe_profile_Retau1140_FY.dat"),
                    ("30R long", "pipe_dns/checks_retau1140/Pipe_profile_Retau1140_L.dat"), ("45R long", "pipe_dns/checks_retau1140/Pipe_profile_Retau1140_LL.dat")):
        a = table(f)
        m = measure("pipe", a[:, 0], a[:, 1], None, a[:, 6], 1132.2)
        got[name] = m["q1"]
        i = np.argmin(abs(a[:, 0] - 80))
        print(f"  {name:18s} Q1 {m['q1']:.3f}  dip {m['dip']:.3f} at {m['at']:.0f}  by total stress less -uv {m['momentum']:.3f}  spacing at y+ 80: {a[i + 1, 0] - a[i, 0]:.1f}")
    moved = (got["base, 164 points"] - got["328 points"]) / (got["base, 164 points"] - ref)
    print(f"  halving the spacing closes {100 * moved:.0f}% of the distance to El Khoury (0.5 or more: grid effect; below 0.25: not the grid)")
    b = table("pipe_dns/checks_retau1140/pipe_tke_budget_Retau1140.dat")
    r = 1132.2 - b[:, 0]
    whole = lambda f: np.trapezoid(f * r, b[:, 0])
    print(f"  k budget of the base run: dissipation over production, whole section {whole(b[:, 2]) / whole(b[:, 1]):.3f} (exact: 1)")
    for lo, hi in ((0, 30), (30, 60), (60, 100), (100, 300), (300, 1132)):
        s = (b[:, 0] >= lo) & (b[:, 0] <= hi)
        print(f"    y+ {lo:4d} to {hi:4d}: production less dissipation {np.trapezoid(((b[:, 1] - b[:, 2]) * r)[s], b[s, 0]) / whole(b[:, 1]) * 100:+6.2f}% of the whole production;"
              f"  dissipation/production {np.trapezoid(b[s, 2] * r[s], b[s, 0]) / np.trapezoid(b[s, 1] * r[s], b[s, 0]):.3f}")


def main():
    rows = []



    print("\nflow          source              Re_tau   Q1    dip    at y+   Q2,%   15a,%   Q1 by spline  Q1 by total stress less -uv")
    for flow, src, y, U, S, uv, Rt in sets():
        m = measure(flow, y, U, S, uv, Rt)
        used = Rt >= 900
        rows.append((flow, src, Rt, m, used))
        print(f"{flow:13s} {src:18s} {Rt:7.0f}  {m['q1']:.3f}  {m['dip']:.3f}  {m['at']:5.1f}  {100 * m['q2']:6.1f} {100 * m['q3']:6.1f}   "
              f"{m['spline']:10.3f}  {m['momentum']:10.3f}{'' if used else '   (below 900, not used)'}")
    good = [r for r in rows if r[4]]
    print("\nBAND OF Q1 PER FLOW.  b: largest difference to an independent source, within 2% in Re_tau or interpolated in ln Re_tau inside its span; c: own second route")
    for flow, own in (("channel", "Lee & Moser"), ("pipe", "El Khoury et al."), ("Couette", "Hoyas & Oberlack"), ("layer", "Sillero et al."), ("open channel", "Pirozzoli 2023")):
        for _, _, Rt, m, _ in [r for r in good if r[0] == flow and r[1] == own]:
            b = []
            for other in {r[1] for r in rows if r[0] == flow} - {own}:
                xs = sorted((r[2], r[3]["q1"]) for r in rows if r[0] == flow and r[1] == other)
                X, Q = np.log([x[0] for x in xs]), [x[1] for x in xs]
                near = [q for x, q in xs if abs(x / Rt - 1) < 0.02]
                if near:
                    b.append((near[0], other, "within 2%"))
                elif len(xs) > 1 and X[0] < np.log(Rt) < X[-1]:
                    b.append((float(np.interp(np.log(Rt), X, Q)), other, "interpolated"))
            wb = max((abs(q / m["q1"] - 1) for q, *_ in b), default=np.nan)
            wc = np.nanmax([abs(m[k] / m["q1"] - 1) if np.isfinite(m[k]) else 0 for k in ("spline", "momentum")])
            print(f"{flow:13s} {Rt:6.0f}  centre {m['q1']:.3f}  b {100 * wb:4.1f}%  c {100 * wc:4.1f}%   " + "; ".join(f"{o} {q:.3f} ({h})" for q, o, h in sorted(b, key=lambda t: t[1])))
    q1 = np.array([r[3]["q1"] for r in good])
    out = np.array([r[1] in ("Pirozzoli 2023", "Pirozzoli 2024") for r in good])
    q2 = np.array([r[3]["q2"] for r in good])
    for name, sel in (("all flows, outliers in", out | ~out), ("without the two sets", ~out), ("the two sets alone", out)):
        z = q2[sel & np.isfinite(q2)]
        print(f"{name:24s} n {sel.sum():2d}  Q1 {q1[sel].min():.3f} to {q1[sel].max():.3f}, mean {q1[sel].mean():.3f}, sd {q1[sel].std(ddof=1):.3f};  "
              f"Q2 {100 * z.min():.1f} to {100 * z.max():.1f}% (n {len(z)})")
    grid_check(rows)
    print("\nPlain log law, for scale: Q1 = 1/kappa =", ", ".join(f"{1 / k:.3f} (kappa {k})" for k in (0.384, 0.39, 0.401, 0.41)))


main()
