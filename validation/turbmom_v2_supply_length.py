"""The length a carried-intensity law needs, l = nu_t^(3/4)/eps^(1/4), against a length from geometry and version 1's. Data only.
Added after the audit, a known answer and no prediction: D7's length, whose blend exponent 2 was chosen after channel and pipe data were seen.
Plan and kill lines: reports/turbmom_ops/b1d/v2_supply_law.md, section 12, committed before the reading."""
import os
import sys

import numpy as np
from scipy.special import ellipe

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
K, A, P, Q = .401, 25.2, .639, .352
H = np.arange(2, 10) / 10
txt = lambda f: np.loadtxt(os.path.join(DATA, f), comments=("%", "#"))


def wide(U, y):
    s = np.gradient(U, y)
    s[3:-3] = (U[6:] - U[:-6]) / (y[6:] - y[:-6])
    return s


def hoyas(tag):
    b, m = txt(f"channel_dns/hoyas_jimenez_Re{tag}.bal.kbal"), txt(f"channel_dns/hoyas_jimenez_Re{tag}.prof")
    U = m[:, 2]
    return m[:, 0], m[:, 1], np.gradient(U, m[:, 1]), wide(U, m[:, 1]), -m[:, 10], np.interp(m[:, 1], b[:, 1], abs(b[:, 2]))


def lee(tag):
    b, m, v = (txt(f"wall_budget_dns/channel_lee_moser/LM_Channel_{tag}_{n}_prof.dat") for n in ("RSTE_k", "mean", "vel_fluc"))
    return m[:, 0], m[:, 1], np.gradient(m[:, 2], m[:, 1]), wide(m[:, 2], m[:, 1]), -v[:, 5], abs(b[:, 7])


def khoury(tag):
    a = txt(f"wall_budget_dns/pipe_el_khoury/pipe_{tag}.dat")
    a = a[np.argsort(a[:, 1])]
    S, y = abs(a[:, 6]), a[:, 1]
    U = np.concatenate([[0], np.cumsum(.5 * (S[1:] + S[:-1]) * np.diff(y))])
    return a[:, 0], y, S, wide(U, y), abs(a[:, 5]), abs(a[:, 7:10].sum(1)) / 2


SETS = [("channel 547 (row)", hoyas, "550", 0), ("channel 934 (row)", hoyas, "950", 0), ("channel 2003 (row)", hoyas, "2000", 0), ("channel 1000", lee, "1000", 0),
        ("channel 5186", lee, "5200", 0), ("pipe 180", khoury, "180", 1), ("pipe 360", khoury, "360", 1), ("pipe 550", khoury, "550", 1), ("pipe 1000", khoury, "1000", 1)]
