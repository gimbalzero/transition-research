"""Screen for the card the_book_v2.md (idea round 2, second round).  Screen-grade.

Run from the repository root:  python reports/turbmom_ops/ideas/round_2/cards/the_book_v2.py
Channel and pipe are solved only through ../starter.py.  The two flat plates are not in the starter: they are evaluated here from
the stress in their files (declared on the card).  Channel 109 and 150 files: data/sources/kasagi/ (https://thtlab.jp/DNS/); ratios only.
"""
import math
import re
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from starter import ROOT, control, forced, solve, table  # noqa: E402
from b1d_row_guard import NearRow  # noqa: E402

DATA = ROOT / "data"
ADAMP = 26.0
YS = np.arange(10, 41.0)
AT = np.array([5, 7, 10, 15, 20, 30, 40.0])
COMPARE = 0

# name: (kind of share, page height, power, area rule)
FORMS = {
    "C0": ("cess", 0, 0, False),            # control: published law in y/h, no idea
    "F0": ("none", 70, 0, False),           # control: my law with the share set to 1
    "F0b": ("none", 40, 0, False),          # control for F7, F7b
    "F1": ("page", 70, 0.5, False),
    "F1a": ("pagewall", 70, 0.5, False),
    "F1b": ("page", 70, 0.5, True),
    "F2": ("lean", 50, 0.5, False),
    "F7": ("page", 40, 1.0, False),
    "F7b": ("page", 40, 1.0, True),
    "F8": ("slope", 40, 1.0, False),
    "F8b": ("slope", 40, 1.0, True),
}


def law(name, pipe, kappa):
    how, yo0, power, area = FORMS[name]

    def shear(y, tau, h):
        damp = -np.expm1(-y / ADAMP)
        if how == "cess":
            e = np.minimum(y / h, 1)
            return tau / (1 + (np.sqrt(1 + (kappa * h / 3) ** 2 * (2 * e - e * e) ** 2 * (3 - 4 * e + 2 * e * e) ** 2 * damp ** 2) - 1) / 2)
        a = 1 - y / h if pipe else np.ones_like(y)
        yo = min(yo0, h)
        held = np.where(y <= yo, a, np.interp(yo, y, a))        # area at min(y, y_o)
        s = np.sqrt(np.maximum(tau, 0))
        if how == "none":
            g = np.ones_like(y)
        elif how == "page":
            f = max(np.interp(yo, y, tau), 0)
            f = f * np.interp(yo, y, a) / np.maximum(held, 1e-3) if area else f * np.ones_like(y)
            g = f ** power
        elif how == "pagewall":
            g = max(np.interp(yo, y, tau * a), 0) ** power * np.ones_like(y)
        elif how == "slope":                                    # borrowed: the stress slope at the wall
            f = max(1 + yo0 * (tau[1] - tau[0]) / (y[1] - y[0]), 0) * np.ones_like(y)
            if area:
                f = f * np.interp(yo, y, a) / np.maximum(held, 1e-3)
            g = f
        else:                                                   # leaning integral
            q = np.zeros_like(y)
            q[-1] = s[-1]
            for i in range(len(y) - 2, -1, -1):
                w = math.exp(-(y[i + 1] - y[i]) / yo0)
                q[i] = q[i + 1] * w + 0.5 * (s[i] + s[i + 1]) * (1 - w)
            g = np.where(y <= yo, q, np.interp(yo, y, q))
        e = np.minimum(np.maximum(y - yo, 0) / h, 1)
        core = (2 - e) * (3 - 4 * e + 2 * e * e) / 6
        return tau / (1 + g * (np.sqrt(1 + 4 * (kappa * y * core * damp) ** 2) - 1) / 2)

    return shear


def table_of(path):
    return np.array([l.split() for l in open(path) if l.strip() and l[0] != "%"], float)


def cum(f, x):
    return np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) * np.diff(x) / 2)])


mean5 = table_of(DATA / "wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat")
Y5, U5, S5 = mean5[:, 1], mean5[:, 2], mean5[:, 3]
RE5 = float(Y5[-1])
UB5 = cum(U5, Y5)[-1] / RE5


