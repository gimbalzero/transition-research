"""Read markers out of the vector figures 5-8 and 10-12 of Brethouwer (2005). Run from the repository root:
    python -I data/rotating_homogeneous_shear_brethouwer2005/digitize.py
Needs poppler (pdftocairo) and data/sources/Brethouwer_2005_JFM542_rotating_homogeneous_shear.pdf (not committed).
Writes shear.csv; prints checks (digitize.log). The paper's axes: 1 stream, 2 span, 3 gradient."""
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
PANELS = {11: [("b13", 0.1, 0.1), ("b11", 0.4, 0.2)],
          12: [("b22", 0.2, 0.1), ("b33", 0.2, 0.1)],
          14: [("rapid11", 0.05, 0.05), ("slow11", 0.05, 0.05), ("rapid33", 0.2, 0.1), ("slow33", 0.12, 0.04)],
          15: [("rapid13", 0.4, 0.2), ("slow13", 0.16, 0.04)]}


def num(s):
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s)]


def paths(page):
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
        yield "".join(re.findall("[MLCZ]", p.get("d"))), p.get("fill", ""), xy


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
            if not (2 < s[0] < 4.5 and 2 < s[1] < 4.5 and fill.startswith("rgb") and x0 - 3 < c[0] < x1 + 3 and y0 - 3 < c[1] < y1 + 3):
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
        for (name, top, step), (b, ty, tx, marks) in zip(names, panels):
            wide = sorted({round(t, 1) for t, w in ty if 2.5 < w < 5})   # labelled ticks are twice as long
            tall = sorted({round(t, 1) for t, w in tx if 2.5 < w < 5})
            dy, dx = (wide[-1] - wide[0]) / (len(wide) - 1), (tall[-1] - tall[0]) / (len(tall) - 1)
            assert np.ptp(np.diff(wide)) < 0.25 and np.ptp(np.diff(tall)) < 0.25, name
            for (R, series), pts in marks.items():
                for x, y in pts:
                    St = 2 * (x - tall[0]) / dx
                    rows.append((name, R, series, round(St), top - step * (y - wide[0]) / dy, abs(St - round(St))))
    return rows


if __name__ == "__main__":
    rows = read()
    print(f"{len(rows)} markers; largest distance of an abscissa from a whole St: {max(r[5] for r in rows):.3f}")
    rows = sorted({(n, R, s, St, round(v, 4)) for n, R, s, St, v, _ in rows})
    (HERE / "shear.csv").write_text("quantity,R,series,St,value\n" + "".join("%s,%g,%s,%d,%.4f\n" % r for r in rows))
    T = {(n, R, s, St): v for n, R, s, St, v in rows}
    zero = [abs(v) for (n, R, s, St), v in T.items() if St == 0 and n != "rapid13"]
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
