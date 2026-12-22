#!/usr/bin/env python3
"""Figures 1 and 2 of Spalart 1986 (NASA TM-88220, NTRS 19880004901, open; the PDF is not committed), read at 600 dpi.

Usage: digitize_jones_launder.py TM88220.pdf > digitized.csv
Crosses = Jones & Launder (1972); dots = Spalart's DNS.  `rel` is the cross against the dot at the same K, so scan tilt and
axis offset cancel.  `value` is an absolute reading against two references that sit inside the plot:
R_theta, the dots at K = 1.5e-6 and 2.5e-6, whose values (690, 415) are in the text; H, the dashed laminar line H = 2.07
(text p. 8) at the same x, with the axis ticks for the scale.
Where a cross overlaps its dot, each centre is placed from its free end and the size of the isolated symbol.
"""
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image
from scipy import ndimage

DOT, CROSS = 53.0, 51.0      # heights of isolated symbols, px
DECADE = 3406 - 1687         # px between the ticks 100 and 1000 of figure 1
UNIT = 3123 - 1243           # px between the ticks 1.1 and 2.1 of figure 2


def page(pdf, n):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-r", "600", "-f", str(n), "-l", str(n), "-gray", "-singlefile", pdf, d + "/p"], check=True)
        return np.array(Image.open(d + "/p.pgm")) < 128


def symbols(ink, x, y, w, h):
    """bounding boxes (page px) of symbol-sized blobs; solid = contains a dot"""
    a = ink[y:y + h, x:x + w]
    lab, _ = ndimage.label(a, np.ones((3, 3)))
    out = []
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        hh, ww = s[0].stop - s[0].start, s[1].stop - s[1].start
        if 35 <= ww <= 75 and 35 <= hh <= 95:
            out.append((x + (s[1].start + s[1].stop) / 2, y + s[0].start, y + s[0].stop, (lab[s] == i).mean() > 0.6))
    return sorted(out)


def dashed(ink, x):
    """y of the laminar line of figure 2 near x"""
    ys = [np.flatnonzero(ink[1220:1380, c]) for c in range(int(x) - 60, int(x) + 60)]
    return 1220 + float(np.median(np.concatenate([v for v in ys if v.size])))


def main(pdf):
    print("quantity,K,series,value,rel")
    s = symbols(page(pdf, 17), 1300, 1050, 2700, 2300)
    dots = [b for b in s if b[3]]
    y15, y25, y275 = dots[0][1] + DOT / 2, *[(b[1] + b[2]) / 2 for b in dots[1:]]
    c25 = min((b for b in s if not b[3]), key=lambda b: (abs(b[0] - dots[1][0]) > 5, b[1]))
    ref = np.mean([np.log10(690) + y15 / DECADE, np.log10(415) + y25 / DECADE])
    val = lambda y: 10 ** (ref - y / DECADE)
    c15 = dots[0][2] - CROSS / 2
    c25 = (c25[1] + c25[2]) / 2
    for K, y, c in (("1.5e-6", y15, c15), ("2.5e-6", y25, c25), ("2.75e-6", y275, None)):
        print(f"Re_theta,{K},Spalart1986,{val(y):.1f},")
        if c:
            print(f"Re_theta,{K},JonesLaunder1972,{val(c):.1f},{10 ** (-(c - y) / DECADE) - 1:+.4f}")
    ink = page(pdf, 18)
    dots = [b for b in symbols(ink, 1200, 1100, 2700, 1900) if b[3]]
    for K, b in zip(("1.5e-6", "2.5e-6", "2.75e-6"), dots):
        y = b[2] - DOT / 2
        val = lambda t: 2.07 - (t - dashed(ink, b[0])) / UNIT
        print(f"H,{K},Spalart1986,{val(y):.4f},")
        if b[2] - b[1] > 60:
            c = b[1] + CROSS / 2
            print(f"H,{K},JonesLaunder1972,{val(c):.4f},{val(c) / val(y) - 1:+.4f}")


if __name__ == "__main__":
    main(sys.argv[1])
