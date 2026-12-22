"""The split of the pressure-strain term out of the vector figure 12 of Gerolymos, Senechal & Vallet (2013). Run from the repository root:
    python -I data/channel_slow_rapid_gerolymos2013/digitize.py
Needs poppler and data/sources/Gerolymos_2013_JFM720_arXiv1101.1876.pdf (not committed). Writes pressure_strain.csv.
The curves are polylines through the simulation's grid points; each is interpolated linearly in log y+ on to the points of the total."""
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PDF = HERE.parent / "sources/Gerolymos_2013_JFM720_arXiv1101.1876.pdf"
NS = "{http://www.w3.org/2000/svg}"
# frame of each panel: left, right (y+ = 1000), one tick per decade, bottom, top; values at bottom and top (tick labels of the figure)
PANEL = {"11": (123.8, 268.6, 39.13, 355.6, 244.6, -0.06, 0.01), "12": (314.4, 459.2, 39.13, 355.6, 244.6, -0.01, 0.08),
         "22": (123.8, 268.6, 39.13, 485.1, 374.2, -0.03, 0.04), "33": (318.9, 459.2, 37.93, 485.1, 374.2, -0.005, 0.045)}
COLOUR = {(100, 0, 0): "total", (100, 30, 0): "rapid", (100, 0, 100): "rapid_wall", (0, 0, 100): "slow", (0, 100, 100): "slow_wall", (0, 100, 0): "stokes"}
num = lambda s: [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s)]
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["pdftocairo", "-svg", "-f", "24", "-l", "24", str(PDF), d + "/p.svg"], check=True, capture_output=True)
    root = ET.parse(d + "/p.svg").getroot()
par = {c: p for p in root.iter() for c in p}
raw, frames = {}, []
for p in root.iter(NS + "path"):
    v, A, e = num(p.get("d")), np.eye(3), p
    if len(v) < 8 or (par[p].get("id") or "").startswith("glyph") or par[p].tag.endswith("clipPath"):
        continue
    while e is not None:
        t = e.get("transform") or ""
        if t.startswith("matrix"):
            m = num(t)
            A = np.array([[m[0], m[2], m[4]], [m[1], m[3], m[5]], [0, 0, 1]]) @ A
        e = par.get(e)
    xy = np.array(v[:len(v) // 2 * 2]).reshape(-1, 2) @ A[:2, :2].T + A[:2, 2]
    c = tuple(int(round(x)) for x in num(p.get("stroke") or "")[:3])
    if c == (0, 0, 0) and len(xy) == 5 and np.ptp(xy[:, 0]) > 130:
        frames.append((xy[:, 0].min(), xy[:, 0].max(), xy[:, 1].max(), xy[:, 1].min()))
    if c in COLOUR and len(xy) > 20:
        ij = next(k for k, b in PANEL.items() if b[0] - 1 < xy[0, 0] < b[1] and b[4] - 1 < xy[:, 1].mean() < b[3] + 1)
        raw[ij, COLOUR[c]] = xy
out = {}
for ij, (x0, x1, dec, yb, yt, lo, hi) in PANEL.items():
    f = min(frames, key=lambda f: abs(f[0] - x0) + abs(f[2] - yb))
    assert max(abs(np.array(f) - (x0, x1, yb, yt))) < 0.1, f
    for name in COLOUR.values():
        xy = raw[ij, name]
        out[ij, name] = (3 + (xy[:, 0] - f[1]) / dec, lo + (f[2] - xy[:, 1]) / (f[2] - f[3]) * (hi - lo))
grid = out["11", "total"][0]
names = [n for n in COLOUR.values()]
T = {(ij, n): np.interp(grid, *out[ij, n]) for ij in PANEL for n in names}
head = ["yplus"] + [f"{n}_{ij}" for ij in PANEL for n in names]
rows = np.column_stack([10**grid] + [T[ij, n] for ij in PANEL for n in names])
(HERE / "pressure_strain.csv").write_text(",".join(head) + "\n" + "\n".join(f"{r[0]:.2f}," + ",".join(f"{x:.5f}" for x in r[1:]) for r in rows) + "\n")

print(f"points across the half channel: {len(grid)}, y+ {10**grid[0]:.2f} to {10**grid[-1]:.1f}")
w = (10**grid > 30) & (10**grid < 125)
print("Checks at y+ 30 to 125 (wall units; largest difference)")
for ij in PANEL:
    s = sum(T[ij, n] for n in names[1:])
    print(f"  {ij}: five parts minus total {abs(s - T[ij, 'total'])[w].max():.5f}; total is {T[ij, 'total'][w][0]:+.4f} to {T[ij, 'total'][w][-1]:+.4f}")
for n in names:
    print(f"  {n:<10} 11 + 22 + 33: {abs(T['11', n] + T['22', n] + T['33', n])[w].max():.5f}")
H = HERE.parent / "channel_dns"
for ij, f in {"11": "uu", "12": "uv", "22": "vv", "33": "ww"}.items():
    a = np.loadtxt(H / f"hoyas_jimenez_Re180.bal.{f}", comments="%")
    h = np.interp(10**grid[w], a[:, 1], a[:, 4]) * (np.sign(T[ij, "total"][w][0]) * np.sign(np.interp(50, a[:, 1], a[:, 4])))
    r = T[ij, "total"][w] / h
    print(f"  {ij}: total over the held Re 186 simulation {r.min():.2f} to {r.max():.2f}, median {np.median(r):.2f}")
