"""Card 'the slack line', second version.  Screen grade.  Run from the repository root.

    q = y^2 |t|                                   (a patch's own Reynolds number, squared)
    M = 0.160801 y^2 [1 - exp(-sqrt(q / 635.04))]^2  min(|t|, 1)^1.278  a^0.704      (M = mixing length squared)
    S = 2 t / (1 + sqrt(1 + 4 M |t|))             (a = area ratio: 1 flat, 1 - y/R inside a pipe)
No constant is set here.  Channel and pipe are solved only through ../starter.py.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import starter  # noqa: E402

HEIGHTS, WINDOW = starter.AT, np.arange(10.0, 41.0, 2.0)
BL = starter.ROOT / "data/bl_dns"
np.seterr(divide="ignore", invalid="ignore")
FLOWS = [("channel", 109), ("channel", 150), ("pipe", 181), ("pipe", 361), ("pipe", 550), ("pipe", 1000), ("plate", 252), ("plate", 359)]
tally = []


def tension(y, t, how):
    """the tension that cuts the length, and its power on the squared length"""
    m = np.minimum(np.abs(t), 1.0)
    if how == "G1":
        return m ** 1.278
    if how == "G2":                                   # the patch's speed alone: length as the root of the tension
        return m
    if how == "G3":                                   # the line feels its mean tension from the wall up to y
        total = np.concatenate([[t[0] * y[0]], t[0] * y[0] + np.cumsum(np.diff(y) * (t[1:] + t[:-1]) / 2)])
        mean = np.where(y > 0, total / np.maximum(y, 1e-300), t[0])
        return np.minimum(np.abs(mean), 1.0) ** 1.278
    return np.ones_like(y)                            # "off": no slackening


def law(y, t, area, how):
    q = y ** 2 * np.abs(t)
    M = 0.160801 * y ** 2 * np.expm1(-np.sqrt(q / 635.04)) ** 2 * tension(y, t, how) * np.clip(area, 0, None) ** 0.704
    return 2 * t / (1 + np.sqrt(1 + 4 * M * np.abs(t)))


def run(flow, Re, how, n=4000):
    """y, S, tension, U+ (bulk; plate: at the edge)"""
    if flow == "plate":
        d = np.loadtxt(BL / f"vel_{ {252: '0670', 359: '1000'}[Re]}_dns.prof", comments="%")
        y = np.concatenate([[0.0], np.geomspace(0.02, Re, n)])
        t = np.interp(y, d[:, 1], d[:, 12] - d[:, 6])
        S = law(y, t, 1.0, how)
        return y, S, t, float(np.sum(np.diff(y) * (S[1:] + S[:-1]) / 2))
    if flow == "pipe":
        y, S, _, U = starter.solve(flow, Re, lambda y, t, h: law(y, t, 1 - y / h, how), n=n, pipe_term="area ratio a^0.704 on the squared length")
    else:
        y, S, _, U = starter.solve(flow, Re, lambda y, t, h: law(y, t, 1.0, how), n=n)
    return y, S, 1 - y / Re, U


def pick(y, q, pts):
    return np.interp(np.log(pts), np.log(y[1:]), q[1:])


def main():
    data = starter.table(show=False)
    pk = {181: "pipe 181", 361: "pipe 361", 550: "pipe 550", 1000: "pipe 999"}
    measured = {("plate", 252): data["plate Re_theta 0670"], ("plate", 359): data["plate Re_theta 1000"]}
    for r in pk:
        measured["pipe", r] = data[min((k for k in data if k.startswith("pipe")), key=lambda k: abs(int(k.split()[1]) - r))]
    measured["channel", 109] = (-np.log([.71, .72, .72, .71, .71, .72, .70]), np.log([1.01, 1.06, 1.12, 1.18, 1.19, 1.15, 1.12]))
    measured["channel", 150] = (-np.log([.80, .81, .82, .82, .82, .83, .80]), np.log([1.01, 1.03, 1.07, 1.10, 1.09, 1.07, 1.06]))

    refs = {}
    for how in ("G1", "G2", "G3", "off"):
        y, S, t, U = run("channel", 5186, how)
        ref = refs[how] = (y, S, np.sqrt(np.maximum(t - S, 1e-300)) / S)
        d = np.loadtxt(starter.ROOT / "data/wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
        ud = np.trapezoid(np.append(d[:, 2], d[-1, 2]), np.append(d[:, 1], 5186)) / 5186
        print(f"\n== {how}: channel 5186 U_b+ {U:.4f}, data {ud:.4f}")
        miss = []
        for flow, Re in FLOWS:
            y, S, t, U = run(flow, Re, how)
            short = -np.log(pick(y, np.sqrt(np.maximum(t - S, 1e-300)) / S, HEIGHTS) / pick(ref[0], ref[2], HEIGHTS))
            rise = np.mean(np.log(pick(y, S, WINDOW) / pick(ref[0], ref[1], WINDOW)))
            seen = np.mean(np.interp(WINDOW, HEIGHTS, measured[flow, Re][1]))
            miss.append(rise - seen)
            tally.append((how, flow, Re))
            print(f"   {flow:8s}{Re:5d} " + " ".join(f"{v:+.3f}" for v in short) + f" | rise {rise:+.3f} data {seen:+.3f} | U+ {U:.3f}")
        print(f"   rms of rise - data: {np.sqrt(np.mean(np.square(miss))):.4f}")
    print("\ndata, -ln(l/l5186)")
    for key in FLOWS:
        print(f"   {key[0]:8s}{key[1]:5d} " + " ".join(f"{v:+.3f}" for v in measured[key][0]))

    print("\npipe data U_b+:", end="")
    for n in (180, 360, 550, 1000):
        d = np.loadtxt(starter.ROOT / f"data/wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
        w = np.clip(1 - d[:, 1] / d[-1, 1], 0, None)
        U = np.concatenate([[0], np.cumsum(np.diff(d[:, 1]) * (-d[1:, 6] - d[:-1, 6]) / 2)])
        print(f"  {n}: {np.trapezoid(U * w, d[:, 1]) / np.trapezoid(w, d[:, 1]):.3f}", end="")
    print()
    print("\ntwo resolutions, G1 (U+ at 4000, 8000)")
    for flow, Re in FLOWS:
        print(f"   {flow} {Re}: {run(flow, Re, 'G1')[3]:.4f} {run(flow, Re, 'G1', 8000)[3]:.4f}")

    print("\npipe over channel at equal stress and h: ln(l_pipe/l_channel) = 0.352 ln(1 - y/h), h = 181, y+ 5 7 10 15 20 30 40")
    print("   " + " ".join(f"{0.352 * np.log(1 - v / 181):+.3f}" for v in HEIGHTS))
    print("\nthought experiments: E1, E2 mean ln(S/S own 5186) y+ 10..40; E3 ln(S/S own channel 1400) at y+ 15, 25, 70")
    for how, ref in refs.items():
        f = lambda y, t, h: law(y, t, 1.0, how)
        line = []
        for w in ("E1", "E2"):
            y, t, S = starter.forced(w, f)
            line.append(f"{w} {np.mean(np.log(pick(y, S, WINDOW) / pick(ref[0], ref[1], WINDOW))):+.3f}")
        y, t, S = starter.forced("E3", f)
        y0, S0 = starter.solve("channel", 1400, lambda y, t, h: law(y, t, 1.0, how))[:2]
        line += [f"E3 y+{q} {np.log(pick(y, S, q) / pick(y0, S0, q)):+.3f}" for q in (15, 25, 70)]
        print(f"   {how:4s} " + "  ".join(line))
    y, t, S = starter.forced("E2", lambda y, t, h: law(y, t, 1.0, "G1"))
    print("   G1 E2 by height, ln(S/S5186) at y+ 5 10 15 20 30 40: " + " ".join(f"{np.log(pick(y, S, q) / pick(refs['G1'][0], refs['G1'][1], q)):+.3f}" for q in (5, 10, 15, 20, 30, 40)))

    print("\nthin cylinder, t = R/(R+y), a = 1+y/R: -ln(l/l at t=1) at y+ 15 20 30")
    for R in (21, 43):
        out = []
        for y in (15.0, 20.0, 30.0):
            t, a = R / (R + y), 1 + y / R
            full = -np.expm1(-np.sqrt(y * y * t / 635.04)) * np.sqrt(t ** 1.278 * a ** 0.704)
            out.append(-np.log(full / -np.expm1(-np.sqrt(y * y / 635.04))))
        print(f"   R {R}: " + " ".join(f"{v:+.3f}" for v in out))
    print("\nplane wall, stress rising as 1 + y/181: -ln(l/l at constant stress) at y+ 5 15 30:",
          " ".join(f"{-np.log(np.expm1(-np.sqrt(y * y * (1 + y / 181) / 635.04)) / np.expm1(-np.sqrt(y * y / 635.04))):+.3f}" for y in (5.0, 15.0, 30.0)))
    print("\nformula x condition comparisons with data in this script:", len(tally))


main()
