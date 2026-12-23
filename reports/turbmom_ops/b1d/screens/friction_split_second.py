"""Version 1's friction miss split by height and Reynolds number, from the definition: ../friction_split_second.md (line committed first).
Written without reading low_re_shear_to_friction.py. Needs Iwamoto's two files (kept local); no number of theirs is printed but errors in %."""
import re
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tools"))
from b1d_row_guard import RowGuard  # noqa: E402

D = ROOT / "data"
KAPPA, A, P, Q = .401, 25.2, .639, .352
GX, GW = np.polynomial.legendre.leggauss(8)
notes = []
guard = RowGuard("friction split, second person", log=notes.append)


def shear(y, rt, pipe):
    """version 1: S + l^2 S^2 = 1 - y/h"""
    t = 1 - y / rt
    l = KAPPA * y * t**(P + (Q if pipe else 0)) * (1 - np.exp(-y * np.sqrt(t) / A))
    return 2 * t / (1 + np.sqrt(1 + 4 * l * l * t))


def integral(f, a, b, n=400):
    """Gauss points on panels that crowd at the wall"""
    e = a + (b - a) * np.sinh(4 * np.linspace(0, 1, n + 1)) / np.sinh(4)
    h, m = np.diff(e) / 2, (e[1:] + e[:-1]) / 2
    return float(np.sum(h[:, None] * GW * f(m[:, None] + h[:, None] * GX)))


weight = lambda rt, pipe: (lambda y: (1 - y / rt)**(2 if pipe else 1))
bulk = lambda rt, pipe, n=400: integral(lambda y: shear(y, rt, pipe) * weight(rt, pipe)(y), 0, rt, n)


def about(rt, pipe):
    """bulk Reynolds number to compare with the rows before anything is computed: a log law, right to a few per cent"""
    return (2 if pipe else 1) * rt * (np.log(rt) / KAPPA + (1.6 if pipe else 2.6))


def seen(rt, pipe, guess=None):
    """bulk velocity of version 1, one evaluation, compared with every row before it is computed (Re_tau and an estimate of Re_b) and after"""
    with guard.solve("pipe" if pipe else "plane", Re_tau=rt, Re_b=guess or about(rt, pipe)) as g:
        u = bulk(rt, pipe)
        g.result(Re_tau=rt, Re_b=(2 if pipe else 1) * rt * u)
    return u


def near_wall(rt, pipe):
    """version 1's shear used as a high-Re reference over y+ 0 to 60 only; no bulk velocity is formed, so the estimate is compared"""
    with guard.solve("pipe" if pipe else "plane", Re_tau=rt, Re_b=about(rt, pipe)) as g:
        g.result(Re_tau=rt, Re_b=about(rt, pipe))
    return lambda y: shear(y, rt, pipe)


def curve(y, S, rt):
    o = np.argsort(y)
    y, S = y[o], np.abs(S[o])
    if y[0] > 1e-9:
        y, S = np.r_[0, y], np.r_[1, S]
    if y[-1] < rt * (1 - 1e-9):
        y, S = np.r_[y, rt], np.r_[S, 0]
    return CubicSpline(y, S)


def iwamoto(n):
    text = (D / f"sources/kasagi/CH12__PG.WL{n}").read_text(errors="replace")
    rt, rm = (float(re.search(rf"{k} = 2?\*?delta\*\w+/nu = ([\d.]+)", text)[1]) for k in ("Re_tau", "Re_m"))
    rows, on = [], False
    for s in text.splitlines():
        if re.match(r"# j +y/delta +y\+ +-uv +d\(u_mean\)/dy", s):
            on = True
        elif on:
            v = s.split()
            if len(v) >= 5 and not s.startswith("#"):
                rows.append([float(x) for x in v[:5]])
            elif rows:
                break
    t = np.array(rows)
    return rt, curve(t[:, 2], t[:, 4], rt), rm / 2


def lee(f):
    m = np.loadtxt(D / f, comments="%")
    rt = m[-1, 1] / m[-1, 0]
    return rt, curve(m[:, 1], m[:, 3], rt), None


def hoyas(n):
    m = np.loadtxt(D / f"channel_dns/hoyas_jimenez_Re{n}.prof", comments="%")
    rt = m[-1, 1] / m[-1, 0]
    return rt, CubicSpline(m[:, 1], m[:, 2]).derivative(), None


