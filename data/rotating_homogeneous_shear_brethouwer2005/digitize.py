"""Read markers out of the vector figures 5-8 and 10-12 of Brethouwer (2005). Run from the repository root:
    python -I data/rotating_homogeneous_shear_brethouwer2005/digitize.py
Needs poppler (pdftocairo) and data/sources/Brethouwer_2005_JFM542_rotating_homogeneous_shear.pdf (not committed).
Writes shear.csv and energy.csv; prints checks (digitize.log). The paper's axes: 1 stream, 2 span, 3 gradient."""
import collections
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PDF = HERE.parent / "sources/Brethouwer_2005_JFM542_rotating_homogeneous_shear.pdf"
NS = "{http://www.w3.org/2000/svg}"
# page: panels top to bottom, left to right: name, value at the uppermost labelled tick, step between labelled ticks
PANELS = {10: [("K", 10.0, 2.0), None], 11: [("b13", 0.1, 0.1), ("b11", 0.4, 0.2)],
          12: [("b22", 0.2, 0.1), ("b33", 0.2, 0.1)],
          14: [("rapid11", 0.05, 0.05), ("slow11", 0.05, 0.05), ("rapid33", 0.2, 0.1), ("slow33", 0.12, 0.04)],
          15: [("rapid13", 0.4, 0.2), ("slow13", 0.16, 0.04)]}


def num(s):
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s)]


