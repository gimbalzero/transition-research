"""C2 origin-offset / smooth-excess screen (SKETCH LANE, screen-grade). Plan frozen in PLAN.md (commit ed7923e).

Run from the repository root:
  OMP_NUM_THREADS=1 .venv/bin/python -I reports/turbmom_ops/sketches/c2_origin/c2_origin_screen.py
Writes c2_origin_screen.log next to this file. Committed, non-held-out data only.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid as ct
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
R = HERE.parents[3]
D = R / "data"
out = []


def emit(s=""):
    print(s)
    out.append(s)


# ---- closure's own temporal mixing layer (referee quadrature, reports/turbmom_ops/referee/D86_check/tml.py)
k = 0.401


def sol(cp, zf, n=400001):
    z = np.linspace(0, zf, n)
    Lam = k * (cp + z) * (cp - z) / (2 * cp)
    I = -ct(z / Lam, z, initial=0)
    I = I - I[-1]
    phi = 0.5 * I / Lam
    hp = 1 / (2 * np.trapezoid(phi, z))
    Fp = hp * phi
    F = 0.5 + ct(Fp, z, initial=0)
    return z, F, Fp, hp


def ml_own(cp, n=400001):
    zf = brentq(lambda s: np.interp(1.0, *sol(cp, s, n)[:2]) - 0.99, 1.0 + 1e-6, cp - 1e-9)
    z, F, Fp, hp = sol(cp, zf, n)
    theta = 2 * np.trapezoid(F * (1 - F), z)      # momentum thickness (dU = 1), h units
    lc = k * cp / 2                               # centre length kappa*H(cp, cp), h units
    dom = 1 / Fp.max()                            # vorticity thickness, h units
    return dict(hp=hp, theta=theta, lc=lc, dom=dom, G=lc * hp, Gom=dom * hp, Fend=F[-1])


c = 1.118
own = {}
for tag, cp in (("today c", c), ("D86 c'", 2 * c - 1)):
    for n in (200001, 400001):
        m = ml_own(cp, n)
        emit(f"ML own [{tag}={cp:.3f}, n {n}]: h' {m['hp']:.6f}; l_c/theta {m['lc']/m['theta']:.5f}; "
             f"delta_om/theta {m['dom']/m['theta']:.5f}; G=dl_c/dt/dU {m['G']:.6f}; d delta_om/dt/dU {m['Gom']:.6f}; "
             f"F(zf) {m['Fend']:.6f}")
    own[tag] = m

# ---- per-station measurements


def station(y, U, uv):
    o = np.argsort(y)
    y, U, uv = y[o], U[o], uv[o]
    s = np.abs(np.gradient(U, y))
    i = int(np.argmax(-uv))
    lpk = np.sqrt(-uv[i]) / s[i]
    jlo = int(np.argmin(U[:i + 1]))
    jhi = i + int(np.argmax(U[i:]))
    dU = U[jhi] - U[jlo]
    Uc = 0.5 * (U[jhi] + U[jlo])
    dom = dU / s[jlo:jhi + 1].max()
    return lpk, dom, dU, Uc


flows = {}


def add(name, kind, xs, Lb, recs):
    sel = [(x - xs, *v) for x, v in recs if 0.1 <= (x - xs) / Lb <= 0.75]
    flows[name] = (kind, np.array(sel))


# Driver & Seegmiller
for a, Lb in ((0, 6.26), (6, 8.30)):
    rows = [r for r in csv.DictReader(ln for ln in open(D / "backstep_driver1985_profiles" / f"profiles_alpha{a}.csv")
                                      if not ln.startswith("#"))]
    recs = []
    for x in sorted(set(float(r["x_H"]) for r in rows)):
        rr = [r for r in rows if float(r["x_H"]) == x]
        g = lambda key: np.array([float(r[key]) for r in rr])
        recs.append((x, station(g("y_H"), g("U"), g("uv"))))
    add(f"D&S alpha {a}", "sharp", 0.0, Lb, recs)
# hump
rows = [r for r in csv.DictReader(ln for ln in open(D / "hump_greenblatt2006" / "profiles_piv.csv")
                                  if not ln.startswith("#"))]
recs = []
for st in sorted(set(r["station"] for r in rows), key=float):
    rr = [r for r in rows if r["station"] == st]
    g = lambda key: np.array([float(r[key]) for r in rr])
    recs.append((float(np.mean(g("x_c"))), station(g("y_c"), g("U"), g("uv"))))
add("hump", "smooth", 0.665, 1.11 - 0.665, recs)
# curved step
rows = list(csv.DictReader(open(D / "curvedstep_bentaleb2012_les" / "columns.csv")))
recs = []
for xt in sorted(set(float(r["x_target"]) for r in rows)):
    rr = [r for r in rows if float(r["x_target"]) == xt]
    g = lambda key: np.array([float(r[key]) for r in rr])
    recs.append((float(np.mean(g("x"))), station(g("y"), g("U"), g("uv"))))
add("curved step", "smooth", 0.812, 4.348 - 0.812, recs)
# Krank hill Re 10595, bottom layer y/H < 2
recs = []
for n, x in zip(range(1, 11), (0.05, 0.5, 1, 2, 3, 4, 5, 6, 7, 8)):
    A = np.array([[float(v) for v in ln.replace(",", " ").split()]
                  for ln in open(D / "periodic_hill_krank2018" / f"KKW_DNS_Periodic_Hill_Re10595_Station{n:02d}.dat")
                  if ln.strip() and not ln.startswith("%")])
    m = A[:, 0] < 2.0
    recs.append((x, station(A[m, 0], A[m, 1], A[m, 7])))
add("Krank hill", "smooth", 0.195, 4.508 - 0.195, recs)

# ---- fits
emit("\nPer-flow fits over 0.1 <= xi/L_b <= 0.75 (lengths over H, or c for the hump)")
res = {}
for name, (kind, A) in flows.items():
    xi, lpk, dom, dU, Uc = A.T
    r = dU / Uc
    for j in range(len(xi)):
        emit(f"  {name} xi {xi[j]:.3f}: l_pk {lpk[j]:.4f} delta_om {dom[j]:.4f} dU/Uc {r[j]:.3f}")
    out_f = {}
    for q, v in (("l", lpk), ("om", dom)):
        if len(xi) >= 3:
            (b, a), cov = np.polyfit(xi, v, 1, cov=True)
            se = np.sqrt(cov[0, 0])
        else:
            b, a = np.polyfit(xi, v, 1)
            se = float("nan")
        out_f[q] = (a, b, se, b / r.mean())
    res[name] = (kind, out_f, r.mean())
    rl = out_f["l"][3] / own["today c"]["G"]
    ro = out_f["om"][3] / own["today c"]["Gom"]
    emit(f"{name} [{kind}, {len(xi)} stations, <dU/Uc> {r.mean():.3f}]: "
         f"l: a {out_f['l'][0]:.4f} b {out_f['l'][1]:.4f} (se {out_f['l'][2]:.4f}) beta_l {out_f['l'][3]:.4f}; "
         f"om: a {out_f['om'][0]:.4f} b {out_f['om'][1]:.4f} (se {out_f['om'][2]:.4f}) beta_om {out_f['om'][3]:.4f}")
    emit(f"    reported only: beta/own today: l {rl:.2f}, om {ro:.2f}; "
         f"beta/own D86: l {out_f['l'][3]/own[chr(68)+'86 c'+chr(39)]['G']:.2f}, "
         f"om {out_f['om'][3]/own[chr(68)+'86 c'+chr(39)]['Gom']:.2f}")

# ---- Q1
med = lambda kind, q: float(np.median([v[1][q][3] for v in res.values() if v[0] == kind]))
Rl = med("smooth", "l") / med("sharp", "l")
Rom = med("smooth", "om") / med("sharp", "om")
q1 = "ORIGIN SHIFT" if (Rl <= 1.3 and Rom <= 1.3) else ("RATE" if (Rl >= 1.6 and Rom >= 1.6) else "MIXED")
emit(f"\nQ1: R_l {Rl:.2f}, R_om {Rom:.2f} -> {q1}")

# ---- Q2 (O1, today's closure)
m = own["today c"]
theta0 = {"D&S alpha 0": 1.90 / 12.7, "D&S alpha 6": 1.93 / 12.7}
ratios = []
for name, th in theta0.items():
    al = m["lc"] / m["theta"] * th
    ao = m["dom"] / m["theta"] * th
    fl, fo = res[name][1]["l"][0], res[name][1]["om"][0]
    ratios += [al / fl, ao / fo]
    emit(f"Q2 {name}: theta0/H {th:.4f}; a_l pred {al:.4f} fit {fl:.4f} ratio {al/fl:.2f}; "
         f"a_om pred {ao:.4f} fit {fo:.4f} ratio {ao/fo:.2f}")
q2 = "PASS" if all(0.67 <= v <= 1.5 for v in ratios) else "FAIL"
emit(f"Q2: O1 {q2}")
if q1 == "RATE":
    c2 = "KILLED (single closure slope cannot serve sharp and smooth separations; a type split is an R4 switch)"
elif q1 == "ORIGIN SHIFT" and q2 == "PASS":
    c2 = "SURVIVES -> derivation"
else:
    c2 = "PARKED (not ready for a derivation)"
emit(f"C2 verdict (screen-grade): {c2}")
(HERE / "c2_origin_screen.log").write_text("\n".join(out) + "\n")
