"""D78 part 5: comparison of the committed D78 numbers with measured values (written and run only after the numbers
were committed in turbmom_d78_channel.log, turbmom_d78_channel2000.log, turbmom_d78_loglayer.log and turbmom_d78_freeshear.log).

Measured kappa band: requirements.md L1 (0.38-0.41). Measured B: read here from the committed channel DNS
(data/channel_dns, Hoyas & Jimenez 2006/2008 Re_tau 2003; Lozano-Duran & Jimenez 2014 Re_tau 4179) as the mean of
U+ - ln(y+)/kappa over y+ 100 to 0.15 Re_tau, at the two ends of the kappa band. Free-shear bands: the benchmark rows
in src/turbmom/scorecard.py. Nothing here is solved.
"""
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.scorecard import ROW  # noqa: E402


def logvals(name, pattern):
    text = (ROOT / "validation" / name).read_text()
    return [m.groups() for m in re.finditer(pattern, text)]


def prof(fname):
    rows = [l.split() for l in (ROOT / "data" / "channel_dns" / fname).read_text().splitlines()
            if l.strip() and not l.lstrip().startswith("%")]
    a = np.array(rows, float)
    return a[:, 1], a[:, 2]


print("D78 part 5: committed D78 numbers against measured values\n")
K_LO, K_HI = 0.38, 0.41
print(f"measured kappa band (requirements.md L1): {K_LO}-{K_HI}")
for f, Rt in (("hoyas_jimenez_Re2000.prof", 2003), ("lozano_jimenez_Re4200.prof", 4179)):
    yp, Up = prof(f)
    m = (yp >= 100) & (yp <= 0.15 * Rt)
    Bs = [np.mean(Up[m] - np.log(yp[m]) / k) for k in (K_LO, K_HI)]
    print(f"  {f}: B over y+ 100-{0.15 * Rt:.0f} = {Bs[0]:.2f} (kappa {K_LO}) to {Bs[1]:.2f} (kappa {K_HI})")

print("\nkappa from the conditions (logs) against the band")
pat = r"(modal|energy) (mol|ev0|ev1)\s+Re_tau\s+(\d+) (W1|W2p) A\s+([\d.]+): kappa_[mE] = ([\d.]+)"
for kind, op, Rt, fam, A, k in (logvals("turbmom_d78_channel.log", pat)
                                 + logvals("turbmom_d78_channel2000.log", pat)):
    k = float(k)
    print(f"  {kind:6s} {op:3s} Re_tau {Rt:>4s} {fam:3s} A {A:>4s}: kappa {k:.4f} = {k / K_HI:.3f}-{k / K_LO:.3f}"
          " x the band")
for op, k in logvals("turbmom_d78_loglayer.log", r"kappa_E \(log layer, (ev\d)\) = sqrt\(Phi\) = ([\d.]+)"):
    k = float(k)
    print(f"  energy {op} log layer (no family, no Re_tau): kappa {k:.4f} = {k / K_HI:.3f}-{k / K_LO:.3f} x the band")
for op, k in logvals("turbmom_d78_loglayer.log", r"kappa_E \(log layer, (ev\d)\) = sqrt\(Phi\) = ([\d.]+)"):
    print(f"  (coincidence noted in D78 section 6: Phi = kappa_E^2 for {op} = {float(k) ** 2:.4f}; no committed condition "
          "gives kappa = Phi)")
print("\nRe_tau 2000 modal signs (no root): " + "; ".join(
    f"{op} kappa {k}: {g}" for op, k, g in logvals("turbmom_d78_channel2000.log",
                                                    r"modal (\w+)\s+kappa ([\d.]+): sup growth (\S+)")))
print("\nB of the neutral members against the measured range (logs)")
patB = r"Re_tau\s+(\d+) (\w+)\s*: kappa ([\d.]+)\s+B\(kappa, 25.4\) = ([-+\d.]+)"
for Rt, op, k, B in logvals("turbmom_d78_channel.log", patB) + logvals("turbmom_d78_channel2000.log", patB):
    print(f"  Re_tau {Rt:>4s} {op:4s}: kappa {k}, B {B}")
for k in logvals("turbmom_d78_loglayer.log", r"kappa_E \(log layer, ev\d\) = sqrt\(Phi\) = ([\d.]+)"):
    k = float(k[0])
    print(f"  extremum on the log-layer energy root kappa {k:.4f} (M8 only; M5 on M1-M4 not evaluated): A -> 0 in W1,"
          f" B = (ln 4kappa - 1)/kappa = {(np.log(4 * k) - 1) / k:+.3f}")

print("\nfree shear (benchmark bands from src/turbmom/scorecard.py)")
pj = ROW["S:plane_jet"]
pw = ROW["S:plane_wake"]
for name, S in logvals("turbmom_d78_freeshear.log", r"(plane jet|plane wake) \[[^\]]*\]\s+sinuous Re_c = [\d.]+ at alpha [\d.]+; S = ([\d.]+)"):
    r = pj if name == "plane jet" else pw
    print(f"  M2 {name}: S {float(S):.3f} against {r.lo:.3f}-{r.hi:.3f} ({float(S) / r.hi:.1f}-{float(S) / r.lo:.1f} x)")
for name, S in logvals("turbmom_d78_freeshear.log", r"(plane jet|plane wake) \[[^\]]*\]\n(?:.*\n)*?\s+lower bound from beta 0.025: R_E <= [\d.]+, S_E = k mu1 >= ([\d.]+)"):
    r = pj if name == "plane jet" else pw
    print(f"  M4 {name}: no neutral state; already at beta 0.025 S_E >= {float(S):.2f} against {r.lo:.3f}-{r.hi:.3f}")
print("  mixing layer: no neutral state under M2 or M4 (log); band "
      f"{ROW['S:mix0'].lo:.2f}-{ROW['S:mix0'].hi:.2f}")