def kasagi(file):
    text = open(DATA / "sources/kasagi" / file).read()
    lines = text.split("\n")
    re_tau = float(re.search(r"Re_tau = delta\*u_tau/nu = ([\d.]+)", text).group(1))
    out = {}
    for key, title, cols in (("mean", r"#\s*j\s+y/delta\s+y\+\s+-uv", 5), ("rms", r"#\s*j\s+y/delta\s+y\+\s+u_rms", 10)):
        start = [i for i, l in enumerate(lines) if re.match(title, l)][0]
        rows = []
        for l in lines[start + 1:]:
            if l.startswith("#"):
                if rows:
                    break
                continue
            if len(l.split()) == cols:
                rows.append(l.split())
        out[key] = np.array(rows, float)
    a, b = out["mean"], out["rms"]
    return re_tau, a[:, 2], a[:, 4], a[:, 3], np.interp(a[:, 2], b[:, 2], b[:, 3])


F = {}                                                          # name: kind, Re_tau, y, S, -uv, u_rms
for name, file in (("ch109", "CH12__PG.WL6"), ("ch150", "CH12__PG.WL7")):
    F[name] = ("channel",) + kasagi(file)
for n in (180, 360, 550, 1000):
    a = np.loadtxt(DATA / f"wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
    F[f"pipe{n}"] = ("pipe", float(a[:, 1].max()), a[:, 1], -a[:, 6], a[:, 5], a[:, 4])
for name, n in (("bl252", "0670"), ("bl359", "1000")):
    path = DATA / f"bl_dns/vel_{n}_dns.prof"
    re_tau = float([l for l in open(path) if "Re_{\\tau}" in l][0].split("=")[1])
    a = table_of(path)
    F[name] = ("plate", re_tau, a[:, 1], a[:, 12], -a[:, 6], a[:, 3])
PLATE = 0


def evaluate(name, flow, kappa):
    global PLATE
    kind, re_tau, yd, sd, uvd, _ = F[flow]
    if kind == "plate":
        PLATE += 1
        y = re_tau * (np.expm1(6 * np.linspace(0, 1, 4000)) / np.expm1(6))
        tau = np.interp(y, yd, np.maximum(sd + uvd, 0))
        s = law(name, False, kappa)(y, tau, re_tau)
        return y, s, cum(s, y), None
    return solve(kind, re_tau, law(name, kind == "pipe", kappa))


print("== 1. kappa from the bulk velocity of channel 5186, searched in [0.39, 0.45]")
KAP, REF = {}, {}
for f in FORMS:
    if f in ("F1a", "F1b", "F7b", "F8b"):                       # same as the area-free form in a channel
        KAP[f] = KAP["F1" if f.startswith("F1") else f[:-1]]
    else:
        KAP[f] = brentq(lambda k: solve("channel", RE5, law(f, False, k))[3] - UB5, 0.39, 0.45, xtol=1e-5)
    REF[f] = solve("channel", RE5, law(f, False, KAP[f]))[:2]
    print(f, "%.4f" % KAP[f])

print("== 2. rise of S, y+ 10..40, over 5186 (data) | bulk velocity error % | largest |U - data|")
RES = {}
for f in FORMS:
    for flow, (kind, re_tau, yd, sd, uvd, _) in F.items():
        try:
            y, s, u, ub = evaluate(f, flow, KAP[f])
        except NearRow as err:
            print(f"{f:4s} {flow:8s} STOPPED by the row guard")
            continue
        rise = float(np.mean(np.log(np.interp(YS, y, s) / np.interp(YS, *REF[f]))))
        data = float(np.mean(np.log(np.interp(YS, yd, sd) / np.interp(YS, Y5, S5))))
        ud, sel, e = cum(sd, yd), (yd > 0) & (yd <= re_tau), yd <= re_tau
        eu = None
        if kind != "plate":
            a = 1 - yd / re_tau if kind == "pipe" else np.ones_like(yd)
            eu = 100 * (ub / (cum((ud * a)[e], yd[e])[-1] / cum(a[e], yd[e])[-1]) - 1)
        COMPARE += 1
        RES[f, flow] = (rise, data, eu, y, s)
        print(f"{f:4s} {flow:8s} {rise:+.3f} ({data:+.3f})" + ("" if eu is None else f" Ub {eu:+.1f}")
              + f" dU {np.abs(np.interp(yd[sel], y, u) - ud[sel]).max():.2f}")
for f in FORMS:
    d = [r - t for (g, _), (r, t, *_) in RES.items() if g == f]
    u = [e for (g, _), (_, _, e, *_) in RES.items() if g == f and e is not None]
    print("rms", f, "rise %.3f  Ub %.1f%%  flows %d" % (math.sqrt(np.mean(np.square(d))), math.sqrt(np.mean(np.square(u))), len(d)))

print("== 3. -ln(l/l_5186) at y+", AT, "; model, then measured (109, 150 measured: packet table)")
meas = table(show=False)
packet = {"ch109": [0.71, 0.72, 0.72, 0.71, 0.71, 0.72, 0.70], "ch150": [0.80, 0.81, 0.82, 0.82, 0.82, 0.83, 0.80]}


def length(y, s, h_tau):
    return np.sqrt(np.maximum(h_tau - s, 0)) / np.where(s > 0, s, np.nan)


keys = dict(pipe180="pipe 181", pipe360="pipe 361", pipe550="pipe 550", pipe1000="pipe 999",
            bl252="plate Re_theta 0670", bl359="plate Re_theta 1000")
for flow, (kind, re_tau, yd, sd, uvd, _) in F.items():
    m = -np.log(packet[flow]) if flow in packet else meas.get(keys.get(flow), (None,))[0]
    print(flow, "measured", None if m is None else np.round(m, 2))
    for f in ("C0", "F1b", "F7"):
        if (f, flow) not in RES:
            continue
        y, s = RES[f, flow][3:]
        tau = 1 - y / re_tau if kind != "plate" else np.interp(y, yd, sd + uvd)
        yr, sr = REF[f]
        ratio = np.interp(AT, y, length(y, s, tau)) / np.interp(AT, yr, length(yr, sr, 1 - yr / RE5))
        print(f"   {f:4s}", np.round(-np.log(ratio), 2))

print("== 4. the common thought experiments: E1, E2 mean ln(S/S_5186) y+ 10..40; E3 ln(S/S no dip) at y+ 15, 25")
for f in ("C0", "F0", "F0b", "F1", "F1b", "F2", "F7", "F8"):
    out = []
    for which in ("E1", "E2"):
        y, tau, s = forced(which, law(f, False, KAP[f]))
        out.append("%+.3f" % np.mean(np.log(np.interp(YS, y, s) / np.interp(YS, *REF[f]))))
    y, tau, s = forced("E3", law(f, False, KAP[f]))
    base = law(f, False, KAP[f])(y, 1 - y / 1400, 1400.0)
    out += ["%+.3f" % math.log(np.interp(v, y, s) / np.interp(v, y, base)) for v in (15, 25)]
    print(f, "E1", out[0], "E2", out[1], "E3", out[2], out[3])
y, tau, s = forced("E1", control())
print("starter's control: E1 %+.3f" % np.mean(np.log(np.interp(YS, y, s) / np.interp(YS, *solve("channel", RE5, control())[:2]))), end="")
y, tau, s = forced("E2", control())
print("  E2 %+.3f" % np.mean(np.log(np.interp(YS, y, s) / np.interp(YS, *solve("channel", RE5, control())[:2]))))

print("== 5. wall-shear crease and the crest of the relative crease u_rms/(y S)")
wall5, ref_c = None, {}
fl5 = table_of(DATA / "wall_budget_dns/channel_lee_moser/LM_Channel_5200_vel_fluc_prof.dat")
for flow, (kind, re_tau, yd, sd, uvd, rms) in [("ch5186", ("channel", RE5, Y5, S5, None, np.sqrt(fl5[:, 2])))] + list(F.items()):
    k = (yd > 0.05) & (yd < 0.6)
    wall = float(np.median(rms[k] / yd[k]))
    wall5 = wall5 or wall
    yy = np.arange(5, min(150, 0.8 * re_tau), 1.0)
    rel = np.interp(yy, yd, rms) / (yy * np.interp(yy, yd, sd))
    ref_c = ref_c or dict(zip(yy, rel))
    print(f"{flow:8s} wall {wall:.3f} ln var ratio {2 * math.log(wall / wall5):+.3f} | crest {rel.max():.2f} at y+ {yy[rel.argmax()]:.0f}"
          + " | ln(rel/rel5186) at 5,10,20,40: " + " ".join(f"{math.log(np.interp(q, yy, rel) / ref_c[q]):+.2f}" for q in (5, 10, 20, 40)))

print("== 6. crest page: ln g data (mean y+10..40) | 0.5 ln tau(70) | ln tau(40) | ln tau(crest)")
for flow, (kind, re_tau, yd, sd, uvd, rms) in F.items():
    uv5 = -fl5[:, 5]
    lg = np.mean(np.log(np.interp(YS, yd, uvd) / np.interp(YS, yd, sd) / (np.interp(YS, Y5, uv5) / np.interp(YS, Y5, S5))))
    yy = np.arange(5, min(150, 0.8 * re_tau), 1.0)
    crest = yy[(np.interp(yy, yd, rms) / (yy * np.interp(yy, yd, sd))).argmax()]
    tau = (lambda q: np.interp(q, yd, sd + uvd)) if kind == "plate" else (lambda q: 1 - q / re_tau)
    COMPARE += 3
    print(f"{flow:8s} {lg:+.3f} | {0.5 * math.log(tau(70)):+.3f} | {math.log(tau(40)):+.3f} | {math.log(tau(crest)):+.3f} (crest {crest:.0f})")

print("== 7. thin cylinder, pointwise (no solve): -ln(l/l_5186) at y+ 15, 20, 30; stress R/(R+y), area 1+y/R")
for R in (21.0, 43.0):
    y = np.concatenate([np.linspace(0, 1, 100), np.linspace(1.01, 60, 3000)])
    tau, a = R / (R + y), 1 + y / R
    for f in ("F1b", "F7b", "F8b"):
        how, yo, power, _ = FORMS[f]
        held = np.where(y <= yo, a, 1 + yo / R)
        if how == "slope":
            g = max(1 - yo / R, 0) * (1 + yo / R) / held
        else:
            g = (R / (R + yo) * (1 + yo / R) / held) ** power
        s = tau / (1 + g * (np.sqrt(1 + 4 * (KAP[f] * y * -np.expm1(-y / ADAMP)) ** 2) - 1) / 2)
        q = np.array([15, 20, 30.0])
        ratio = np.interp(q, y, length(y, s, tau)) / np.interp(q, REF[f][0], length(*REF[f], 1 - REF[f][0] / RE5))
        print(f"R {R:.0f} {f:4s}", np.round(-np.log(np.maximum(ratio, 1e-9)), 2))
print("== 8. the pressure loop: int E dc loses -int Pi_uu/2; the v and w budgets (ratios to int (1-y/h) S dy)")
for name, file in (("ch109", "CH12__PG.WL6"), ("ch150", "CH12__PG.WL7")):
    lines = open(DATA / "sources/kasagi" / file).read().split("\n")
    part = {}
    for c in ("uu", "vv", "ww"):
        start = [i for i, l in enumerate(lines) if l.strip() == "# Budget for " + c][0]
        rows = []
        for l in lines[start + 1:]:
            if l.startswith("#"):
                if rows:
                    break
                continue
            if len(l.split()) == 10:
                rows.append(l.split())
        part[c] = np.array(rows, float)
    y = part["uu"][:, 2]
    norm = cum((1 - y / F[name][1]) * np.interp(y, F[name][2], F[name][3]), y)[-1]
    print(name, "-int Pi_uu/2 %.3f" % (-cum(part["uu"][:, 4] / 2, y)[-1] / norm),
          " -int (diss_vv + diss_ww)/2 %.3f" % (-cum((part["vv"][:, 8] + part["ww"][:, 8]) / 2, y)[-1] / norm))
print("comparisons of a formula with data in this run:", COMPARE, "; flat-plate evaluations:", PLATE)
