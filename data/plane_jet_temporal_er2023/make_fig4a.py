"""Digitise fig. 4(a) of Er, Laval & Vassilicos (2023), accepted version (HAL hal-04201069), page 13:
K0/R0 (blue, left axis 2.0-3.0) and K0/u0^2 (red, right axis 0.00-0.15) against t/T_ref (30-100).
Run: python -I data/plane_jet_temporal_er2023/make_fig4a.py data/sources/Er_2023_JFM_temporal_planar_jet_DNS.pdf
Calibration (300 dpi render): the axis labels are inside an embedded image, so the frame is used. Frame rows 259.5
(top) and 490.5 (bottom), with the left-axis tick at row 378.5 = 2.5; a straight-line fit through (259.5, 3.0),
(378.5, 2.5), (490.5, 2.0) maps rows to the left axis, and the same fraction to the right axis (0.00-0.15). Frame
columns 427.5 (t/T_ref = 30, the start of the plotted range, read from the 130-dpi render: 31 +- 1) and 885 (100).
Curves: pure red and pure blue pixels inside the frame, median row per column.
"""
import subprocess, sys, tempfile, pathlib
import numpy as np
from PIL import Image
pdf = pathlib.Path(sys.argv[1]); out = pathlib.Path(__file__).resolve().parent
tmp = pathlib.Path(tempfile.mkdtemp())
subprocess.run(["pdftoppm", "-r", "300", "-png", "-f", "13", "-l", "13", str(pdf), str(tmp / "p")], check=True)
im = np.array(Image.open(next(tmp.glob("p*.png"))).convert("RGB")).astype(int)
R, G, B = im[..., 0], im[..., 1], im[..., 2]
top, bot, left, right = 262, 488, 430, 883
rows = np.array([259.5, 378.5, 490.5]); vals = np.array([3.0, 2.5, 2.0])
a, b = np.polyfit(rows, vals, 1)
frac = lambda r: (a * r + b - 2.0) / 1.0                 # 0 at the bottom, 1 at the top
tmap = lambda c: 30.0 + 70.0 * (c - 427.5) / (885 - 427.5)
red = (R > 180) & (G < 90) & (B < 90); blue = (B > 150) & (R < 90) & (G < 120)
lines = ["# Er, Laval & Vassilicos 2023 JFM 970 A33 (accepted version, HAL), fig. 4a, digitised by make_fig4a.py",
         "# K0 = centreplane turbulent kinetic energy, R0 = max of <u'v'>, u0 = centreline mean velocity; reading error about +-0.03 (K0/R0), +-0.003 (K0/u0^2)",
         "t_over_Tref,K0_over_R0,K0_over_u0sq"]
for c in range(left, right, 6):
    rb = np.nonzero(blue[top:bot, c])[0]; rr = np.nonzero(red[top:bot, c])[0]
    if len(rb) and len(rr):
        lines.append("%.1f,%.3f,%.4f" % (tmap(c), 2.0 + frac(np.median(rb) + top), 0.15 * frac(np.median(rr) + top)))
(out / "fig4a.csv").write_text("\n".join(lines) + "\n")
d = np.array([[float(v) for v in l.split(",")] for l in lines[3:]])
m = (d[:, 0] >= 30) & (d[:, 0] <= 80)
print("t 30-80: K0/R0 mean %.2f, K0/u0^2 mean %.4f (range %.4f-%.4f); R0/u0^2 = %.4f" % (
    d[m, 1].mean(), d[m, 2].mean(), d[m, 2].min(), d[m, 2].max(), (d[m, 2] / d[m, 1]).mean()))
