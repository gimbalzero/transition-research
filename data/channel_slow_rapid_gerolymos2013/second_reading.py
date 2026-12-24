"""Second, independent reading of figure 12 of Gerolymos, Senechal & Vallet (2013): from the pixels of the rendered page, not from the vector
curves. Own calibration: the frame is found in the picture; its corners are y+ 0.2 and 1000 and the end labels of each axis. The pixel values are
fixed before the first reading (pressure_strain.csv) is opened for the comparison. Run from the repository root:
    python -I data/channel_slow_rapid_gerolymos2013/second_reading.py"""
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PDF = HERE.parent / "sources/Gerolymos_2013_JFM720_arXiv1101.1876.pdf"
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["pdftoppm", "-png", "-r", "600", "-f", "24", "-l", "24", str(PDF), d + "/p"], check=True)
    A = np.asarray(Image.open(next(Path(d).glob("p*.png"))).convert("RGB")).astype(int)
dark = A.max(2) < 110


def long_lines(M, least):
    """Rows of M with an unbroken dark run of at least `least` pixels: (row, first column, last column)."""
    out = []
    for i in np.flatnonzero(M.sum(1) > least):
        e = np.flatnonzero(np.diff(np.r_[0, M[i].astype(int), 0]))
        out += [(i, a, b - 1) for a, b in zip(e[::2], e[1::2]) if b - a > least]
    return out


rows = [r for r in long_lines(dark, 1000) if r[2] - r[1] < 1400]           # horizontal frame lines are about 1200 pixels long
groups = []
for r in rows:
    g = next((g for g in groups if abs(g[-1][0] - r[0]) < 6 and abs(g[-1][1] - r[1]) < 8), None)
    g.append(r) if g else groups.append([r])
lines = [tuple(np.mean(g, 0)) for g in groups]
assert len(lines) == 8, lines
left = sorted((l for l in lines if l[1] < 1500), key=lambda l: l[0])
right = sorted((l for l in lines if l[1] > 1500), key=lambda l: l[0])
box = {"11": left[:2], "22": left[2:], "12": right[:2], "33": right[2:]}
AXIS = {"11": (-0.06, 0.01), "12": (-0.01, 0.08), "22": (-0.03, 0.04), "33": (-0.005, 0.045)}
INK = {"total": (255, 0, 0), "rapid": (255, 77, 0), "rapid_wall": (255, 0, 255), "slow": (0, 0, 255), "slow_wall": (0, 255, 255), "stokes": (0, 255, 0)}
Y = np.array([28, 31, 35, 39, 42, 46, 50, 55, 64, 79, 99, 119])
second = {}
for q, (t, b) in box.items():
    x0, x1, (lo, hi) = (t[1] + b[1]) / 2, (t[2] + b[2]) / 2, AXIS[q]
    for name, ink in INK.items():
        near = np.abs(A[int(t[0]) + 4:int(b[0]) - 3] - ink).max(2) < 30
        cols, mid = [], []
        for c in range(int(x0) + 4, int(x1) - 4):
            r = np.flatnonzero(near[:, c])
            if len(r) >= 4 and r[-1] - r[0] < 60:
                cols.append(c)
                mid.append(int(t[0]) + 4 + (r[0] + r[-1]) / 2)
        want = x0 + (np.log10(Y) - np.log10(0.2)) / (3 - np.log10(0.2)) * (x1 - x0)
        gap = [np.abs(np.array(cols) - w).min() for w in want]
        v = np.interp(want, cols, mid)
        second[q, name] = lo + (b[0] - v) / (b[0] - t[0]) * (hi - lo), max(gap)

C = np.genfromtxt(HERE / "pressure_strain.csv", delimiter=",", names=True)
print("second reading (pixels) against the first (vector curves), y+ 28 to 119, wall units")
print("part        | component: largest difference (mean difference), slow and total also as a share of the value at y+ 28 to 55")
for name in INK:
    s = []
    for q in ("11", "12", "22", "33"):
        first = np.interp(Y, C["yplus"], C[f"{name}_{q}"])
        dif = second[q, name][0] - first
        share = f", {100 * (abs(dif) / abs(first))[:8].max():.0f}%" if name in ("slow", "total") else ""
        s.append(f"{q}: {abs(dif).max():.5f} ({dif.mean():+.5f}){share}")
    print(f"{name:<11} | " + " | ".join(s))
print("largest gap bridged between dashes, pixels:", int(max(v[1] for v in second.values())))
np.set_printoptions(precision=4, suppress=True)
print("five parts minus total, 12 component, second reading, y+ 28 to 55:", sum(second["12", n][0] for n in INK if n != "total")[:8] - second["12", "total"][0][:8])
print("the same from the first reading:                                  ", sum(np.interp(Y, C["yplus"], C[n + "_12"]) for n in INK if n != "total")[:8] - np.interp(Y, C["yplus"], C["total_12"])[:8])

print("\nWhere the gap sits (first reading): total minus the five parts, 11, 12, 22, 33, and its trace")
gapv = np.array([C["total_" + q] - sum(C[f"{n}_{q}"] for n in INK if n != "total") for q in ("11", "12", "22", "33")])
for y in (0.2, 1, 3, 5, 8, 11, 14, 20, 28, 35, 42, 55, 79):
    g = [np.interp(y, C["yplus"], a) for a in gapv]
    print(f"  y+ {y:5.1f}: " + " ".join(f"{x:+.4f}" for x in g) + f"  trace {g[0] + g[2] + g[3]:+.4f}  total_12 {np.interp(y, C['yplus'], C['total_12']):+.4f}")
w = C["yplus"] > 1
print("least-squares multiple of one part that best gives the gap (all components, y+ above 1) and what is left over:")
for n in INK:
    a = np.concatenate([C[f"{n}_{q}"][w] for q in ("11", "12", "22", "33")])
    g = gapv[:, w].ravel()
    m = a @ g / (a @ a)
    print(f"  {n:<11} x {m:+.2f}: {np.linalg.norm(g - m * a) / np.linalg.norm(g):.2f} of the gap left")
