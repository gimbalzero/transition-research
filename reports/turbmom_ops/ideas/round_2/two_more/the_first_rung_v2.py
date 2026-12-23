"""Card 'the first rung', second version.  Screen grade.  Run from the repository root.

    z   = lowest y with  y sqrt|t(y)| = R1        (if no height gets there: where y sqrt|t| is largest)
    b   = max(y, z)
    l   = 0.401 y [1 - exp(-y sqrt|t(b)| / R1)] min(|t(b)|, 1)^0.639 a(b)^0.352
    S + l^2 S |S| = t                               (a = area ratio: 1 flat, 1 - y/R inside a pipe)
Channel and pipe are solved only through ../starter.py.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import starter  # noqa: E402

AT, BAND, DATA = starter.AT, np.arange(10.0, 41.0, 2.0), starter.ROOT / "data"
SEEN = dict(n=0)
np.seterr(divide="ignore", invalid="ignore")
PIPE = "area ratio a(b)^0.352 in the length"
CASES = (("channel 109", "channel", 109), ("channel 150", "channel", 150), ("pipe 181", "pipe", 181), ("pipe 361", "pipe", 361),
         ("pipe 550", "pipe", 550), ("pipe 1000", "pipe", 1000), ("plate 252", "plate", 252), ("plate 359", "plate", 359))


def rung(y, t, R1):
    q = y * np.sqrt(np.abs(t))
    k = int(np.argmax(q))
    if q[k] <= R1:
        return float(y[k])
    i = int(np.argmax(q > R1))
    return float(y[i - 1] + (R1 - q[i - 1]) / (q[i] - q[i - 1]) * (y[i] - y[i - 1]))


def length(y, t, area, R1, form):
    """area: function of height"""
    if form == "F3":
        b = np.maximum(y, 40.0)
    elif form == "off":
        b = y
    else:
        b = np.maximum(y, rung(y, t, R1 * {"F1a": 0.75, "F1b": 1.25}.get(form, 1.0)))
    tb = np.abs(np.interp(b, y, t))
    if form == "off":                                   # the wall's own stress everywhere; the area stays local
        tb = np.ones_like(y)
    ts = np.abs(t) if form == "F2" else tb              # F2: the rung speaks to the damping only
    ab = area(y) if form == "F2" else area(b)
    return 0.401 * y * -np.expm1(-y * np.sqrt(tb) / R1) * np.minimum(ts, 1.0) ** 0.639 * np.clip(ab, 0, None) ** 0.352


def solve_t(t, l):
    return 2 * t / (1 + np.sqrt(1 + 4 * l * l * np.abs(t)))


def profile(flow, Re, R1, form, n=4000):
    if flow == "plate":
        p = np.loadtxt(DATA / f"bl_dns/vel_{ {252: '0670', 359: '1000'}[Re]}_dns.prof", comments="%")
        y = np.concatenate([[0.0], np.geomspace(0.02, Re, n)])
        t = np.interp(y, p[:, 1], p[:, 12] - p[:, 6])
        S = solve_t(t, length(y, t, np.ones_like, R1, form))
        U = np.concatenate([[0], np.cumsum(np.diff(y) * (S[1:] + S[:-1]) / 2)])
        return y, S, U, t, float(U[-1])
    area = (lambda d: 1 - d / Re) if flow == "pipe" else np.ones_like
    y, S, U, Ub = starter.solve(flow, Re, lambda y, t, h: solve_t(t, length(y, t, area, R1, form)), n=n,
                                pipe_term=PIPE if flow == "pipe" else "")
    return y, S, U, 1 - y / Re, Ub


def at(y, q, pts):
    return np.interp(np.log(pts), np.log(y[1:]), q[1:])


def fit(form):
    c = np.loadtxt(DATA / "wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
    ub = np.trapezoid(np.append(c[:, 2], c[-1, 2]), np.append(c[:, 1], 5186)) / 5186
    R1 = brentq(lambda r: profile("channel", 5186, r, form)[4] - ub, 22, 34, xtol=1e-5)
    return R1, ub


def shortening(y, S, t, ref):
    lg = np.sqrt(np.maximum(t - S, 1e-300)) / S
    yr, Sr, lr = ref
    return -np.log(at(y, lg, AT) / at(yr, lr, AT)), float(np.mean(np.log(at(y, S, BAND) / at(yr, Sr, BAND))))


def main():
    data = starter.table(show=False)
    named = {"channel 109": ([.71, .72, .72, .71, .71, .72, .70], [1.01, 1.06, 1.12, 1.18, 1.19, 1.15, 1.12]),
             "channel 150": ([.80, .81, .82, .82, .82, .83, .80], [1.01, 1.03, 1.07, 1.10, 1.09, 1.07, 1.06])}
    for k, (l, S) in named.items():
        data[k] = (-np.log(l), np.log(S))
    for label, flow, Re in CASES[2:]:
        keys = [k for k in data if k.startswith(flow)]
        if flow == "pipe":
            data[label] = data[min(keys, key=lambda k: abs(float(k.split()[1]) - Re))]
        else:
            data[label] = data[f"plate Re_theta { {252: '0670', 359: '1000'}[Re]}"]

    refs = {}
    for form in ("F1", "F1a", "F1b", "F2", "F3", "off"):
        R1, ub = fit(form)
        y, S, U, t, Ub = profile("channel", 5186, R1, form)
        ref = (y, S, np.sqrt(np.maximum(t - S, 1e-300)) / S)
        refs[form] = (R1, ref)
        print(f"\n== {form}: R1 {R1:.4f}  (U_b+ 5186 {Ub:.4f}, data {ub:.4f})")
        rises = []
        for label, flow, Re in CASES:
            y, S, U, t, Ub = profile(flow, Re, R1, form)
            short, rise = shortening(y, S, t, ref)
            d = float(np.mean(np.interp(BAND, AT, data[label][1])))
            rises.append(rise - d)
            SEEN["n"] += 1
            extra = f" rung {rung(np.linspace(0, Re, 200001), 1 - np.linspace(0, Re, 200001) / Re, R1):.1f}" if flow != "plate" and form == "F1" else ""
            print(f"   {label:12s} " + " ".join(f"{x:+.3f}" for x in short) + f" | rise {rise:+.3f} data {d:+.3f} | U+ {Ub:.3f}{extra}")
        print(f"   rms of rise - data: {np.sqrt(np.mean(np.square(rises))):.4f}")
    print("\ndata, -ln(l/l5186)")
    for label, *_ in CASES:
        print(f"   {label:12s} " + " ".join(f"{x:+.3f}" for x in data[label][0]))
    print("pipe data U_b+:", end="")
    for n in (180, 360, 550, 1000):
        p = np.loadtxt(DATA / f"wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
        w = np.clip(1 - p[:, 1] / p[-1, 1], 0, None)
        U = np.concatenate([[0], np.cumsum(np.diff(p[:, 1]) * (-p[1:, 6] - p[:-1, 6]) / 2)])
        print(f"  {n}: {np.trapezoid(U * w, p[:, 1]) / np.trapezoid(w, p[:, 1]):.3f}", end="")

    print("\n\nfinest grid check (U_b+ at 4000 and 8000 points, F1)")
    R1, ref = refs["F1"]
    for label, flow, Re in CASES:
        print(f"   {label:12s} {profile(flow, Re, R1, 'F1')[4]:.4f} {profile(flow, Re, R1, 'F1', n=8000)[4]:.4f}")

    print("\nstarter's control (no idea), rise")
    def cont(flow, Re):
        y, S, _, _ = starter.solve(flow, Re, starter.control())
        return y, S
    yr, Sr = cont("channel", 5186)
    for label, flow, Re in CASES[:2] + CASES[3:4]:
        y, S = cont(flow, Re)
        print(f"   {label:12s} {np.mean(np.log(at(y, S, BAND) / at(yr, Sr, BAND))):+.3f}")

    print("\nthought experiments: E1, E2 mean ln(S/S own 5186) y+ 10..40; E3 ln(S/S own channel 1400) at y+ 15, 25")
    for form, (R1, ref) in refs.items():
        sh = lambda y, t, h: solve_t(t, length(y, t, np.ones_like, R1, form))
        line = []
        for w in ("E1", "E2"):
            y, t, S = starter.forced(w, sh)
            line.append(f"{w} {np.mean(np.log(at(y, S, BAND) / at(ref[0], ref[1], BAND))):+.3f}")
        y, t, S = starter.forced("E3", sh)
        y0, S0 = starter.solve("channel", 1400, sh)[:2]
        line += [f"E3 y+{q} {np.log(at(y, S, q) / at(y0, S0, q)):+.3f}" for q in (15, 25)]
        print(f"   {form:4s} " + "  ".join(line))
    R1 = refs["F1"][0]
    y, t, S = starter.forced("E2", lambda y, t, h: solve_t(t, length(y, t, np.ones_like, R1, "F1")))
    ref = refs["F1"][1]
    print("   F1 E2 by height, ln(S/S5186) at y+ 5 10 15 20 30: " + " ".join(f"{np.log(at(y, S, q) / at(ref[0], ref[1], q)):+.3f}" for q in (5, 10, 15, 20, 30)), f"rung {rung(y, t, R1):.1f}")

    print("\nthin cylinder, t = R/(R+y), area 1+y/R: -ln(l/l at t=1) at y+ 15 20 30")
    y = np.linspace(0, 400, 400001)
    for R in (21, 43):
        t = R / (R + y)
        q = -np.log(length(y, t, lambda d: 1 + d / R, R1, "F1")[1:] / length(y, np.ones_like(y), np.ones_like, R1, "F1")[1:])
        print(f"   R {R}: rung {rung(y, t, R1):.1f}  " + " ".join(f"{np.interp(v, y[1:], q):+.3f}" for v in (15, 20, 30)))
    print("\nlowest half height with a rung, channel and pipe: R1 * 3 sqrt(3) / 2 =", round(R1 * 1.5 * np.sqrt(3), 2))
    print("\nformula x condition comparisons with data in this script:", SEEN["n"])


main()
