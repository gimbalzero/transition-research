"""Screen for the card the_book.md (idea round 2).  Screen-grade, not a result.

Run from the repository root:  python reports/turbmom_ops/ideas/round_2/cards/the_book.py > book.log
Needs data/sources/kasagi/CH12__PG.WL6 and .WL7 (https://thtlab.jp/DNS/); from them only ratios are printed.
Every channel and pipe solve, search points included, goes through tools/b1d_row_guard.py (it has no flat-plate problem).
"""
import math
import re
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import solve_banded
from scipy.optimize import brentq
from scipy.stats import norm

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "tools"))
from b1d_row_guard import RowGuard  # noqa: E402

DATA = ROOT / "data"
LM = DATA / "wall_budget_dns/channel_lee_moser"
ADAMP, PAGE = 26.0, 70.0                      # assumed: van Driest damping; the page of the book
YS = np.arange(10, 41.0)
guard = RowGuard("book", log=lambda s: print(s) if "STOPPED" in s or "solves compared" in s else None)
nplate = 0


def table(path):
    return np.array([l.split() for l in open(path) if l.strip() and l[0] != "%"], float)


def kasagi(name, title, cols):
    lines = open(DATA / "sources/kasagi" / name).read().split("\n")
    text = "\n".join(lines)
    re_tau = float(re.search(r"Re_tau = delta\*u_tau/nu = ([\d.]+)", text).group(1))
    start = [i for i, l in enumerate(lines) if re.match(title, l)][0]
    rows = []
    for l in lines[start + 1:]:
        if l.startswith("#"):
            if rows:
                break
            continue
        if len(l.split()) == cols:
            rows.append(l.split())
    return re_tau, np.array(rows, float)


def flows():
    """name -> (kind, Re_tau, y+, S+, -uv+)"""
    out = {}
    for name, file in (("ch109", "CH12__PG.WL6"), ("ch150", "CH12__PG.WL7")):
        re_tau, a = kasagi(file, r"#\s*j\s+y/delta\s+y\+\s+-uv", 5)
        out[name] = ("chan", re_tau, a[:, 2], a[:, 4], a[:, 3])
    for n in (180, 360, 550, 1000):
        a = np.loadtxt(DATA / f"wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
        out[f"pipe{n}"] = ("pipe", a[:, 1].max(), a[:, 1], -a[:, 6], a[:, 5])
    for name, n in (("bl252", "0670"), ("bl359", "1000")):
        lines = open(DATA / f"bl_dns/vel_{n}_dns.prof").read().split("\n")
        re_tau = float([l for l in lines if "Re_{\\tau}" in l][0].split("=")[1])
        a = table(DATA / f"bl_dns/vel_{n}_dns.prof")
        out[name] = ("bl", re_tau, a[:, 1], a[:, 12], -a[:, 6])
    return out


mean5 = table(LM / "LM_Channel_5200_mean_prof.dat")
fluc5 = table(LM / "LM_Channel_5200_vel_fluc_prof.dat")
Y5, U5, S5, UV5 = mean5[:, 1], mean5[:, 2], mean5[:, 3], -fluc5[:, 5]
RE5 = Y5[-1]


def cum(f, x):
    return np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) * np.diff(x) / 2)])


UB5 = cum(U5, Y5)[-1] / RE5
F = flows()


def grid(re_tau, n=4001):
    b = np.arcsinh(re_tau / 8.0)
    return re_tau * np.sinh(b * np.linspace(0, 1, n)) / np.sinh(b)


def share(form, y, re_tau, tau, kind, page):
    """the common factor g on K - 1"""
    a = 1 - y / re_tau if kind == "pipe" else np.ones_like(y)      # area of the surface at y per wall area
    yo = min(page, re_tau)
    at = lambda f: np.interp(yo, y, f)
    one = np.ones_like(y)
    if form == "C0":
        return one
    if form in ("F1", "C1", "F1m"):
        return math.sqrt(max(at(tau), 0)) * one
    if form == "F1s":
        return max(at(tau), 0) * one
    if form == "F1a":
        return math.sqrt(max(at(tau * a), 0)) * one
    if form == "F1b":
        return np.sqrt(max(at(tau * a), 0) / np.maximum(np.where(y <= yo, a, at(a)), 1e-3))
    s = np.sqrt(np.maximum(tau, 0))
    if form == "F2":                                               # leaning integral over the outer pages
        q = np.zeros_like(y)
        q[-1] = s[-1]
        for i in range(len(y) - 2, -1, -1):
            w = math.exp(-(y[i + 1] - y[i]) / page)
            q[i] = q[i + 1] * w + 0.5 * (s[i] + s[i + 1]) * (1 - w)
    else:                                                          # F3: q - page^2 q'' = sqrt(tau), no flux at ends
        ab, h = np.zeros((3, len(y))), np.diff(y)
        for i in range(len(y)):
            left = h[i - 1] if i else 0
            right = h[i] if i < len(y) - 1 else 0
            vol, d = (left + right) / 2, 1.0
            if left:
                ab[2, i - 1] = -page ** 2 / (left * vol)
                d -= ab[2, i - 1]
            if right:
                ab[0, i + 1] = -page ** 2 / (right * vol)
                d -= ab[0, i + 1]
            ab[1, i] = d
        q = solve_banded((1, 1), ab, s)
    return np.where(y <= yo, q, np.interp(yo, y, q))


