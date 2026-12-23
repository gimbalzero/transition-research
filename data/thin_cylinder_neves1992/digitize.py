"""Turbulent shear stress on a thin cylinder, read from figure 3.6 of Neves, Moin & Moser (Stanford report TF-54), and what follows from the exact stress.
Needs data/sources/neves/f36-060.png (page 60 of the report at 400 dpi: pdftoppm -f 60 -l 60 -r 400 -gray -png); the PDF is not committed.
   python data/thin_cylinder_neves1992/digitize.py        writes neves_fig3_6.csv and prints the table of README.md"""
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
im = np.array(Image.open(ROOT / "data/sources/neves/f36-060.png").convert("L")) < 128
H, W = im.shape
# the frame: longest dark runs
rows, cols = im.sum(1), im.sum(0)
r = np.where(rows > 0.45 * W)[0]
top, bottom = [int(np.mean(g)) for g in np.split(r, np.where(np.diff(r) > 5)[0] + 1)][:2]
sub = im[top:bottom]
c = np.where(sub.sum(0) > 0.9 * (bottom - top))[0]
left, right = [int(np.mean(g)) for g in np.split(c, np.where(np.diff(c) > 5)[0] + 1)][:2]
X = lambda y: left + (right - left) * y / 80  # noqa: E731
V = lambda p: (bottom - p) / (bottom - top)  # noqa: E731
print(f"frame: left {left}, right {right}, top {top}, bottom {bottom}; one pixel = {80 / (right - left):.3f} in y+, {1 / (bottom - top):.4f} in stress")


def curves(y):
    """heights of the dark strokes in the columns near y+, frame left out; collected over a small window because two curves are dashed"""
    out = []
    for x in range(int(X(y)) - 9, int(X(y)) + 10):
        d = np.where(im[top + 12:bottom - 12, x])[0] + top + 12
        for g in np.split(d, np.where(np.diff(d) > 3)[0] + 1):
            if 2 < len(g) < 60:
                out.append((x, V(g.mean())))
    return out


CASES = {"channel": (180.0, None), "a43": (214.0, 214 / 5), "a21": (239.0, 239 / 11)}
GUESS = {10: (.31, .27, .21), 15: (.53, .42, .325), 20: (.645, .475, .352), 25: (.69, .48, .348), 30: (.708, .47, .335), 40: (.70, .425, .29)}
flat = np.loadtxt(ROOT / "data/wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
flatS = lambda y: np.interp(y, flat[:, 1], flat[:, 3])  # noqa: E731
L = lambda t, u: np.sqrt(u) / (t - u)  # noqa: E731
lines, table = [], []
for y, guess in GUESS.items():
    pts = curves(y)
    for (name, (d, a)), g in zip(CASES.items(), guess):
        near = [(x, v) for x, v in pts if abs(v - g) < 0.045]
        if len(near) < 4:
            print("too few points", y, name)
            continue
        x, v = np.array(near).T
        fit = np.polyfit(x - X(y), v, 1)
        res = np.std(v - np.polyval(fit, x - X(y)))
        uv = fit[1]
        tau = 1 - y / d if a is None else a / (a + y) * ((a + d) ** 2 - (a + y) ** 2) / ((a + d) ** 2 - a**2)
        err = 0.006                                   # stroke width and page: about 2 pixels; and 0.3 in y+ through the slope
        err = float(np.hypot(err, 0.3 * abs(fit[0]) * (right - left) / 80))
        s0 = flatS(y)
        l0 = L(1 - y / 5185.9, 1 - y / 5185.9 - s0)
        G, Glo, Ghi = (np.log(L(tau, uv + e) / l0) for e in (0, -err, err))
        lines.append(f"{name},{y},{uv:.4f},{err:.4f},{tau:.4f}")
        table.append((name, y, tau, uv, tau - uv, np.log((tau - uv) / s0), G, Glo, Ghi, res))
(HERE / "neves_fig3_6.csv").write_text("case,yplus,minus_uv_plus,reading_error,total_stress_plus_exact\n" + "\n".join(lines) + "\n")
# Check inside the figure: its plane channel against Lee & Moser at Re_tau 182 (exact balance).  The curve lies low; the same factor is tried on the cylinders.
lm = np.loadtxt(ROOT / "data/channel_dns_lm2015/LM_Channel_0180_mean_prof.txt", comments="%")
known = {y: 1 - y / 182.088 - np.interp(y, lm[:, 1], lm[:, 3]) for y in GUESS}
read = {y: uv for name, y, _, uv, *_ in table if name == "channel"}
# version 1 as a control: its length on the exact stress of the cylinder, against its own at constant stress
def v1(y, tau, ratio):
    """kappa y tau^p (r/r_w)^q (1 - exp(-y sqrt(tau)/A)) over kappa y (1 - exp(-y/A)), in ln: stress and radius factors, damping"""
    return 0.639 * np.log(tau) + 0.352 * np.log(ratio), np.log((1 - np.exp(-y * np.sqrt(tau) / 25.2)) / (1 - np.exp(-y / 25.2)))
print("ln of the length over the flat wall's (channel Re_tau 5186) at equal y+; 'corrected': the figure's own channel brought to Lee & Moser at 182")
print("case      y+   -uv    S+    as read (reading error)       corrected   | version 1: stress and radius, damping, together")
for name, y, tau, uv, S, gs, G, lo, hi, res in sorted(table, key=lambda q: (list(CASES).index(q[0]), q[1])):
    f = known[y] / read[y]
    l0 = L(1 - y / 5185.9, 1 - y / 5185.9 - flatS(y))
    a = CASES[name][1]
    one, two = v1(y, tau, 1.0 if a is None else 1 + y / a)
    print(f"{name:8s} {y:3d}   {uv:.3f}  {S:.3f}   {G:+.2f} ({lo:+.2f} to {hi:+.2f})        {np.log(L(tau, uv * f) / l0):+.2f}       | {one:+.2f}  {two:+.2f}  {one + two:+.2f}")
