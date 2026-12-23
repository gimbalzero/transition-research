"""How well simulations of one flow agree in two quantities of a plane channel, for drafting examiner's lines.  Data only: no law, no model, no candidate.
G = U+(centre) - U+(y+ = 40), the velocity gained above y+ 40;  U_b+ = bulk velocity.  Each code's value minus Lee & Moser's at the same nominal Re_tau,
moved to the same Re_tau with the slope between Lee & Moser's neighbouring cases.
Iwamoto's channels (local files, THTLAB CH12__PG.WL6 to WL10): only the closure of their own integral and the distance from the rows are printed.
   python reports/turbmom_ops/b1d/screens/outer_gain_scatter.py > reports/turbmom_ops/b1d/screens/outer_gain_scatter_output.txt"""
import re
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[4] / "data"


def two(yh, yp, U):
    yh, yp, U = (np.asarray(v, float) for v in (yh, yp, U))
    k = yh <= 1.0001
    yh, yp, U = yh[k], yp[k], U[k]
    if yh[0] > 0:
        yh, yp, U = np.r_[0, yh], np.r_[0, yp], np.r_[0, U]
    Re = yp[-1] / yh[-1]
    return Re, U[-1] - np.interp(np.log(40), np.log(yp[1:]), U[1:]), np.trapezoid(U, yh) / yh[-1]


def lm(p):
    a = np.loadtxt(D / p, comments="%")
    return two(a[:, 0], a[:, 1], a[:, 2])


LM = {180: "channel_dns_lm2015/LM_Channel_0180_mean_prof.txt", 550: "channel_dns_lm2015/LM_Channel_0550_mean_prof.txt",
      1000: "wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat", 2000: "channel_dns_lm2015/LM_Channel_2000_mean_prof.txt",
      5200: "wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat"}
ref = {k: lm(v) for k, v in LM.items()}
Rs = np.array([ref[k][0] for k in ref])


def compare(tag, n, got):
    g0, u0 = (np.interp(np.log(got[0]), np.log(Rs), [ref[k][i] for k in ref]) for i in (1, 2))
    if got[0] < Rs[0]:
        g0, u0 = (ref[180][i] + np.log(got[0] / Rs[0]) * (ref[550][i] - ref[180][i]) / np.log(Rs[1] / Rs[0]) for i in (1, 2))
    print(f"{n:5d} {tag:34s} Re_tau {got[0]:7.1f}   G {got[1] - g0:+.3f} ({100 * (got[1] / g0 - 1):+.2f}%)   U_b+ {got[2] - u0:+.3f} ({100 * (got[2] / u0 - 1):+.2f}%)")


for k, v in ref.items():
    print(f"Lee & Moser {k:5d}   Re_tau {v[0]:7.1f}   G {v[1]:.3f}   U_b+ {v[2]:.3f}")
print("other codes minus Lee & Moser at the same Re_tau")
for n in (180, 550, 950, 2000):
    a = np.loadtxt(D / f"channel_dns/hoyas_jimenez_Re{n}.prof", comments="%")
    compare("Hoyas/del Alamo & Jimenez", n, two(a[:, 0], a[:, 1], a[:, 2]))
for n in (180, 550, 1000, 2000):
    a = np.array([[float(v) for v in q.split()] for q in open(D / f"channel_dns_bpo2014/bpo_chann{n}.dat") if re.match(r"\s*[-+]?[\d.]+E?[-+]?\d*\s", q)])
    compare("Bernardini, Pirozzoli & Orlandi", n, two(a[:, 0], a[:, 1], a[:, 2]))
print("Iwamoto's channels: bulk velocity from the profile against the header's (no value printed)")
for n in (6, 7, 8, 9, 10):
    p = D / f"sources/kasagi/CH12__PG.WL{n}"
    if not p.exists():
        print(f"WL{n}: not here")
        continue
    text = p.read_text(errors="replace").splitlines()
    i = next(k for k, q in enumerate(text) if re.search(r"# j +y/delta +y\+ +u_mean", q))
    rows = []
    for q in text[i + 1:]:
        w = q.split()
        if q.startswith("#") or not w:
            if rows:
                break
            continue
        rows.append([float(v) for v in w])
    a = np.array(rows)
    Re, G, Ub = two(a[:, 1], a[:, 2], a[:, 3])
    Rm = float(re.search(r"Re_m = 2\*delta\*\w+/nu = ([\d.]+)", "\n".join(text)).group(1)) / 2
    print(f"WL{n}: Re_tau {Re:.1f}   header/profile bulk {Rm / Re / Ub - 1:+.4f}   Re_b (U_b h/nu) about {round(Rm, -2):.0f}; nearest channel row in Re_tau {min(abs(Re / r - 1) for r in (186.337, 546.739, 933.964, 2004.3, 4178.9)):.0%}, nearest open-channel row in Re_b {min(abs(Rm / r - 1) for r in (2850.14, 10000.06, 19999.5, 43650, 68600, 147999.8)):.0%}")
