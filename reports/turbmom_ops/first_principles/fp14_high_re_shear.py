"""fp14: the committed LOOP4 and LOOP2 states against Tavoularis & Corrsin (1981), as frozen in LOOP10_FREEZE.md
(145c47d). No model is rerun. Owner sandbox, 2026-12-13. Screen-grade. Exits non-zero if the frozen criterion FAILS.
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
f = os.path.join(HERE, "..", "..", "..", "data", "homogeneous_shear_tavoularis_corrsin1981", "HOM21A.DAT")
rows = np.array([[float(t) for t in ln.split()] for ln in open(f).read().splitlines()[5:] if ln.strip()])
last = rows[-3:]
q2 = last[:, 1] + last[:, 2] + last[:, 3]
meas = np.array([np.mean(last[:, 1] / q2), np.mean(last[:, 2] / q2), np.mean(last[:, 3] / q2), np.mean(last[:, 4])])
names = ["uu/q2", "vv/q2", "ww/q2", "correlation coefficient"]
print(f"measured (last three stations, x1/h {last[0,0]:.1f} to {last[-1,0]:.1f}): " + ", ".join(f"{n} {v:.3f}" for n, v in zip(names, meas))
      + f"; implied -uv/q2 {meas[3]*np.sqrt(meas[0]*meas[1]):.3f}")
ok = False
for tag, (uu, vv, ww, uv) in (("LOOP4 (scored)", (0.511, 0.182, 0.306, 0.127)), ("LOOP2 (reported)", (0.520, 0.156, 0.324, 0.114))):
    pred = np.array([uu, vv, ww, uv / np.sqrt(uu * vv)])
    err = pred / meas - 1
    good = bool(np.all(np.abs(err) <= 0.15))
    print(f"{tag}: " + ", ".join(f"{n} {v:.3f} ({e:+.0%})" for n, v, e in zip(names, pred, err)) + f": {'within 15%' if good else 'outside 15%'}")
    if tag.startswith("LOOP4"):
        ok = good
print("VERDICT: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