def khoury(n):
    a = np.loadtxt(D / f"wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
    rt = a[:, 1].max() / a[:, 0].max()
    return rt, curve(a[:, 1], a[:, 6], rt), {180: 2650., 360: 5850.}.get(n)


def split(flow, pipe, ref, refpipe, cut=40., rt_ref=None):
    rt, S, half = flow
    w = weight(rt, pipe)
    ub = integral(lambda y: S(y) * w(y), 0, rt)
    e = lambda y: shear(y, rt, pipe) - S(y)
    high = near_wall(rt_ref or ref[0], refpipe)
    er = lambda y: high(y) - ref[1](y)
    v = np.array([integral(lambda y: er(y) * w(y), 0, cut), integral(lambda y: (e(y) - er(y)) * w(y), 0, cut), integral(lambda y: e(y) * w(y), cut, rt)])
    c, target = 2 if pipe else 1, rt * ub
    first = lambda x: c * target * (x / rt)**1.15             # Re_b near the simulation's own
    near = rt * (ub / seen(rt, pipe, first(rt)))**(1 / 1.18)     # linear estimate of the answer; the search stays within 1% of it
    x = brentq(lambda x: x * seen(x, pipe, first(x)) - target, .99 * near, 1.01 * near, xtol=1e-9)
    total = 100 * ((x / rt)**2 - 1)
    n = np.log(seen(rt * 1.01, pipe, first(rt * 1.01)) / seen(rt / 1.01, pipe, first(rt / 1.01))) / (2 * np.log(1.01))
    return v / v.sum() * total, total, total / v.sum(), -200 / (1 + n) / ub, None if half is None else 100 * (rt * ub / half - 1), v


if __name__ == "__main__":
    LM = "wall_budget_dns/channel_lee_moser/LM_Channel_"
    c5200, c1000, c2000, p1000 = lee(LM + "5200_mean_prof.dat"), lee(LM + "1000_mean_prof.dat"), hoyas(2000), khoury(1000)
    seen(150., False)
    print(f"quadrature: U_b+ of version 1 at 150 with 400 and 800 panels differs by {abs(bulk(150, False) / bulk(150, False, 800) - 1):.1e}")
    head = f"{'':42s} standing   low-Re    outer    total | factor, linear factor (% per unit of U+) | U_b+ of the profile against the source's, %"
    line = lambda name, r: print(f"{name:42s} " + "  ".join(f"{x:+7.2f}" for x in r[0]) + f"  {r[1]:+7.2f} | {r[2]:+.2f}, {r[3]:+.2f} | " + ("-" if r[4] is None else f"{r[4]:+.2f}"))
    ch150, ch109, p181, p361 = iwamoto(7), iwamoto(6), khoury(180), khoury(360)
    print("\nfriction error of version 1, points\n" + head)
    main = {}
    for name, f, pipe, ref, rp in (("channel 150, ref channel 5186", ch150, 0, c5200, 0), ("channel 109, ref channel 5186", ch109, 0, c5200, 0),
                                   ("pipe 181, ref pipe 1000", p181, 1, p1000, 1), ("pipe 361, ref pipe 1000", p361, 1, p1000, 1),
                                   ("pipe 181, ref channel 5186 (beside)", p181, 1, c5200, 0), ("pipe 361, ref channel 5186 (beside)", p361, 1, c5200, 0)):
        main[name] = r = split(f, pipe, ref, rp)
        line(name, r)
    r = main["channel 150, ref channel 5186"]
    d = [r[0][0] - 1.7, r[0][1] - 5.0, r[0][2] + 3.8, r[1] - 2.9]
    print("\nC1 mine less Clara's: " + " ".join(f"{x:+.2f}" for x in d) + ("  CONFIRMED" if max(map(abs, d)) <= .3 else "  NOT CONFIRMED"))
    ok = lambda r: r[0][0] > 0 and r[0][1] > 0 > r[0][2] and r[0][1] > r[1]
    for k in ("channel 109, ref channel 5186", "pipe 181, ref pipe 1000", "pipe 361, ref pipe 1000"):
        print(f"C2 {k}: " + ("holds" if ok(main[k]) else "FAILS"))
    print("\nC3, channel 150 first, the other flows beside\n" + head)
    good = []
    for cut in (30., 40., 60.):
        for rn, ref, at in (("5186", c5200, None), ("2003", c2000, 2200.), ("1000", c1000, 1100.)):
            r = split(ch150, 0, ref, 0, cut, at)
            good.append(r[0][1] > max(r[1], 0) and r[0][2] < 0)
            line(f"channel 150, cut {cut:.0f}, ref {rn}", r)
    print("C3 " + ("holds" if all(good) else "FAILS"))
    for name, f, pipe, ref, rp in (("channel 109", ch109, 0, c5200, 0), ("pipe 181", p181, 1, p1000, 1), ("pipe 361", p361, 1, p1000, 1)):
        for cut in (30., 60.):
            line(f"{name}, cut {cut:.0f}", split(f, pipe, ref, rp, cut))
    print("\nAfter the first script was read. Standing error carried over as a ratio of shears (Clara) instead of a difference (above); same factor")
    for name, f, pipe, ref, rp in (("channel 150", ch150, 0, c5200, 0), ("channel 109", ch109, 0, c5200, 0), ("pipe 181", p181, 1, p1000, 1), ("pipe 361", p361, 1, p1000, 1)):
        r = split(f, pipe, ref, rp)
        rt, S, _ = f
        w = weight(rt, pipe)
        high = near_wall(ref[0], rp)
        st = integral(lambda y: S(y) * (high(y) / ref[1](y) - 1) * w(y), 0, 40.)
        near = r[5][0] + r[5][1]
        o = np.array([st, near - st, r[5][2]]) * r[2]
        lin = np.array([st, near - st, r[5][2]]) * r[3]
        print(f"   {name:12s} standing {o[0]:+.2f}, low-Re {o[1]:+.2f}, outer {o[2]:+.2f}; with the linear factor {lin[0]:+.2f}, {lin[1]:+.2f}, {lin[2]:+.2f} (sum {lin.sum():+.2f}); left if only the low-Re part is repaired {r[1] - o[1]:+.2f}, by difference {r[1] - r[0][1]:+.2f}")
        shift = .017 * integral(lambda y: S(y) * w(y), 10, 40.) * abs(r[2])
        print(f"   {'':12s} a source off by 0.017 in ln S+ over y+ 10 to 40 moves the low-Re part by {shift:.2f} points")
    guard.close()
    off = [float(t.rsplit(", ", 1)[1].split("%")[0]) for t in notes if "clear; nearest" in t]
    print(f"\n{notes[-1]}\nclosest any evaluation came to a row, before or after: {min(off):.1f}%")
