"""b11 and b12 out of the vector figure 4 of Okamoto (2014). Run from the repository root:
    python -I data/streamwise_rotating_shear_okamoto2014/digitize.py
Needs poppler and data/sources/Okamoto_2014_JFST9_streamwise_rotating_shear.pdf (not committed). Writes stresses.csv.
Markers do not tell the rotation numbers apart (the line style does), so at each St the three squares are assigned by order, which
the printed curves show does not change for St >= 8: b11 rises and |b12| falls from N 0 to 4 to 16."""
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PDF = HERE.parent / "sources/Okamoto_2014_JFST9_streamwise_rotating_shear.pdf"
NS = "{http://www.w3.org/2000/svg}"
# box corners from the frame lines (x0, y at bottom, x1, y at top) and the labels there
BOX = {"b11": (137.9, 446.5, 290.9, 337.5, -0.4, 0.8), "b12": (317.0, 446.5, 470.6, 337.5, -0.2, 0.2)}

num = lambda s: [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s)]
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["pdftocairo", "-svg", "-f", "4", "-l", "4", str(PDF), d + "/p.svg"], check=True, capture_output=True)
    root = ET.parse(d + "/p.svg").getroot()
par = {c: p for p in root.iter() for c in p}
squares, frames = [], []
for p in root.iter(NS + "path"):
    v, A, e = num(p.get("d")), np.eye(3), p
    if len(v) < 4 or (par[p].get("id") or "").startswith("glyph"):
        continue
    while e is not None:
        t = e.get("transform") or ""
        if t.startswith("matrix"):
            m = num(t)
            A = np.array([[m[0], m[2], m[4]], [m[1], m[3], m[5]], [0, 0, 1]]) @ A
        e = par.get(e)
    xy = np.array(v[:len(v) // 2 * 2]).reshape(-1, 2) @ A[:2, :2].T + A[:2, 2]
    s, c = np.ptp(xy, axis=0), (xy.max(0) + xy.min(0)) / 2
    kind = "".join(re.findall("[MLCZ]", p.get("d")))
    if kind == "MLLLZM" and 2 < s[0] < 4 and 2 < s[1] < 4:
        squares.append(tuple(np.round(c, 1)))
    if kind == "MLLLZM" and s[0] > 100 and 100 < s[1] < 120:
        frames.append(np.round(np.r_[xy.min(0), xy.max(0)], 1).tolist())
print("frames found:", frames)
rows = []
for q, (x0, y0, x1, y1, lo, hi) in BOX.items():
    pts = sorted({c for c in squares if x0 - 1 < c[0] < x1 + 1 and y1 - 1 < c[1] < y0 + 1})
    by = {}
    for x, y in pts:
        St = 20 * (x - x0) / (x1 - x0)
        if abs(St / 2 - round(St / 2)) < 0.03:
            by.setdefault(2 * round(St / 2), []).append(lo + (y0 - y) / (y0 - y1) * (hi - lo))
    for St, v in sorted(by.items()):
        v = sorted(set(np.round(v, 3)))
        v = [x for i, x in enumerate(v) if i == 0 or x - v[i - 1] > 0.004]      # each square is drawn twice
        v = v[-3:] if q == "b11" else v[:3]                                     # the other components lie below / above these
        if St >= 8:
            rows += [f"{q},{N},{St},{x:.3f}" for N, x in zip((0, 4, 16), v)]
(HERE / "stresses.csv").write_text("quantity,N,St,value\n" + "\n".join(rows) + "\n")
T = {tuple(r.split(",")[:3]): float(r.split(",")[3]) for r in rows}
for N in ("0", "4", "16"):
    for q in ("b11", "b12"):
        v = [x for (a, n, _), x in T.items() if a == q and n == N]
        print(f"N {N:<3} {q}, St 8 to 20: {min(v):+.3f} to {max(v):+.3f}, mean {np.mean(v):+.3f} ({len(v)} stations)")
