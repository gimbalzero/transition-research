"""Pixel digitisation of Johansson & George (thesis Paper 8) figure 17: centreline wavenumber spectra
F11/(<u^2> delta*) vs k1 delta*, x/D 30-150. Needs the thesis PDF rendered at 400 dpi (page 122):
  pdftoppm -r 400 -f 122 -l 122 -png data/sources/johansson2002/Johansson02.pdf data/sources/johansson2002/hi
Run: .venv/bin/python -I data/round_wake_johansson2003/digitize_spectrum.py <png> > spectrum_centreline.csv
Axis box found from the frame lines: x 919.5 px (k=1e-3) to 2407.5 px (k=1e2); y 692 px (F=1) to 1865.5 px (1e-3).
Per pixel column the dark pixels are taken; columns on tick marks (dark pixels at the frame) and the legend box
are dropped; the -5/3 guide line is removed by keeping, at k > 1.5, only pixels within 25% of the column median
of the data band. Reported: median (all seven stations) and the band (min, max) over the stations."""
import sys
import numpy as np
from PIL import Image

im = np.array(Image.open(sys.argv[1]).convert("L")).astype(float)
dark = im < 170
x0, x1, y0, y1 = 919.5, 2407.5, 692.0, 1865.5
kx = lambda c: 10 ** (-3 + 5 * (c - x0) / (x1 - x0))
fy = lambda r: 10 ** (-3 * (r - y0) / (y1 - y0))
out = []
for c in range(int(x0) + 4, int(x1) - 4):
    col = dark[int(y0) + 6:int(y1) - 6, c]
    if dark[int(y0) + 1:int(y0) + 20, c].any() or dark[int(y1) - 20:int(y1) - 1, c].any():
        continue                                  # tick mark column
    rows = np.where(col)[0] + int(y0) + 6
    if 1255 < c < 1745:
        rows = rows[(rows < 1280) | (rows > 1660)]  # legend box
    if len(rows) < 2:
        continue
    v = fy(rows)
    k = kx(c)
    m = np.median(v)
    if k > 1.5:
        v = v[np.abs(np.log(v / m)) < np.log(1.25)]
    if len(v) == 0:
        continue
    out.append((k, np.median(v), v.min(), v.max()))
out = np.array(out)
# bin to 20 points per decade
edges = 10 ** np.arange(-2.1, 1.45, 0.05)
print("# k1_delta*, F11/(u2 delta*) median, band_min, band_max  (Johansson & George, Paper 8 fig 17)")
for a, b in zip(edges[:-1], edges[1:]):
    s = out[(out[:, 0] >= a) & (out[:, 0] < b)]
    if len(s):
        print(f"{np.sqrt(a*b):.4g},{np.median(s[:,1]):.4g},{np.median(s[:,2]):.4g},{np.median(s[:,3]):.4g}")
