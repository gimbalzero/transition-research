"""Second routes through the sources' own data for B1D rows whose limit is the floor.

For reports/turbmom_ops/b1d/source_uncertainty.md. Data only: no model is run, nothing frozen is read except the
row centres and floors, and nothing is changed. The routes are the total (viscous plus turbulent) shear stress of the
archive profiles, and second values printed by the same authors. A figure here is evidence for a judged amendment, not
a limit. Injection-suction, KKH, Corenflos, Superpipe and pipe-simulation rows are not touched.
"""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ROWS = {r["row_id"]: r for r in json.loads((ROOT / "reports/turbmom_ops/b1d/rows.json").read_text())["rows"]}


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


def report(row_id, implied, note=""):
    r = ROWS[row_id]
    c = r["value_centre"]
    print(f"  {row_id:<52s} centre {c:<10.5g} implied {implied:<10.5g} diff {100 * (implied / c - 1):+.2f}%"
          f"  limit {100 * r['w']:.1f}%{note}")


def wall_stress(y, total, shape):
    """Least-squares wall stress (in units of the file's own) for total = tau * shape, integrated in y."""
    return np.trapezoid(total * shape, y) / np.trapezoid(shape ** 2, y)


print("== curved channel: r^2 tau = a r^2 + b fitted to the interior cells; the wall stresses it implies ==")
print("  weights: the integral in y (first figure, as in the other routes) and one per cell (in brackets)")
FILES = (("R3", 3.0, "R3"), ("R6", 6.0, "R6"), ("R10", 10.0, "R10"), ("R20", 20.0, "R20"), ("R40.5", 40.5, "R40"))


def curved(stem, rc, re):
    a = num(DATA / f"curved_channel_dns/{stem}_Re{re}_stats_out.dat")
    wall = a[0, 9] / re, -a[-1, 9] / re                                     # end rows hold the wall shear rates
    a = a[1:-1]
    return a[:, 1], rc - 0.5 + a[:, 1], a[:, 9] / re + a[:, 8], wall        # viscous + (-<u'v'>), units U_b^2


for name, rc, stem in FILES:
    y, r, tau, _ = curved(stem, rc, 87000)
    fits = [np.polyfit(r ** 2, r ** 2 * tau, 1, w=w) for w in (np.sqrt(np.gradient(y)), np.ones_like(y))]
    for side, radius, sign in (("convex", rc - 0.5, 1.0), ("concave", rc + 0.5, -1.0)):
        cf = [2.0 * sign * (p + q / radius ** 2) for p, q in fits]
        row = f"curved_channel.Cf_{side}.{name}.Re87000"
        report(row, cf[0], f"   ({100 * (cf[1] / ROWS[row]['value_centre'] - 1):+.2f}%)")

print("\n== curved channel: largest closure error of the profile against its own wall values, % of the mean wall stress ==")
for name, rc, stem in FILES:
    out = []
    for re in (5000, 10000, 20000, 40000, 87000):
        y, r, tau, (wi, wo) = curved(stem, rc, re)
        ri, ro = rc - 0.5, rc + 0.5
        p = (ri ** 2 * wi + ro ** 2 * wo) / (ri ** 2 - ro ** 2)
        res = (r ** 2 * tau - (p * r ** 2 + ri ** 2 * (wi - p))) / (r ** 2 * (wi + wo) / 2)
        out.append(f"Re_b {re}: {100 * np.abs(res).max():.2f}")
    print(f"  {name:<6s} " + "   ".join(out))

print("\n== curved channel: Soldati, Orlandi & Pirozzoli 2025, table 1 (r_c/delta 40.5, Re_b 87000), same group ==")
for side, ret in (("convex", 1824.0), ("concave", 2177.0)):
    report(f"curved_channel.Cf_{side}.R40.5.Re87000", 8.0 * (ret / 87000.0) ** 2, f"   Re_tau {ret:.0f} as printed")

print("\n== plane Couette: mean total stress dU+/dy+ - <uv>+ over y/h > 0.2 (the rest holds the gradient error) ==")
for row, f, iu, iuv, idu in (
        ("couette.Cf.Re170", "couette_dns/coue171.dat", 2, 6, None),
        ("couette.Cf.Re258", "couette_dns/coue260.dat", 2, 6, None),
        ("couette.Cf.Re509", "couette_dns/coue507.dat", 2, 6, None),
        ("couette.Cf.Re989", "couette_dns/coue986.dat", 2, 6, None),
        ("couette.Cf.Re1033", "couette_dns/Cou1000.16pi.avg.txt", 2, 6, 7),
        ("couette.Cf.Re1975", "couette_dns/Cou2000.16pi.avg.txt", 2, 6, 7)):
    a = num(DATA / f)
    y, yp = a[:, 0], a[:, 1]
    dudy = a[:, idu] if idu else np.gradient(a[:, iu], yp, edge_order=2)
    total = dudy - a[:, iuv]
    k = (y > 0.2) & (y <= 1.0)
    t = wall_stress(y[k], total[k], np.ones(k.sum()))
    report(row, ROWS[row]["value_centre"] * t, f"   total stress {total[k].min():.4f} to {total[k].max():.4f}")
