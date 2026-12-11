"""Conditioning of the KKH Couette-Poiseuille moving-wall rows (data and scoring check; no model is solved).

Diagnostic (assumption test of the TARGET, not of any law): the scorecard does not solve for the moving-wall
Re_tau. It computes Rm = sqrt(|tf - 2a|)*Re from the solved fixed-wall stress tf and the header pressure gradient a
(src/turbmom/scorecard.py, kind == "kkh"). This script shows
  1. the logged moving-wall errors of every model follow from its logged fixed-wall error alone;
  2. the amplification dlnRm/dlnRf = -Rf^2/Rm^2;
  3. the header a against the a implied by the DNS's own moving-wall velocity gradient.
Data: data/couette_poiseuille_kkh/kkh_cp?.dat (Kuroda, Kasagi & Hirata; ERCOFTAC case 046), columns y/delta, U+.
Logged errors: validation/turbmom_scorecard_k.log (models: principle, k-w 2006, R74 consts, K1).
"""
import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
KKH = {"CP1": (1800, 4.34e-3, 148, 79.0), "CP2": (2640, 1.86e-3, 152, 49.0), "CP3": (3000, 1.33e-3, 154, 17.7)}
MODELS = ["principle", "k-w 2006", "R74 consts", "K1"]


def logged():
    out = {}
    for line in (ROOT / "validation/turbmom_scorecard_k.log").read_text().splitlines():
        m = re.match(r"\| Couette-Poiseuille \(KKH\), (CP\d) \| Re_tau error % \((fixed|moving) wall\)", line)
        if not m:
            continue
        cells = [c.strip() for c in line.split("|")[1:-1]]
        vals = [float(c.split("%")[0]) for c in cells[4:] if c not in ("–", "")]
        out[(m.group(1), m.group(2))] = vals[:4]
    return out


def main():
    L = logged()
    print("1. Moving-wall error rebuilt from the fixed-wall error alone: Rm = sqrt(2 a Re^2 - (Rf (1+e_f))^2)")
    print(f"{'case':5s} {'model':11s} {'e_f %':>7s} {'pred e_m %':>11s} {'logged e_m %':>13s}")
    worst = 0.0
    for c, (Re, a, Rf, Rm) in KKH.items():
        for j, name in enumerate(MODELS):
            ef = L[(c, "fixed")][j]
            em = L[(c, "moving")][j]
            pred = (np.sqrt(2 * a * Re**2 - (Rf * (1 + ef / 100)) ** 2) / Rm - 1) * 100
            worst = max(worst, abs(pred - em))
            print(f"{c:5s} {name:11s} {ef:+7.1f} {pred:+11.1f} {em:+13.1f}")
    print(f"largest |pred - logged| = {worst:.2f} pts")

    print("\n2. Amplification and the target each row implies for a perfect fixed-wall prediction")
    print(f"{'case':5s} {'Rf^2/Rm^2':>10s} {'Rf accuracy for +-3% on Rm':>27s} {'Rm(header a, Rf)':>17s} {'vs stated':>10s}")
    for c, (Re, a, Rf, Rm) in KKH.items():
        cond = Rf**2 / Rm**2
        rm_h = np.sqrt(2 * a * Re**2 - Rf**2)
        print(f"{c:5s} {cond:10.1f} {3 / cond:26.2f}% {rm_h:17.1f} {(rm_h / Rm - 1) * 100:+9.1f}%")

    print("\n3. Header a against the a implied by the DNS moving-wall gradient: a = (1 - dU+/dy+|_2delta)/2 * Rf^2/Re^2")
    print("   (balance: tau_m = tau_f - 2a, both in Uw^2 units; dU+/dy+|_2delta = tau_m/tau_f)")
    print(f"{'case':5s} {'a header':>10s} {'a DNS':>10s} {'diff %':>7s} {'Rm from a DNS':>14s}")
    for c, (Re, a, Rf, Rm) in KKH.items():
        d = np.loadtxt(ROOT / f"data/couette_poiseuille_kkh/kkh_{c.lower()}.dat")
        y, U = d[:, 0], d[:, 1]
        dudy = np.gradient(U, y * Rf, edge_order=2)
        a_dns = (1 - dudy[-1]) / 2 * Rf**2 / Re**2
        rm = np.sqrt(abs(Rf**2 - 2 * a_dns * Re**2))
        print(f"{c:5s} {a:10.4e} {a_dns:10.4e} {(a_dns / a - 1) * 100:+7.2f} {rm:14.1f}")


if __name__ == "__main__":
    main()