geo = {0: K * H * (1 - H / 2), 1: K * (1 - (1 - H)**2) / (2 * ellipe((1 - H)**2))}
one = {0: K * H * (1 - H)**P, 1: K * H * (1 - H)**(P + Q)}
from turbmom.klwidth import C as CK, CD                                      # D7: nu_t = CK sqrt(k) L, eps = CD k^1.5/(2 L)
share = np.sqrt(CK * CD / 2)                                                 # q^2/k, from q^4 = nu_t eps
fac = CK / np.sqrt(share)                                                    # l/L
d7 = {i: fac / np.sqrt(1 / (1.43 * H)**2 + 1 / W**2) for i, W in ((0, 1 / 2), (1, 1 / 3))}
show = lambda t, v, f="6.3f": print(f"  {t:34s}" + " ".join(f"{x:{f}}" for x in v))
print("kappa 0.401; lengths over h or R; '-' rows: height not outside the damped layer (y+ sqrt(1 - y/h) below 75)")
show("y/h", H, "6.1f"); show("geometric, gap", geo[0]); show("geometric, pipe", geo[1]); show("version 1, channel", one[0]); show("version 1, pipe", one[1])
show("D7, channel (W = h/2)", d7[0]); show("D7, pipe (W = R/3)", d7[1])
print(f"D7 in this notation: q^2 = {share:.4f} k, l = {fac:.4f} L, its diffusion constant 1 for k is C = {1/share:.2f}")
L, OK, ER, bad, mg, m1, m7, b7 = {}, {}, {}, [], [], [], [], []
for name, read, tag, pipe in SETS:
    yh, y, S, S3, uv, eps = read(tag)
    h = np.interp(.5, yh, y) / .5
    at = lambda f: np.interp(H, yh, f)
    t = 1 - yh
    with np.errstate(divide="ignore", invalid="ignore"):
        l = (uv / S)**.75 / eps**.25 / h
        err = .75 * (abs(uv + S - t) / uv + abs(S3 / S - 1))
    l, err, ok = at(l), at(err), H * h * np.sqrt(1 - H) >= 75
    L[name], OK[name], ER[name] = l, ok, err
    print(f"{name}: Re_tau {h:.0f}; heights counted: {', '.join(f'{x:.1f}' for x in H[ok]) or 'none'}")
    show("needed length", l); show("estimated error, relative", err); show("geometric / needed - 1", geo[pipe] / l - 1, "+6.2f"); show("version 1 / needed - 1", one[pipe] / l - 1, "+6.2f")
    g, g7 = geo[pipe] / l - 1, d7[pipe] / l - 1
    show("D7 / needed - 1", g7, "+6.2f")
    m7 += [(pipe, x) for x in g7[ok]]; b7 += [1 for d, e, k in zip(g7, err, ok) if k and abs(d) > .15 + e]
    bad += [(name, x, d) for x, d, e, k in zip(H, g, err, ok) if k and abs(d) > .15 + e]
    mg += list(g[ok]); m1 += list((one[pipe] / l - 1)[ok])
both = OK["channel 547 (row)"] & OK["channel 5186"]
re = L["channel 5186"] / L["channel 547 (row)"] - 1
pc, want = L["pipe 1000"] / L["channel 1000"], geo[1] / geo[0]
bp = OK["pipe 1000"] & OK["channel 1000"]
print("line 2, needed length 5186 over 547, less 1; counted " + ", ".join(f"{x:.1f}" for x in H[both])); show("", re, "+6.2f")
print("line 3, pipe over channel at 1000: measured, geometric, version 1"); show("", pc); show("", want); show("", one[1] / one[0])
l2 = np.any(both & (abs(re) > .15 + ER["channel 5186"] + ER["channel 547 (row)"]))
l3 = np.any(bp & (abs(want / pc - 1) > .15 + ER["pipe 1000"] + ER["channel 1000"]))
rms = lambda v: np.sqrt(np.mean(np.square(v)))
print(f"\nline 1, size: {len(bad)} of {len(mg)} counted heights beyond 15% plus error:", "BROKEN" if bad else "holds")
print("line 2, Reynolds number:", "BROKEN" if l2 else "holds")
print("line 3, pipe over channel:", "BROKEN" if l3 else "holds")
print(f"root-mean-square miss: geometric {rms(mg):.2f}, version 1 {rms(m1):.2f}; largest miss of version 1 {max(map(abs, m1)):.2f}; tells them apart:", rms(m1) > rms(mg) and max(map(abs, m1)) > .15)
for i, n in ((0, "channel"), (1, "pipe")):
    v = [x for q, x in m7 if q == i]
    print(f"D7, {n}: off by {min(v):+.2f} to {max(v):+.2f}")
q = (d7[1] / d7[0] / pc - 1)[bp]
print(f"D7: {len(b7)} of {len(m7)} counted heights beyond 15% plus error; rms {rms([x for _, x in m7]):.2f}; pipe over channel at 1000 off by {q.min():+.2f} to {q.max():+.2f}")
allc = np.array([v for n, v in L.items() if n.startswith("channel")])
print("spread of the needed length over the five channel sets, largest/smallest - 1:"); show("", allc.max(0) / allc.min(0) - 1, "6.3f")
print("The geometric length is", "DEAD" if bad or l2 or l3 else "ALIVE")
