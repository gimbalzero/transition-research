"""fp17: score the committed LOOP12 table (fp16_sbend_table.json) against Chebbi, Holloway & Tavoularis (1998).
Criterion in LOOP12_FREEZE.md. Owner sandbox, screen-grade. Exits non-zero on FAIL."""
import json
import os
import re
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
names = ["uu/q2", "vv/q2", "ww/q2", "-uv/q2"]
tab = {k: np.array(v) for k, v in json.load(open(os.path.join(HERE, "fp16_sbend_table.json"))).items()}
rows = []
for ln in open(os.path.join(HERE, "..", "..", "..", "data", "curved_shear_sbend_chebbi1998", "HOM28B.DAT")):
    p = ln.split()
    if len(p) == 5 and all(re.fullmatch(r"-?\d*\.?\d+", t) for t in p):
        rows.append([float(t) for t in p])
d = np.array(rows)
d = d[(d[:, 0] >= 0.85) & (d[:, 0] <= 12.32)]
x = d[:, 0]
meas = d[:, 1:] / d[:, 1:4].sum(1)[:, None]


def at(key):
    a = tab[key]
    return np.array([[np.interp(xi, a[:, 0], a[:, j]) for j in range(1, 5)] for xi in x])


mod, half = at("scored"), at("half_step")
ok = True
st = tab["scored"][0, 1:]
c1 = bool(np.max(np.abs(st / np.array([0.511, 0.182, 0.306, 0.127]) - 1)) < 0.02)
c2 = float(np.max(np.abs(half / mod - 1)))
print(f"self-check, spin-up state {np.round(st, 3)}: {'PASS' if c1 else 'FAIL'}")
print(f"self-check, half step changes scored values by at most {c2:.1%}: {'PASS' if c2 < 0.02 else 'FAIL'}")
ok &= c1 and c2 < 0.02
print(f"stations scored: {len(x)}")
print("  s/h   | measured uu vv ww -uv      | model uu vv ww -uv")
for xi, m, p in zip(x, meas, mod):
    print(f"  {xi:5.2f} | " + " ".join(f"{v:.3f}" for v in m) + "  | " + " ".join(f"{v:.3f}" for v in p))
for j, n in enumerate(names):
    for key in ("scored", "G1.2", "G2.0", "mirrored"):
        e = float(np.mean(np.abs(at(key)[:, j] / meas[:, j] - 1)))
        if key == "scored":
            good = e <= 0.15
            ok &= good
            print(f"{n}: mean absolute error {e:.1%} (limit 15%): {'PASS' if good else 'FAIL'}")
        else:
            print(f"      not scored, {key}: {e:.1%}")
i0, i1, i2 = (int(np.argmin(np.abs(x - v))) for v in (0.85, 5.07, 9.30))
for label, a, b in (("destabilising bend", i0, i1), ("stabilising bend", i1, i2)):
    dm, dp = meas[b, 3] - meas[a, 3], mod[b, 3] - mod[a, 3]
    good = abs(dp) < 0.02 if abs(dm) < 0.01 else bool(dm * dp > 0 and 0.5 <= dp / dm <= 2.0)
    ok &= good
    print(f"change in -uv/q2 over the {label} (s/h {x[a]:.2f} to {x[b]:.2f}): measured {dm:+.3f}, model {dp:+.3f}: {'PASS' if good else 'FAIL'}")
print("VERDICT: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
