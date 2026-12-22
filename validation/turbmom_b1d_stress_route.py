"""B1D part c by the stress balance, one rule for every flow with profiles (reports/turbmom_ops/b1d/stress_route.md).

Data only: no model is run, nothing frozen is changed. Left out: Couette-Poiseuille KKH and Corenflos, pipe
simulations, injection-suction.
"""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ROWS = {r["row_id"]: r for r in json.loads((ROOT / "reports/turbmom_ops/b1d/rows.json").read_text())["rows"]}
BANDS = {r["row_id"]: r for r in json.loads((ROOT / "reports/turbmom_ops/b1d/bands.json").read_text())["rows"]}
OTHER = ((0.05, 0.95), (0.2, 0.8), (0.3, 0.7), (0.1, 0.5), (0.5, 0.9))
DONE, SPAN = [], {}


def num(path):
    out = []
    for ln in Path(path).read_text(errors="replace").splitlines():
        try:
            v = [float(x) for x in ln.replace(",", " ").split()]
        except ValueError:
            continue
        if len(v) > 1:
            out.append(v)
    n = max(set(map(len, out)), key=[len(v) for v in out].count)
    return np.array([v for v in out if len(v) == n])


def fit(d, tau, basis, window, by_spacing=False):
    """Coefficients of tau = c0 + c1 ... over the two functions of d in `basis`, on the points inside `window`."""
    k = (d >= window[0]) & (d <= window[1])
    w = np.sqrt(np.gradient(d))[k] if by_spacing else np.ones(k.sum())
    a = np.array([f(d[k]) for f in basis]).T
    return np.linalg.lstsq(a * w[:, None], tau[k] * w, rcond=None)[0]


PLANE = (np.ones_like, lambda d: d)
PIPE = (lambda d: 1.0 - d,)                                     # tau = a r: regular at the axis
PIPE_OLD = (lambda d: 1.0 - d, lambda d: 1.0 / (1.0 - d))      # first version, printed beside


def rows_from(d, tau, basis, targets):
    """targets: (row, function of the coefficients giving the implied value of the row's quantity)."""
    for row, value in targets:
        c, lim = ROWS[row]["value_centre"], BANDS[row]["band"]
        diff = value(fit(d, tau, basis, (0.1, 0.9))) / c - 1.0
        others = [value(fit(d, tau, basis, w)) / c - 1.0 for w in OTHER]
        others.append(value(fit(d, tau, basis, (0.1, 0.9), by_spacing=True)) / c - 1.0)
        new = max(lim, abs(diff))
        k = int(((d >= 0.1) & (d <= 0.9)).sum())
        print(f"  {row:<50s} {100 * diff:+6.2f}%  limit {100 * lim:4.2f}% ({BANDS[row]['set_by']}) -> {100 * new:4.2f}%"
              f"{' WIDER' if new > lim * 1.005 else '      '}  others {100 * min(others):+6.2f} to "
              f"{100 * max(others):+6.2f}%  points {k}")
        DONE.append(row)


def check(row, text):
    print(f"      same run: {row}: {text}")


print("== channel: U_b+ ~ tau_w^-1/2 ==")
for r in [r for i, r in ROWS.items() if i.startswith("channel.")]:
    a = num(ROOT / r["source_file"])
    y, yp = a[:, 0], a[:, 1]
    tau = np.gradient(a[:, 2], yp, edge_order=2) - a[:, 10]
    rows_from(y, tau, PLANE, [(r["row_id"], lambda c, r=r: r["value_centre"] / np.sqrt(c[0]))])
print("  centres are integrals of these profiles (same file)")

print("\n== open channel: U_b+ ~ tau_w^-1/2 ==")
for r in [r for i, r in ROWS.items() if i.startswith("open_channel.")]:
    path = ROOT / r["source_file"]
    a = num(path)
    prop = [float(x) for x in next(s for s in Path(str(path).replace("_profiles", "_flowprop")).read_text().splitlines()
                                   if s.strip() and not s.lstrip().startswith("#")).split()[:3]]
    yp, u = a[:, 0], a[:, 1]
    y = yp / prop[1]
    tau = np.gradient(u, yp, edge_order=2) + np.abs(a[:, 5])
    rows_from(y, tau, PLANE, [(r["row_id"], lambda c, r=r: r["value_centre"] / np.sqrt(c[0]))])
    ub = np.trapezoid(np.r_[0.0, u, u[-1]], np.r_[0.0, y, 1.0])
    check(r["row_id"], f"U_b+ of the profile {ub:.3f}, centre {r['value_centre']:.3f}, flowprop {np.sqrt(2 / prop[2]):.3f}")

print("\n== plane Couette: C_f ~ tau_w ==")


def couette(row, d, tau, label):
    print(f"  [{label}]")
    rows_from(d, tau, PLANE, [(row, lambda c: ROWS[row]["value_centre"] * c[0])])


for re, f, idu in (("170", "coue171.dat", None), ("258", "coue260.dat", None), ("509", "coue507.dat", None),
                   ("989", "coue986.dat", None), ("1033", "Cou1000.16pi.avg.txt", 7),
                   ("1975", "Cou2000.16pi.avg.txt", 7)):
    a = num(DATA / "couette_dns" / f)
    dudy = a[:, idu] if idu else np.gradient(a[:, 2], a[:, 1], edge_order=2)
    if re == "509":
        continue
    couette(f"couette.Cf.Re{re}", a[:, 0], dudy - a[:, 6], f)
