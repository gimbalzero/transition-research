"""Second routes through the sources' own data for B1D rows whose limit is the floor.

For reports/turbmom_ops/b1d/source_uncertainty.md. Data only: no model is run, nothing frozen is read except the
row centres and floors, and nothing is changed. The routes are second values printed by the same authors, the source's own
scatter, and an independent profile set; the stress-balance fits are in turbmom_b1d_stress_route.py. A figure here is evidence for a judged amendment, not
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


FILES = (("R3", 3.0, "R3"), ("R6", 6.0, "R6"), ("R10", 10.0, "R10"), ("R20", 20.0, "R20"), ("R40.5", 40.5, "R40"))


def curved(stem, rc, re):
    a = num(DATA / f"curved_channel_dns/{stem}_Re{re}_stats_out.dat")
    wall = a[0, 9] / re, -a[-1, 9] / re                                     # end rows hold the wall shear rates
    a = a[1:-1]
    return a[:, 1], rc - 0.5 + a[:, 1], a[:, 9] / re + a[:, 8], wall        # viscous + (-<u'v'>), units U_b^2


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

print("\n== curved channel: the same error across the gap, and the best single factor on the Reynolds-stress column ==")
for name, rc, stem in FILES:
    for re in (40000, 87000):
        y, r, tau, (wi, wo) = curved(stem, rc, re)
        a = num(DATA / f"curved_channel_dns/{stem}_Re{re}_stats_out.dat")[1:-1]
        ri, ro = rc - 0.5, rc + 0.5
        p = (ri ** 2 * wi + ro ** 2 * wo) / (ri ** 2 - ro ** 2)
        exact = (p * r ** 2 + ri ** 2 * (wi - p)) / r ** 2
        mean = (wi + wo) / 2
        res = " ".join(f"{100 * np.interp(t, y, (tau - exact) / mean):+.2f}" for t in (.05, .2, .35, .5, .65, .8, .95))
        visc, uv = a[:, 9] / re, a[:, 8]
        f = np.sum((exact - visc) * uv) / np.sum(uv ** 2)
        print(f"  {name:<6s} {re:5d}  at y/H .05 to .95: {res}   factor {f:.4f} leaves max "
              f"{100 * np.abs((visc + f * uv - exact) / mean).max():.2f}")

print("\n== curved channel: Soldati, Orlandi & Pirozzoli 2025, table 1 (r_c/delta 40.5, Re_b 87000), same group ==")
for side, ret in (("convex", 1824.0), ("concave", 2177.0)):
    report(f"curved_channel.Cf_{side}.R40.5.Re87000", 8.0 * (ret / 87000.0) ** 2, f"   Re_tau {ret:.0f} as printed")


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
