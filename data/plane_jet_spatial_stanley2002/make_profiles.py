"""Digitise the DNS curves of Stanley, Sarkar & Mellado (2002) figs. 12-13 (page 16 of the PDF).

Run (needs the PDF, which is not committed):
    python -I data/plane_jet_spatial_stanley2002/make_profiles.py data/sources/Stanley_2002_JFM_planar_jet_DNS.pdf
Renders page 16 at 300 dpi (pdftoppm), calibrates each panel on its tick labels (positions from pdftotext -bbox),
and traces the DNS lines column by column from the right end of each panel leftwards (thin dark runs only, maximum
jump 12 px per column, widened by 2 px per skipped column, so the hollow experimental symbols are not followed). The two DNS lines (x/h = 10.5 and 12.0)
are drawn close together and are NOT separated: the trace follows whichever is continuous, and the upper and lower
thin runs within 10 px of the trace give the band reported as lo/hi.
"""
import re, subprocess, sys, tempfile, pathlib
import numpy as np
from PIL import Image
from scipy import ndimage

pdf = pathlib.Path(sys.argv[1]); out = pathlib.Path(__file__).resolve().parent
tmp = pathlib.Path(tempfile.mkdtemp())
subprocess.run(["pdftoppm", "-r", "300", "-png", "-f", "16", "-l", "16", str(pdf), str(tmp / "p")], check=True)
img = np.array(Image.open(next(tmp.glob("p*.png"))).convert("L")) < 128
bbox = subprocess.run(["pdftotext", "-f", "16", "-l", "16", "-bbox", str(pdf), "-"], capture_output=True, text=True).stdout
f = 300 / 72
words = [(m.group(5), (float(m.group(1)) + float(m.group(3))) / 2 * f, (float(m.group(2)) + float(m.group(4))) / 2 * f)
         for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', bbox)]

# frames found on the render (inner edges): (top, bottom, left, right) in px; x axis 0..3 spans left..right
PANELS = {"uu": (562, 1143, 640, 1187, 0, 1200, ("0.1", "0.2", "0.3")),
          "vv": (562, 1143, 1386, 1935, 1300, 1400, ("0.1", "0.2", "0.3")),
          "ww": (1468, 2049, 640, 1187, 0, 1200, ("0.1", "0.2", "0.3")),
          "uv": (1468, 2049, 1386, 1935, 1300, 1400, ("0.01", "0.02", "0.03"))}

rows = []
for name, (top, bot, left, right, xlo, xhi, labs) in PANELS.items():
    pts = [(float(w), yc) for w, xc, yc in words if w in labs and xlo <= xc <= xhi and top - 40 <= yc <= bot]
    vals, pys = np.array([p[0] for p in pts] + [0.0]), np.array([p[1] for p in pts] + [bot])
    a, b = np.polyfit(pys, vals, 1)                     # value = a * row + b
    xpx = lambda c: 3.0 * (c - left) / (right - left)
    M = 18                                              # skip the frame and its inward tick marks
    sub = img[top + M:bot - M, left + M:right - M].copy()
    lab, nlab = ndimage.label(sub, structure=np.ones((3, 3)))
    sl = ndimage.find_objects(lab)
    wide = [i + 1 for i, s_ in enumerate(sl) if s_[1].stop - s_[1].start > 0.6 * sub.shape[1]]
    sub = np.isin(lab, wide)                            # keep only long connected strokes (the DNS lines)
    def runs(col):
        r, out_, s = sub[:, col], [], None
        for i, v in enumerate(r):
            if v and s is None: s = i
            if (not v or i == len(r) - 1) and s is not None:
                e = i if not v else i + 1
                if e - s <= 7: out_.append((s + e - 1) / 2)
                s = None
        return out_
    ncol = sub.shape[1]
    # start: rightmost column, lowest thin run above the frame bottom (curves end near zero at y/dU = 3)
    prev = None; trace = {}; gap = 0
    for col in range(ncol - 1, -1, -1):
        rr = runs(col)
        if not rr:
            gap += 1; continue
        if prev is None:
            prev = max(rr); trace[col] = (prev, prev, prev); continue
        near = [r for r in rr if abs(r - prev) <= 12 + 2 * gap]   # the window widens across gaps (symbols)
        if not near:
            gap += 1; continue
        gap = 0
        cur = min(near, key=lambda r: abs(r - prev))
        band = [r for r in rr if abs(r - cur) <= 10]
        trace[col] = (cur, min(band), max(band)); prev = cur
    for col in sorted(trace):
        x = xpx(col + left + M)
        c, lo_, hi_ = trace[col]
        v = lambda r: a * (r + top + M) + b
        rows.append((name, x, v(c), v(hi_), v(lo_)))

# resample on a regular grid in y/delta_U
grid = np.round(np.arange(0.05, 2.96, 0.05), 2)
with open(out / "fig12_13_dns.csv", "w") as fh:
    fh.write("# Stanley, Sarkar & Mellado 2002 JFM 450, figs 12-13: DNS lines (x/h 10.5 and 12.0 not separated); traced by make_profiles.py\n")
    fh.write("# quantity: uu, vv, ww = R^1/2/DeltaU_c (rms); uv = R_uv/DeltaU_c^2; y = y/delta_U (half-width); lo/hi = band of the two DNS lines\n")
    fh.write("quantity,y_over_dU,value,lo,hi\n")
    for name in PANELS:
        d = np.array([r[1:] for r in rows if r[0] == name])
        o = np.argsort(d[:, 0]); d = d[o]
        for g in grid:
            if d[0, 0] <= g <= d[-1, 0]:
                fh.write("%s,%.2f,%.4f,%.4f,%.4f\n" % (name, g, np.interp(g, d[:, 0], d[:, 1]), np.interp(g, d[:, 0], d[:, 2]), np.interp(g, d[:, 0], d[:, 3])))
print("wrote", out / "fig12_13_dns.csv")
