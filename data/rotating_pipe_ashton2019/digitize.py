"""Read the simulated shear stresses of a rotating pipe out of the vector figures of Ashton, Davis & Brehm (2019).

Run from the repository root:  python -I data/rotating_pipe_ashton2019/digitize.py
Needs poppler's pdftocairo and data/sources/AshtonDavisBrehm_2019_AIAA2966_rotating_pipe.pdf (not committed). Writes
shear.csv and prints the checks (committed as digitize.log).

Figures 3 (Re_b 19000, page 7) and 9 (Re_b 5300, page 9), left panel <u'v'>/U_b^2 and middle panel <u'w'>/U_b^2
against r/R; u axial, v radial, w azimuthal. The markers are drawn as paths, so their centres are read exactly.
"""
import hashlib
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PDF = HERE.parent / "sources" / "AshtonDavisBrehm_2019_AIAA2966_rotating_pipe.pdf"
NS = "{http://www.w3.org/2000/svg}"
# outline commands of the four marker shapes, as in the legends
SHAPES = {"MCCCCCCCCZM": "0", "MLML": "0.5", "MLLZM": "1", "MLLLZM": "3"}
# (Re_b, page): {quantity: (surface id, lowest y tick value, highest)}
PANELS = {(19000, 7): {"uv": ("source-11", 0.0, 0.004), "uw": ("source-14", -0.001, 0.004)},
          (5300, 9): {"uv": ("source-11", 0.0, 0.004), "uw": ("source-14", -0.002, 0.006)}}


def numbers(s):
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s)]


def panel(svg, surface, lo, hi):
    root = ET.parse(svg).getroot()
    node = next(e for e in root.iter() if e.get("id") == surface)
    series, xt, yt = {}, [], []
    for p in node.iter(NS + "path"):
        tr = p.get("transform")
        if not tr:
            continue
        M = numbers(tr)
        xy = np.array(numbers(p.get("d"))).reshape(-1, 2) @ np.array([[M[0], M[1]], [M[2], M[3]]]) + [M[4], M[5]]
        centre, size = (xy.max(0) + xy.min(0)) / 2, np.ptp(xy, axis=0)
        kind = "".join(re.findall("[MLCZ]", p.get("d")))
        if p.get("fill", "").startswith("rgb(0%, 0%, 0%)") and kind in SHAPES:
            series.setdefault(SHAPES[kind], []).append(centre)
        elif p.get("stroke-width") == "0.5" and size[0] < 0.01 and 0.5 < size[1] < 1.5:
            xt.append(centre[0])                                  # short vertical stroke: a tick on the r axis
        elif p.get("stroke-width") == "0.5" and size[1] < 0.01 and 0.5 < size[0] < 1.5:
            yt.append(centre[1])
    x0, x1, ybot, ytop = min(xt), max(xt), max(yt), min(yt)
    out = {}
    scaled = {N: np.array(pts) for N, pts in series.items()}
    scaled = {N: ((a[:, 0] - x0) / (x1 - x0), lo + (ybot - a[:, 1]) / (ybot - ytop) * (hi - lo))
              for N, a in scaled.items()}
    # each series has two legend markers at the same two abscissae in all series
    legend = scaled["0.5"][0][-2:]
    for N, (r, v) in scaled.items():
        keep = np.min(np.abs(r[:, None] - legend[None, :]), axis=1) > 5e-4
        order = np.argsort(r[keep])
        out[N] = (r[keep][order], v[keep][order], int((~keep).sum()), legend)
    ticks = (len(sorted(set(np.round(xt, 1)))), len(sorted(set(np.round(yt, 1)))))
    return out, ticks


def rome(re_tau0, N):
    f = HERE.parent / "rotating_pipe_dns" / ("stats_inn_Retau%d_N%s.dat" % (re_tau0, N))
    return np.array([[float(x) for x in ln.split()] for ln in f.read_text().split("\n") if ln and not ln.startswith("#")])


def main():
    print("source sha256", hashlib.sha256(PDF.read_bytes()).hexdigest())
    rows, data = [], {}
    with tempfile.TemporaryDirectory() as tmp:
        for (reb, page), panels in PANELS.items():
            svg = Path(tmp) / ("p%d.svg" % page)
            subprocess.run(["pdftocairo", "-f", str(page), "-l", str(page), "-svg", str(PDF), str(svg)], check=True)
            for q, (surface, lo, hi) in panels.items():
                series, ticks = panel(svg, surface, lo, hi)
                print("Re_b %-5d %s: ticks (r, value) %s; markers per N %s; removed as legend %s at r/R %s"
                      % (reb, q, ticks, {N: len(v[0]) for N, v in sorted(series.items())},
                         [v[2] for _, v in sorted(series.items())],
                         " ".join("%.3f" % x for x in series["0.5"][3])))
                for N, (r, v, _, _) in sorted(series.items()):
                    data[(reb, q, N)] = (r, v)
                    rows += ["%d,%s,%s,%.5f,%.7f" % (reb, q, N, a, b) for a, b in zip(r, v)]
    (HERE / "shear.csv").write_text("Re_b,quantity,N,r_R,value_over_Ub2\n" + "\n".join(rows) + "\n")

    print("\ncheck: N = 0 <u'w'> is zero by symmetry; largest |value|: "
          + ", ".join("Re_b %d %.1e" % (reb, np.abs(data[(reb, "uw", "0")][1]).max()) for reb in (5300, 19000)))
    print("check: <u'v'> against the Rome simulations (rotating_pipe_dns), at r/R 0.3, 0.5, 0.7: digitised / Rome")
    for reb, re_tau0 in ((5300, 180), (19000, 500)):
        for N in ("0", "0.5", "1"):
            # total stress <u_z u_r>+ - dU_z+/dr+ = r/R = 1 - y+/Re_tau gives the case's Re_tau
            a = rome(re_tau0, N)
            yp, rz = a[:, 0], a[:, 8]
            ret = float(np.median(a[20:-5, 0] / (1 - (a[20:-5, 8] - a[20:-5, 9]))))
            reb_rome = {180: 5300, 500: 17000}[re_tau0]
            r_over = 1 - yp / ret
            o = np.argsort(r_over)
            rome_uv = np.interp([0.3, 0.5, 0.7], r_over[o], rz[o]) * (2 * ret / reb_rome)**2
            mine = np.interp([0.3, 0.5, 0.7], *data[(reb, "uv", N)])
            print("  Re_b %5d (Rome %5d) N %-3s  Re_tau %.1f  %s"
                  % (reb, reb_rome, N, ret, " ".join("%.2f" % v for v in mine / rome_uv)))


if __name__ == "__main__":
    main()
