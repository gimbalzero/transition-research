"""Digitise intermittency profiles from the vector figures of Pope (2000) ch. 5 (public figure set).

Source PDF (not committed, data/sources/ is gitignored):
  https://pope.mae.cornell.edu/TurbulentFlows/popefigures/pdf/chapter5Figures.pdf
  saved as data/sources/Pope2000_ch5_figures.pdf
The curves are vector paths, so they are read exactly (no image digitising). Bezier segments are reduced to their
end points (the curves are drawn as short segments; the control points lie within 1% of the chord).

  python3 -I data/intermittency_free_shear/make_gamma.py data/sources/Pope2000_ch5_figures.pdf
writes gamma_ml_wf1970.csv (fig. 5.43) and gamma_pw_larue_libby.csv (fig. 5.40) next to this script.
"""
import re
import sys
import zlib
from pathlib import Path

NUM = re.compile(rb"-?\d+(?:\.\d+)?")


def streams(pdf):
    data = Path(pdf).read_bytes()
    for m in re.finditer(rb"stream\r?\n", data):
        e = data.find(b"endstream", m.end())
        try:
            yield zlib.decompress(data[m.end():e])
        except zlib.error:
            continue


def paths(stream):
    out, cur, st = [], [], []
    for t in stream.split():
        if NUM.fullmatch(t):
            st.append(float(t))
            continue
        if t == b"m":
            if cur:
                out.append(cur)
            cur = [tuple(st[-2:])]
        elif t in (b"l", b"c", b"y", b"v"):
            cur.append(tuple(st[-2:]))
        elif t in (b"S", b"s", b"f", b"F", b"B", b"b", b"n", b"f*"):
            if cur:
                out.append(cur)
            cur = []
        st = []
    return out


def rect(stream):
    m = re.search(rb"(-?[\d.]+) (-?[\d.]+) (-?[\d.]+) (-?[\d.]+) re", stream)
    return tuple(float(v) for v in m.groups()) if m else None


def find(pdf, tag):
    for s in streams(pdf):
        if tag in s:
            return s
    raise SystemExit(f"figure {tag!r} not found")


def main(pdf):
    here = Path(__file__).resolve().parent
    # ---- fig. 5.43: mixing layer, Wygnanski & Fiedler (1970). Curves: 0 <U>_N, 1 gamma, 2 <U>_T, 3 <U>.
    s = find(pdf, b"(5.43:)")
    P = [p for p in paths(s) if len(p) > 20]
    fx, fy, fw, fh = rect(s)
    xt = [2607.0, 3539.0, 4495.0]                         # tick marks xi = -1, 0, 1 (vertical tick paths)
    y05, y1 = 4674.0, fy + fh                             # tick 0.5 (horizontal tick path); frame top = 1.0

    def X(x):
        if x <= xt[1]:
            return (x - xt[1]) / (xt[1] - xt[0])
        return (x - xt[1]) / (xt[2] - xt[1])

    def Y(y):
        return 0.5 + 0.5 * (y - y05) / (y1 - y05)

    rows = ["curve,xi,value"]
    for name, p in zip(("U_N", "gamma", "U_T", "U"), P[:4]):
        for x, y in sorted(p):
            rows.append(f"{name},{X(x):.4f},{Y(y):.4f}")
    (here / "gamma_ml_wf1970.csv").write_text("\n".join(rows) + "\n")
    # ---- fig. 5.40: plane wake, LaRue & Libby (1974, 1976). Curves: first <phi> (dashed), second gamma.
    s = find(pdf, b"(5.40:)")
    P = [p for p in paths(s) if len(p) > 10]
    x0, x1, x2 = 1349.95, 3359.75, 5370.58               # axis origin and ticks y/y_phi = 1, 2
    yy0, yy1 = 1836.46, 5419.12                           # axis origin and tick 1.0
    rows = ["curve,y_over_yphi,value"]
    for name, p in zip(("phi", "gamma"), P[:2]):
        for x, y in sorted(p):
            rows.append(f"{name},{(x - x0) / ((x2 - x0) / 2):.4f},{(y - yy0) / (yy1 - yy0):.4f}")
    (here / "gamma_pw_larue_libby.csv").write_text("\n".join(rows) + "\n")
    print("wrote gamma_ml_wf1970.csv, gamma_pw_larue_libby.csv")


if __name__ == "__main__":
    main(sys.argv[1])