def lines(page):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftocairo", "-svg", "-f", str(page), "-l", str(page), str(PDF), d + "/p.svg"], check=True, capture_output=True)
        root = ET.parse(d + "/p.svg").getroot()
    par = {c: p for p in root.iter() for c in p}
    for p in root.iter(NS + "path"):
        q = par.get(p)
        if q is not None and (q.tag.endswith("clipPath") or (q.get("id") or "").startswith("glyph")):
            continue
        v = num(p.get("d"))
        if len(v) < 4:
            continue
        A, e = np.eye(3), p
        while e is not None:
            t = e.get("transform") or ""
            if t.startswith("matrix"):
                m = num(t)
                A = np.array([[m[0], m[2], m[4]], [m[1], m[3], m[5]], [0, 0, 1]]) @ A
            e = par.get(e)
        xy = np.array(v[:len(v) // 2 * 2]).reshape(-1, 2) @ A[:2, :2].T + A[:2, 2]
        yield "".join(re.findall("[MLCZ]", p.get("d"))), p.get("fill", ""), xy, p.get("stroke-dasharray") or ""


def paths(page):
    return (x[:3] for x in lines(page))


def page_panels(page):
    """Boxes, tick positions and markers of a page."""
    P = list(paths(page))
    boxes = []
    for kind, fill, xy in P:
        s = np.ptp(xy, axis=0)
        if s[0] > 100 and s[1] > 60 and kind.count("ML") > 20 and "MLMLMLML" in kind:
            boxes.append((xy.min(0), xy.max(0)))
    boxes = sorted({tuple(np.round(np.r_[a, b], 1)) for a, b in boxes}, key=lambda t: (round(t[1] / 30), t[0]))
    out = []
    for b in boxes:
        x0, y0, x1, y1 = b
        ty, tx = [], []
        for kind, fill, xy in P:
            if "MLMLMLML" in kind:
                steps = kind.replace("Z", "")                  # one letter per point; a tick is M followed by one L
                for i in range(len(steps) - 1):
                    if steps[i:i + 2] != "ML" or steps[i + 2:i + 3] == "L":
                        continue
                    a, c = xy[i], xy[i + 1]
                    if min(abs(a[0] - x0), abs(c[0] - x0)) < 0.3 and abs(a[1] - c[1]) < 0.05 and y0 - 1 < a[1] < y1 + 1:
                        ty.append((round(a[1], 2), round(abs(a[0] - c[0]), 1)))
                    if min(abs(a[1] - y1), abs(c[1] - y1)) < 0.3 and abs(a[0] - c[0]) < 0.05 and x0 - 1 < a[0] < x1 + 1:
                        tx.append((round(a[0], 2), round(abs(a[1] - c[1]), 1)))
        marks = collections.defaultdict(list)
        for kind, fill, xy in P:
            s, c = np.ptp(xy, axis=0), (xy.max(0) + xy.min(0)) / 2
            if not (2 < s[0] < 4.8 and 2 < s[1] < 4.8 and fill.startswith("rgb") and x0 - 3 < c[0] < x1 + 3 and y0 - 3 < c[1] < y1 + 3):
                continue
            series = "B" if fill.startswith("rgb(100") else "A" if fill.startswith("rgb(86") else None
            if series is None:
                continue
            u = np.unique(np.round(xy, 1), axis=0)
            if "C" in kind:
                R = -0.5
            elif len(u) == 3:
                top = u[np.abs(u[:, 1] - u[:, 1].min()) < 0.4]
                R = -1.0 if len(top) == 1 else 0.5            # one point on top: triangle up
                c = xy[:3].mean(0)                            # a triangle is drawn about its centroid, not the middle of its box
            else:
                left = u[np.abs(u[:, 0] - u[:, 0].min()) < 0.4]
                R = 0.0 if len(left) > 1 else -1.5            # two points at the left: square
            marks[R, series].append(tuple(c))
        out.append((b, sorted(set(ty)), sorted(set(tx)), marks))
    return out


def read():
    rows = []
    for page, names in PANELS.items():
        panels = page_panels(page)
        assert len(panels) == len(names), (page, len(panels))
        for spec, (b, ty, tx, marks) in zip(names, panels):
            if spec is None:
                continue
            name, top, step = spec
            wide = sorted({round(t, 1) for t, w in ty if 2.5 < w < 5})   # labelled ticks are twice as long
            tall = sorted({round(t, 1) for t, w in tx if 2.5 < w < 5})
            dy, dx = (wide[-1] - wide[0]) / (len(wide) - 1), (tall[-1] - tall[0]) / (len(tall) - 1)
            assert np.ptp(np.diff(wide)) < 0.25 and np.ptp(np.diff(tall)) < 0.25, name
            for (R, series), pts in marks.items():
                for x, y in pts:
                    St = 2 * (x - tall[0]) / dx
                    rows.append((name, R, series, round(St), top - step * (y - wide[0]) / dy, abs(St - round(St))))
    return rows


def curves(page, box, last, y0, y1, v0, v1):
    """Continuous lines of one panel: {dash pattern: (St, value)}. St runs from the left edge of `box` to `last` at the 14 tick; the
    value is v0 at height y0 and v1 at y1."""
    out = {}
    for kind, _, pts, dash in lines(page):
        kind = kind.replace("Z", "")
        if len(kind) != len(pts):                              # curves with control points are not plotted lines
            continue
        cut = [i for i, c in enumerate(kind) if c == "M"] + [len(pts)]
        for i, j in zip(cut, cut[1:]):                         # one path may hold the frame, its ticks and a line
            xy = pts[i:j]
            if len(xy) > 25 and abs(xy[0, 0] - box[0]) < 0.4 and box[1] - 5 < xy[:, 1].min() and xy[:, 1].max() < box[3]:
                out.setdefault(dash, (14 * (xy[:, 0] - box[0]) / (last - box[0]), v0 + (y0 - xy[:, 1]) / (y0 - y1) * (v1 - v0)))
    return out


def energy(T):
    """energy.csv: k over its start value and S k/eps (18 at the start, from the text).
    R = 0 and -1, series B: k and eps are both read from the lines of figure 13. Every other run has no published eps; there S k/eps
    comes from the energy balance, in which rotation does no work: d(ln k)/d(St) = -2 b13 - eps/(S k). With points only every 2 in St
    this gives a range, not a value: the lowest and highest of four fits (two interpolations of k and b13; eps/(S k) linear or quadratic in St)."""
    from scipy.interpolate import CubicSpline, PchipInterpolator
    k13 = curves(16, (93.2, 60.6, 249.1, 169.7), 243.69, 169.73, 74.83, 0, 10)
    e13 = curves(16, (279.0, 60.6, 434.9, 169.7), 429.49, 169.73, 67.02, 0, 16)
    line = {0.0: (k13[""], e13[""]), -1.0: (k13["0.577 1.746"], e13["0.234 0.702"])}
    out = []
    for R in (0.0, -0.5, -1.0, -1.5, 0.5):
        for s in "AB":
            St = np.array(sorted(t for (n, r, q, t) in T if n == "K" and r == R and q == s), float)
            k, b = (np.array([T[n, R, s, int(t)] for t in St]) for n in ("K", "b13"))
            fits = []
            for kind in (CubicSpline, PchipInterpolator):
                for deg in (1, 2):
                    M, y = [], []
                    for i, (t0, t1) in enumerate(zip(St, St[1:])):
                        t = np.linspace(t0, t1, 201)
                        M.append([(t1**(n + 1) - t0**(n + 1)) / (n + 1) for n in range(1, deg + 1)])
                        y.append(np.trapezoid(-2 * kind(St, b)(t), t) - np.log(k[i + 1] / k[i]) - (t1 - t0) / 18)
                    c = np.linalg.lstsq(np.array(M), np.array(y), rcond=None)[0]
                    fits.append(1 / (1 / 18 + sum(c[n - 1] * St**n for n in range(1, deg + 1))))
            lo, hi = np.min(fits, 0), np.max(fits, 0)
            for i, t in enumerate(St):
                if t and (R, s) in ((0.0, "B"), (-1.0, "B")):
                    kk, ee = (np.interp(t, *c) for c in line[R])
                    v = 18 * kk / ee
                    print(f"R {R:+.1f} St {t:2.0f}: k marker {k[i]:.2f}, line {kk:.2f}; S k/eps from figure 13 {v:.1f}; the balance would give {lo[i]:.1f} to {hi[i]:.1f}")
                    out.append((R, s, t, kk, v, v, "figure 13"))
                elif t:
                    out.append((R, s, t, k[i], lo[i], hi[i], "balance"))
    (HERE / "energy.csv").write_text("R,series,St,k_over_k0,Sk_over_eps_low,Sk_over_eps_high,source\n" + "".join("%g,%s,%d,%.3f,%.1f,%.1f,%s\n" % r for r in out))


if __name__ == "__main__":
    rows = read()
    print(f"{len(rows)} markers; largest distance of an abscissa from a whole St: {max(r[5] for r in rows):.3f}")
    rows = sorted({(n, R, s, St, round(v, 4)) for n, R, s, St, v, _ in rows})
    (HERE / "shear.csv").write_text("quantity,R,series,St,value\n" + "".join("%s,%g,%s,%d,%.4f\n" % r for r in rows))
    T = {(n, R, s, St): v for n, R, s, St, v in rows}
    energy(T)
    zero = [abs(v) for (n, R, s, St), v in T.items() if St == 0 and n not in ("rapid13", "K")]
    print(f"values at St 0 that must be zero: largest {max(zero):.4f}")
    print(f"rapid13 at St 0 (exact 0.4 for isotropic turbulence): " + ", ".join(sorted({f"{v:.3f}" for (n, R, s, St), v in T.items() if St == 0 and n == 'rapid13'})))
    tr = [abs(T["b11", R, s, St] + T["b22", R, s, St] + T["b33", R, s, St]) for (n, R, s, St) in T
          if n == "b11" and ("b22", R, s, St) in T and ("b33", R, s, St) in T]
    print(f"b11 + b22 + b33 (exact 0), {len(tr)} points: largest {max(tr):.4f}")
    count = {}
    for n, R, s, St, v in rows:
        count.setdefault((n, R), []).append(f"{s}{St}")
    for n in ("b11", "b13", "b33", "slow11", "slow13", "slow33"):
        print(n, {R: len(v) for (m, R), v in sorted(count.items()) if m == n})
