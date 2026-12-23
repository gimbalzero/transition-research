"""Part A of two_wall_premise.py against every plain-channel source held, not Wang et al. alone (asked by the coordinator).  Arithmetic on committed numbers:
no solve (a solve at this Reynolds number would be a twin of an annulus row), no line, no candidate.  Version 1's C_f at Re_b 2450 is its committed
excess over Wang (+5.70%) times Wang's value; all are brought to Re_b 2495 with C_f ~ Re_b^-0.27.  Zhao's annuli from validation/turbmom_annulus.log."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
out = (ROOT / "reports/turbmom_ops/b1d/screens/two_wall_premise_output.txt").read_text()
src = {m[1].strip(): float(m[2]) for m in re.finditer(r"^   (\w.*?Re_tau \d+) .*-> ([\d.]+)", out, re.M)}
v1 = src["Wang et al. 2026, Re_tau 157"] * 1.0570
print(f"version 1 at Re_b 2495: 1000 C_f {v1:.3f}; plain channel, excess over")
for k, x in src.items():
    print(f"   {k:34s} {100 * (v1 / x - 1):+.1f}%")
print("Zhao et al., Re_b 3000 on the half gap, version 1's friction error (2 x the error in Re_tau; rounding of Re_tau +-0.5%):")
log = (ROOT / "validation/turbmom_annulus.log").read_text().split("circumference ratio to each")[1].split("HELD-OUT")[0]
for m in re.finditer(r"^ *(\S+) \| (\d+) +([\d.]+) .*?\| (\d+) +([\d.]+)", log, re.M):
    ratio = "plain channel" if m[1] == "inf" else f"radius ratio {float(m[1]) / (float(m[1]) + 2):.2f}"
    print(f"   {ratio:18s} inner {100 * ((float(m[3]) / float(m[2])) ** 2 - 1):+.1f}%   outer {100 * ((float(m[5]) / float(m[4])) ** 2 - 1):+.1f}%")