def profile(form, kind, re_tau, kappa, page=PAGE, stress=None):
    y = grid(re_tau)
    tau = 1 - y / re_tau if stress is None else np.interp(y, *stress)
    g = share(form, y, re_tau, tau, kind, page)
    damp = 1 - np.exp(-y / ADAMP)
    if form in ("C0", "C1"):                                        # Cess's own shape, in y/h
        e = np.minimum(y / re_tau, 1)
        nu = g * (np.sqrt(1 + (kappa * re_tau / 3) ** 2 * (2 * e - e * e) ** 2 * (3 - 4 * e + 2 * e * e) ** 2 * damp ** 2) - 1) / 2
    elif form == "F1m":                                             # dropped: min(book, flat core)
        nu = np.minimum(g * kappa * y * damp ** 2, kappa * re_tau / 6)
    else:
        e = np.minimum(np.maximum(y - min(page, re_tau), 0) / re_tau, 1)
        shape = (2 - e) * (3 - 4 * e + 2 * e * e) / 6               # core shape, counted from the last page
        nu = g * (np.sqrt(1 + 4 * (kappa * y * shape * damp) ** 2) - 1) / 2
    return y, tau / (1 + nu)


def solve(form, kind, re_tau, kappa, page=PAGE, stress=None):
    global nplate
    if kind == "bl":
        nplate += 1
        y, s = profile(form, kind, re_tau, kappa, page, stress)
        return y, s, cum(s, y), None
    with guard.solve("pipe" if kind == "pipe" else "plane", Re_tau=float(re_tau)) as g:
        y, s = profile(form, kind, re_tau, kappa, page, stress)
        u = cum(s, y)
        a = 1 - y / re_tau if kind == "pipe" else np.ones_like(y)
        ub = cum(u * a, y)[-1] / cum(a, y)[-1]
        g.result(Re_tau=float(re_tau), Re_b=float(ub * re_tau * (2 if kind == "pipe" else 1)))
    return y, s, u, ub


print("== 1. the data alone: ln of (-uv/S)/(-uv/S at 5186) over y+ 10..40, against half ln of the stress at y+ 70")
for name, (kind, re_tau, y, s, uv) in F.items():
    lg = [math.log((np.interp(q, y, uv) / np.interp(q, y, s)) / (np.interp(q, Y5, UV5) / np.interp(q, Y5, S5))) for q in YS]
    tau = np.interp(PAGE, y, s + uv) if kind == "bl" else 1 - PAGE / re_tau
    print(f"{name:8s} mean {np.mean(lg):+.3f} min {min(lg):+.3f} max {max(lg):+.3f} | {0.5 * math.log(tau):+.3f}")

print("== 2. forms: kappa from the friction of channel 5186")
forms = ("C0", "C1", "F1m", "F1", "F1a", "F1b", "F1s", "F2", "F3")
kappa = {}
for f in forms:
    kappa[f] = brentq(lambda k: solve(f, "chan", RE5, k)[3] - UB5, 0.3, 0.6, xtol=1e-5)
    print(f, "kappa %.4f" % kappa[f], end="")
    for d in (-1, 1):
        print("  Ub%+d%%: %.3f" % (d, brentq(lambda k: solve(f, "chan", RE5, k)[3] - UB5 * (1 + d / 100), 0.25, 0.8, xtol=1e-4)), end="")
    print()


def evaluate(f, page, k):
    y5, s5 = solve(f, "chan", RE5, k, page)[:2]
    out = {}
    for name, (kind, re_tau, yd, sd, uvd) in F.items():
        if name == "ch150":                                        # the row guard stops this Reynolds number
            continue
        stress = (yd, np.maximum(sd + uvd, 0) * (yd <= 1.2 * re_tau)) if kind == "bl" else None
        y, s, u, ub = solve(f, kind, re_tau, k, page, stress)
        rise = np.mean(np.log(np.interp(YS, y, s) / np.interp(YS, y5, s5)))
        data = np.mean(np.log(np.interp(YS, yd, sd) / np.interp(YS, Y5, S5)))
        ud, sel, ubd = cum(sd, yd), (yd <= re_tau) & (yd > 0), None
        if kind != "bl":
            e = yd <= re_tau
            a = 1 - yd / re_tau if kind == "pipe" else np.ones_like(yd)
            ubd = cum((ud * a)[e], yd[e])[-1] / cum(a[e], yd[e])[-1]
        out[name] = (rise, data, np.abs(np.interp(yd[sel], y, u) - ud[sel]).max(), None if ub is None else 100 * (ub / ubd - 1))
    return out