m = num(DATA / "couette_dns_lee_moser2018/LM_Couette_R0500_100PI_mean_prof.txt")
v = num(DATA / "couette_dns_lee_moser2018/LM_Couette_R0500_100PI_vel_fluc_prof.txt")
couette("couette.Cf.Re509", m[:, 0], m[:, 3] - v[:, 5], "Lee & Moser 100 pi box, the run of this row's centre")
print("  centres come from these profiles (same files)")

print("\n== Couette-Poiseuille CPQS: Re_tau of the friction wall ~ tau_w^1/2 ==")
for r in [r for i, r in ROWS.items() if i.startswith("cp_cpqs")]:
    a = num(ROOT / r["source_file"])
    re = r["case_inputs"]["Re_Uw_h_over_nu"]
    d = 0.5 * (a[:, 0] + 1.0)
    tau = a[:, 6] / re + a[:, 5]
    rows_from(d, tau, PLANE, [(r["row_id"], lambda c, re=re: re * np.sqrt(c[0]))])
    check(r["row_id"], f"wall slope of this file gives Re_tau {re * np.sqrt(a[0, 6] / re):.2f}, centre {r['value_centre']:.2f}")

print("\n== curved channel: tau = a + b / r^2, C_f = 2 tau_w / U_b^2 ==")
for name, rc, stem in (("R3", 3.0, "R3"), ("R6", 6.0, "R6"), ("R10", 10.0, "R10"), ("R20", 20.0, "R20"),
                       ("R40.5", 40.5, "R40")):
    a = num(DATA / f"curved_channel_dns/{stem}_Re87000_stats_out.dat")
    ub = np.trapezoid(np.r_[0.0, a[1:-1, 2], 0.0], np.r_[0.0, a[1:-1, 1], 1.0])
    a = a[1:-1]
    d, ri = a[:, 1], rc - 0.5
    tau = a[:, 9] / 87000.0 + a[:, 8]
    basis = (np.ones_like, lambda d, ri=ri: (ri + d) ** -2)
    rows_from(d, tau, basis, [(f"curved_channel.Cf_convex.{name}.Re87000", lambda c, ri=ri: 2 * (c[0] + c[1] / ri ** 2)),
                              (f"curved_channel.Cf_concave.{name}.Re87000",
                               lambda c, ri=ri: -2 * (c[0] + c[1] / (ri + 1) ** 2))])
    check(name, f"bulk mean of this file's U {ub:.5f} (set 1); its wall slopes agree with the centres within 0.03% "
                "(turbmom_b1d_targets.log); no averaging time is printed for U or for the stress")

print("\n== supersonic channel (tau = a + b y) and pipe (tau = a r): C_f ~ tau_w ==")


def closed(y, f, f0):
    if y[0] > 0.0:
        y, f = np.r_[0.0, y], np.r_[f0, f]
    if y[-1] < 1.0:
        y, f = np.r_[y, 1.0], np.r_[f, f[-1]]
    return y, f


for r in [r for i, r in ROWS.items() if i.startswith("compressible_")]:
    a, ch = num(ROOT / r["source_file"]), "channel" in r["row_id"]
    y, rho = closed(a[:, 0], a[:, 10] ** 2 if ch else a[:, 10], 1.0)
    rb = np.trapezoid(rho * (1.0 if ch else 2 * (1 - y)), y)
    d = a[:, 0]
    turb = rho[-len(d) - 1:-1] * a[:, 9] * (1.0 if ch else rb)          # as in turbmom_b1d_targets.py
    tau = a[:, 12] * np.gradient(a[:, 3], a[:, 1]) + turb
    k = d < 1.0
    rows_from(d[k], tau[k], PLANE if ch else PIPE,
              [(r["row_id"], lambda c, r=r: r["value_centre"] * c[0])])
    if not ch:
        old = fit(d[k], tau[k], PIPE_OLD, (0.1, 0.9))
        print(f"      first version (a r + b / r): {100 * (old[0] + old[1] - 1.0):+.2f}%")
print("  channel and pipe centres come from, or are reproduced by, these profiles (turbmom_b1d_targets.log)")

print("\n== rotating pipe: tau = a r, lambda ~ tau_w ==")
for n, case in (("0.25", "31"), ("0.5", "32"), ("1", "33"), ("2", "34"), ("4", "35")):
    a = num(DATA / f"rotating_pipe_dns/stats_inn_Retau3000_N{n}.dat")
    row = next(i for i in ROWS if i.startswith("rotating_pipe.") and i.endswith("case" + case))
    p = ROWS[row]["parameters"]
    d = a[:, 1] / p["Re_tau"]
    rows_from(d, a[:, 8] - a[:, 9], PIPE, [(row, lambda c, row=row: ROWS[row]["value_centre"] * c[0])])
    old = fit(d, a[:, 8] - a[:, 9], PIPE_OLD, (0.1, 0.9))
    print(f"      first version (a r + b / r): {100 * (old[0] + old[1] - 1.0):+.2f}%")
    ut = 2 * np.trapezoid(np.r_[0.0, a[:, 4] * (1.0 - d), 0.0], np.r_[0.0, d, 1.0])
    check(row, f"U_b+ of the profile {ut:.3f}, Re_b/(2 Re_tau) of the summary {p['Re_b'] / (2 * p['Re_tau']):.3f}")

print("\n== rows with no committed profile: no route here, which is not a confirmation of their limit ==")
left = [i for i in ROWS if i not in DONE and not i.startswith(("cp_kkh", "cp_corenflos", "pipe.Ub", "injection"))]
for g in sorted({i.split(".")[0] for i in left}):
    print(f"  {g}: {sum(i.split('.')[0] == g for i in left)} rows")
