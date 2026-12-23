"""Second, separate reading of Neves, Moin & Moser (report TF-54): figure 3.6 (turbulent shear stress) and figure 3.1 (mean velocity).  Felix.
Other method than digitize.py: page tilt taken out from the four corners of the frame, each curve followed as one smooth line from rough points read by eye.
Needs data/sources/neves/f36-060.png and f31-053.png (pdftoppm -f 60 -l 60 -r 400 -gray -png, and the same for page 53); not committed.
   python data/thin_cylinder_neves1992/second_reading.py      writes second_reading.csv and prints second_reading.log"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / "data/sources/neves"


def lines_of(im, box):
    """straight lines through the four sides of the frame, from the stroke centres near rough positions (left, right, top, bottom)"""
    l, r, t, b = box
    def side(fixed, lo, hi, vertical):
        a, c = [], []
        for s in np.arange(lo, hi, 7):
            strip = im[s, fixed - 14:fixed + 15] if vertical else im[fixed - 14:fixed + 15, s]
            d = np.where(strip)[0]
            if 3 <= len(d) <= 16 and d[-1] - d[0] < 18:
                a.append(s), c.append(fixed - 14 + d.mean())
        a, c = np.array(a, float), np.array(c)
        for _ in range(4):
            f = np.polyfit(a, c, 1)
            k = abs(c - np.polyval(f, a)) < 2.5
            a, c = a[k], c[k]
        return f, np.std(c - np.polyval(f, a)), len(a)
    return side(l, t + 60, b - 60, True), side(r, t + 60, b - 60, True), side(t, l + 60, r - 60, False), side(b, l + 60, r - 60, False)


def register(im, box):
    L, R, T, B = lines_of(im, box)
    def unit(px, py):
        x0, x1 = np.polyval(L[0], py), np.polyval(R[0], py)
        y0, y1 = np.polyval(B[0], px), np.polyval(T[0], px)
        return (px - x0) / (x1 - x0), (y0 - py) / (y0 - y1)
    tilt = [np.degrees(np.arctan(q[0][0])) for q in (L, R, T, B)]
    return unit, tilt


def follow(im, box, unit, rough, tol, knots):
    """stroke centres near the rough line, then a smooth line through them, twice; returns it with the scatter"""
    l, r, t, b = box
    px, py = [], []
    for x in range(l + 8, r - 8):
        d = np.where(im[t + 12:b - 12, x])[0] + t + 12
        if len(d):
            for g in np.split(d, np.where(np.diff(d) > 2)[0] + 1):
                if 3 <= len(g) <= 40:
                    px.append(x), py.append(g.mean())
    u, v = unit(np.array(px, float), np.array(py))
    line = PchipInterpolator(*np.array(rough).T)
    lo, hi = rough[0][0], rough[-1][0]
    for w in (tol, tol / 2, tol / 3):
        k = (u >= lo) & (u <= hi) & (abs(v - line(np.clip(u, lo, hi))) < w)
        fit = np.polynomial.Chebyshev.fit(u[k], v[k], knots, domain=[lo, hi])
        line = fit
    return line, float(np.std(v[k] - line(u[k]))), int(k.sum())


CASES = ("channel", "a43", "a21")
EYE36 = {"channel": [(5, .085), (8, .22), (10, .32), (12, .42), (15, .535), (20, .643), (25, .692), (30, .706), (40, .694), (50, .658), (60, .612), (70, .563), (80, .512)],
         "a43": [(5, .075), (8, .19), (10, .28), (12, .345), (15, .415), (20, .468), (25, .479), (30, .47), (40, .427), (50, .378), (60, .333), (70, .295), (80, .263)],
         "a21": [(5, .06), (8, .145), (10, .21), (12, .262), (15, .315), (20, .346), (25, .345), (30, .331), (40, .288), (50, .247), (60, .212), (70, .184), (80, .162)]}
EYE31 = {"channel": [(703, 632), (750, 600), (780, 579), (850, 539), (880, 524), (950, 497), (985, 488), (1060, 464), (1165, 431), (1200, 421), (1240, 416)],
         "a43": [(703, 640), (780, 597), (850, 564), (900, 546), (960, 526), (1080, 502), (1165, 484), (1275, 468)],
         "a21": [(703, 654), (780, 614), (850, 585), (900, 570), (960, 555), (1080, 534), (1165, 522), (1290, 508)]}
out = ["figure,case,yplus,value"]
im = np.array(Image.open(SRC / "f36-060.png").convert("L")) < 128
box = (910, 2753, 485, 1594)
unit, tilt = register(im, box)
print("figure 3.6, tilt of left, right, top, bottom in degrees:", " ".join(f"{q:+.2f}" for q in tilt))
for name in CASES:
    line, sc, n = follow(im, box, unit, [(y / 80, v) for y, v in EYE36[name]], 0.03, 11)
    print(f"  {name:8s} {n} strokes, scatter {sc:.4f}")
    out += [f"3.6,{name},{y},{line(y / 80):.4f}" for y in (7, 8, 10, 12, 15, 20, 25, 30, 35, 40, 50, 60, 70, 79)]
im = np.array(Image.open(SRC / "f31-053.png").convert("L")) < 128
s = 2500 / 1500                                              # the eye points are pixels of a crop from (600, 300)
box = tuple(int(q) for q in (600 + 278 * s, 600 + 1391 * s, 300 + 149 * s, 300 + 820 * s))
unit, tilt = register(im, box)
print("figure 3.1, tilt:", " ".join(f"{q:+.2f}" for q in tilt))
# horizontal scale: decade marks, read off the axis (1 at the left side of the frame; 10 and 100 by their ticks)
sub = im[int(300 + 824 * s):int(300 + 829 * s)]
dark = np.where(sub.mean(0) > 0.6)[0]
ticks = [g.mean() for g in np.split(dark, np.where(np.diff(dark) > 3)[0] + 1)]
u10, u100 = (unit(np.array([min(ticks, key=lambda q: abs(q - (600 + c * s)))]), np.array([300 + 820. * s]))[0][0] for c in (703, 1132))
print(f"  marks at 10 and 100: {u10:.4f} and {u100:.4f} of the width; if the frame starts at 1: {u100 / 2:.4f} expected for 10")
Y = lambda u: 10 ** (1 + (u - u10) / (u100 - u10))  # noqa: E731
Uof = lambda y: u10 + (np.log10(y) - 1) * (u100 - u10)  # noqa: E731
for name in CASES:
    eye = [tuple(float(q[0]) for q in unit(np.array([600 + x * s]), np.array([300 + y * s]))) for x, y in EYE31[name]]
    line, sc, n = follow(im, box, unit, eye, 0.012, 7)
    print(f"  {name:8s} {n} strokes, scatter {30 * sc:.3f} in U+; last point y+ {Y(eye[-1][0]):.0f}")
    slope = line.deriv()
    out += [f"3.1 shear,{name},{y},{30 * slope(Uof(y)) * (u100 - u10) / np.log(10) / y:.4f}" for y in (15, 20, 25, 30, 40, 50)]
    out += [f"3.1,{name},{y},{30 * line(Uof(y)):.3f}" for y in (11, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100, 150)]
(HERE / "second_reading.csv").write_text("\n".join(out) + "\n")
