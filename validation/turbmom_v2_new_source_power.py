"""Could a new shear source tell T-ID's two constant sets apart? (reports/turbmom_ops/b1d/v2_fast_shear_plan.md). Models only, no data: both sets run from isotropy at a fixed
S k/eps, difference in b11 b22 b12 at S t 4, 8, 12."""
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]

I = np.eye(3)
G = np.zeros((3, 3))
G[0, 1] = 1.
S, W = (G + G.T) / 2, (G - G.T) / 2


def read():
    """the two printed sets of b1d/screens/tid_stage1.txt: first table, and 'shear numbers below 10 only'"""
    out, block = {}, None
    for line in open(ROOT / "reports/turbmom_ops/b1d/screens/tid_stage1.txt"):
        w = line.split()
        if line and not line[0].isspace():
            block = line.split(":")[0].strip()
        if w and w[0] in ("g1", "g1s", "g3s", "g4", "g5") and len(w) > 2:
            out.setdefault(block, {}).setdefault(w[0], float(w[1]))
    return out


def rate(b, x, g):
    P = -2 * b[0, 1]
    a = b @ S + S @ b
    phi = -(g["g1"] * x + g["g1s"] * P) * b + (.8 - g["g3s"] * np.sqrt((b * b).sum())) * S + g["g4"] * (a - np.trace(a) * I / 3) + g["g5"] * (b @ W.T + W @ b.T)
    R = 2 * (b + I / 3)
    made = -(R @ G.T + G @ R)
    return (made + phi - 2 / 3 * x * I - (P - x) * R) / 2


def run(shear, g, times, h=.02):
    b, out = np.zeros((3, 3)), []
    for i in range(int(round(max(times) / h))):
        k1 = rate(b, 1 / shear, g)
        k2 = rate(b + h / 2 * k1, 1 / shear, g)
        b = b + h * k2
        if any(abs((i + 1) * h - t) < 1e-9 for t in times):
            out.append(np.array([b[0, 0], b[1, 1], b[0, 1]]))
    return out


if __name__ == "__main__":
    sets = read()
    a, z = list(sets)[0], [k for k in sets if k.startswith("shear numbers below 10")][0]
    print(f"sets: '{a}' {sets[a]}; '{z}' {sets[z]}")
    print("difference (whole list less slow runs only) x 1000 in b11 b22 b12; T-ID's errors are 10 for a run, 26 25 10 between papers")
    for shear in (1.5, 3., 5., 7., 10., 15.):
        d = [x - y for x, y in zip(run(shear, sets[a], (4., 8., 12.)), run(shear, sets[z], (4., 8., 12.)))]
        print(f"   S k/eps {shear:4.1f}: " + "; ".join(f"S t {t} " + " ".join("%+4.0f" % (1000 * v) for v in q) for t, q in zip((4, 8, 12), d)))