for box in ("100PI", "020PI"):
    m = num(DATA / f"couette_dns_lee_moser2018/LM_Couette_R0500_{box}_mean_prof.txt")
    v = num(DATA / f"couette_dns_lee_moser2018/LM_Couette_R0500_{box}_vel_fluc_prof.txt")
    total = m[:, 3] - v[:, 5]
    k = m[:, 0] > 0.2
    print(f"  Lee & Moser 2018 {box} box: total stress {total[k].min():.4f} to {total[k].max():.4f}, "
          f"mean {wall_stress(m[k, 0], total[k], np.ones(k.sum())):.4f}")

print("\n== channel Re_tau 934: wall stress fitted to the total stress; U_b+ scales as its inverse square root ==")
a = num(DATA / "channel_dns/hoyas_jimenez_Re950.prof")
y, yp = a[:, 0], a[:, 1]
total = np.gradient(a[:, 2], yp, edge_order=2) - a[:, 10]
k = y > 0.2
t = wall_stress(y[k], total[k], 1 - y[k])
report("channel.Ub.Re934", ROWS["channel.Ub.Re934"]["value_centre"] / np.sqrt(t),
       f"   largest departure from 1 - y/h: {np.abs(total[k] - (1 - y[k])).max():.4f}")

print("\n== rotating pipe: wall stress fitted to <uz ur> - dUz/dr = 1 - y/R ==")
for n, case in (("0.25", "31"), ("0.5", "32"), ("1", "33"), ("2", "34"), ("4", "35")):
    a = num(DATA / f"rotating_pipe_dns/stats_inn_Retau3000_N{n}.dat")
    row = next(i for i in ROWS if i.startswith("rotating_pipe.") and i.endswith("case" + case))
    y = a[:, 1] / ROWS[row]["parameters"]["Re_tau"]
    total = a[:, 8] - a[:, 9]
    k = y > 0.2
    t = wall_stress(y[k], total[k], 1 - y[k])
    report(row, ROWS[row]["value_centre"] * t,
           f"   largest departure from 1 - y/R: {np.abs(total[k] - (1 - y[k])).max():.4f}")


def ckm(name):
    """y, rho, u of the "Group I" block of a Coleman, Kim & Moser file."""
    lines = (DATA / "compressible_dns_ckm1995" / name).read_text().splitlines()
    start = next(k for k, s in enumerate(lines) if "<rho>" in s and "<mu>" in s)
    out = []
    for s in lines[start + 1:]:
        try:
            v = [float(x) for x in s.split()]
        except ValueError:
            v = []
        if len(v) == 8:
            out.append(v)
        elif out:
            break
    a = np.array(out)
    return a[:, 0], a[:, 1], a[:, 4]


print("\n== supersonic channel: Coleman, Kim & Moser 1995 (another group and code; Pr 0.7, mu ~ T^0.7) ==")
print("  C_f = 2 tau_w/(rho_b u_b^2) from the wall slope and bulk integrals; moved to the row's Re_b with C_f ~ Re_b^n")
n = (np.log(ROWS["compressible_channel.Cf.CH15B"]["value_centre"] / ROWS["compressible_channel.Cf.CH15A"]["value_centre"])
     / np.log(ROWS["compressible_channel.Cf.CH15B"]["case_inputs"]["Re_b"]
              / ROWS["compressible_channel.Cf.CH15A"]["case_inputs"]["Re_b"]))
for row, name, utau, retau in (("compressible_channel.Cf.CH15A", "ckm1995_M1.5.dist", 0.0545, 221.6),
                               ("compressible_channel.Cf.CH3", "ckm1995_M3.dist", 0.0387, 451.2)):
    y, rho, u = ckm(name)                                    # utau, Re_tau: as printed in the file's header
    re0 = retau / (rho[0] * utau)                            # rho_b u_b h / mu_w in the file's units, mu_w = 1
    rb = np.trapezoid(rho, y) / 2.0
    ub = np.trapezoid(rho * u, y) / 2.0 / rb
    slope = 0.5 * (u[1] / (y[1] - y[0]) + u[-2] / (y[-1] - y[-2]))
    reb = 2.0 * re0 * rb * ub
    target = ROWS[row]["case_inputs"]["Re_b"]
    for route, tau in (("wall slope", slope / re0), ("header utau", rho[0] * utau ** 2)):
        cf = 2.0 * tau / (rb * ub ** 2)
        report(row, cf * (target / reb) ** n, f"   [{route}] its Re_b {reb:.0f} against {target:.0f}, n {n:.3f}")