print("== 3. rise of S at y+ 10..40 over 5186: model (data); largest |U model - U data|; bulk velocity error %")
for f in forms:
    for name, (r, d, du, eu) in evaluate(f, PAGE, kappa[f]).items():
        print(f"{f:4s} {name:8s} {r:+.3f} ({d:+.3f}) dU {du:.2f}" + ("" if eu is None else f" Ub {eu:+.1f}"))

print("== 4. page height: rms of (model - data) rise over the seven flows, rms Ub error %")
for f in ("F1", "F1a", "F1b", "F2"):
    for page in (50, 70, 100):
        k = brentq(lambda k: solve(f, "chan", RE5, k, page)[3] - UB5, 0.3, 0.6, xtol=1e-5)
        o = evaluate(f, page, k).values()
        print(f, page, "%.3f" % math.sqrt(np.mean([(r - d) ** 2 for r, d, _, _ in o])),
              "%.1f" % math.sqrt(np.mean([e ** 2 for *_, e in o if e is not None])))

print("== 5. prediction: channel 1400, stress dipped by 0.30 about y+70 (zero outside 30..110): ln S ratio at y+ 10, 15, 25")
yy = grid(1400.0, 6001)
base = 1 - yy / 1400
dip = 0.3 * np.clip(1 - np.abs(yy - 70) / 40, 0, None)
for f in ("C0", "F1b", "F2", "F3"):
    for page in (50, 70, 100):
        a = solve(f, "chan", 1400.0, kappa[f], page, (yy, base))
        b = solve(f, "chan", 1400.0, kappa[f], page, (yy, base - dip))
        print(f, page, " ".join("%+.3f" % math.log(np.interp(v, b[0], b[1]) / np.interp(v, a[0], a[1])) for v in (10, 15, 25)))

print("== 6. exact identity: int E dc = int (1 - y/h) S dy + int Pi_uu/2 dy (ratios to the first term)")
for name, file in (("ch109", "CH12__PG.WL6"), ("ch150", "CH12__PG.WL7")):
    re_tau, a = kasagi(file, r"# Budget for uu", 10)
    y, strain, diss = a[:, 2], a[:, 4], a[:, 8]
    s = np.interp(y, F[name][2], F[name][3])
    lhs, p, q = cum(s ** 2 - diss / 2, y)[-1], cum((1 - y / re_tau) * s, y)[-1], cum(strain / 2, y)[-1]
    print(name, "intE/first %.3f  with pressure %.3f  closure %.4f" % (lhs / p, 1 + q / p, (lhs - p - q) / p))

print("== 7. sorted shear against plane-average shear, Gaussian u at each height (an estimate)")
pipe = np.loadtxt(DATA / "wall_budget_dns/pipe_el_khoury/pipe_180.dat")
py, ps = pipe[:, 1], -pipe[:, 6]
for name, re_tau, y, u, s, sd, isp in (("ch5186", RE5, Y5, U5, S5, np.sqrt(fluc5[:, 2]), False),
                                        ("pipe181", py[-1], py, cum(ps, py), ps, pipe[:, 4], True)):
    yf = np.unique(np.concatenate([np.linspace(0, min(400, re_tau), 8001), np.linspace(min(400, re_tau), re_tau, 4000)]))
    uf, sf = np.interp(yf, y, u), np.maximum(np.interp(yf, y, sd), 1e-6)
    w = 1 - yf / re_tau if isp else np.ones_like(yf)
    c = np.linspace(0.05, uf.max() - 0.5, 1500)
    v = np.array([cum(norm.cdf((cc - uf) / sf) * w, yf)[-1] for cc in c])
    ys = re_tau * (1 - np.sqrt(np.maximum(1 - 2 * v / re_tau, 0))) if isp else v
    ss = np.gradient(c, v) * (1 - ys / re_tau if isp else 1)
    print(name, " ".join("y%d %.2f" % (q, np.interp(q, ys, ss) / np.interp(q, y, s)) for q in (5, 10, 20, 40, 60, 100)))

guard.close()
print("flat-plate evaluations (no guard problem for them):", nplate)
