"""Meshes for the v8 wall rows in SU2 (reports/turbmom_ops/v8/plan.md, section 3), numpy only, SU2 native format.

    python tools/su2_mesh_wall.py slab   --kind channel|open|couette|kkh --re RE --grid G1|G2 --dim 2|3 --out FILE
    python tools/su2_mesh_wall.py pipe   --re RE --grid G1|G2 --out FILE
    python tools/su2_mesh_wall.py plate  --grid G1|G2 --dim 2|3 --out FILE

Wall-normal spacing (plan section 3, "Grids"): geometric from the wall with first cell y1+ = 0.5 (G1) and N cells from
the wall to the centre / free surface / axis; G2 is nested in G1 (every G1 cell split in two at its geometric
midpoint: ratio sqrt(r), first cell y1 / (1 + sqrt(r)), so y1+ is about 0.25).  N = 64 (G1) for Re_tau <= 2000,
96 above; G2 doubles it.  Lengths: h = 1 (half-height, depth, radius); u_tau = 1 by the forcing, so y+ = y Re_tau.
Slab: 4 cells in x over L = 0.1; 3-D: 4 cells in z over W = 0.1.  Markers: lower, upper, inlet (x = 0), outlet
(x = L), and in 3-D front (z = 0), back (z = W).  Two-wall slabs (channel, couette, kkh) are mirrored about y = h;
'open' has its free surface at y = h.  KKH uses the in-house domain y in [0, 2] with Re = U_w h / nu and its own
wall units sqrt(tau_fixed) Re (the y1+ of the fixed wall is set with Re_tau = the row's DNS fixed-wall Re_tau).
Pipe: a 5 degree wedge (one cell in azimuth) of radius 1 about the x axis, prisms on the axis, hexahedra elsewhere;
markers wall, inlet, outlet, side0 (theta = 0), side1 (theta = 5 deg).
Plate (ZPG boundary layer; units nu = 1, U_e = 1): x in [0, LX = 3e6] from the Re_theta 677 inflow plane, y in [0, HY]
(HY = the in-house bl.make_grid height 2e5); first cell y1 = 10 (y1+ about 0.5 at the inlet), x geometric from
dx1 = 1500 at the inlet; G1 192 x 96 cells, G2 nested 384 x 192; markers wall, inlet, outlet, farfield (top), and
in 3-D front, back (4 cells over W = 8000).
"""
import argparse
import math
import sys

import numpy as np

L_SLAB, W_SLAB, NX_SLAB, NZ = 1.0, 1.0, 4, 4
LX, HY, DX1, Y1_PLATE, W_PLATE = 3.0e6, 2.0e5, 1500.0, 10.0, 8000.0
WEDGE_DEG = 5.0


def geometric(first, n, total):
    """n cells from 0 to total, first cell `first`, constant ratio; returns n+1 nodes."""
    if abs(first * n - total) < 1e-12 * total:
        return np.linspace(0.0, total, n + 1)
    f = lambda r: first * (r ** n - 1.0) / (r - 1.0) - total
    lo, hi = (1.0 + 1e-12, 2.0) if first * n < total else (1e-6, 1.0 - 1e-12)
    for _ in range(200):                                   # bisection (monotone in r)
        mid = 0.5 * (lo + hi)
        if f(mid) > 0:                                     # f increases with r on both branches
            hi = mid
        else:
            lo = mid
    r = 0.5 * (lo + hi)
    y = np.concatenate([[0.0], first * np.cumsum(r ** np.arange(n))])
    y *= total / y[-1]                                     # remove the bisection's last-digit residue
    return y


def refine(y):
    """Split every cell at its geometric midpoint (the nested G2 of a geometric G1)."""
    # geometric midpoint of a geometric sequence: cell k of ratio r splits in ratio 1 : sqrt(r)
    d = np.diff(y)
    r = np.ones_like(d)
    r[1:] = d[1:] / d[:-1]
    r[0] = r[1] if len(r) > 1 else 1.0
    s = np.sqrt(r)
    mids = y[:-1] + d / (1.0 + s)
    z = np.empty(2 * len(y) - 1)
    z[0::2] = y
    z[1::2] = mids
    return z


def wall_half(re_tau, grid, ncells=None):
    """Nodes from the wall (0) to the centre (1), first cell y1+ = 0.5 (G1), nested G2."""
    n = ncells or (64 if re_tau <= 2000 else 96)
    y = geometric(0.5 / re_tau, n, 1.0)
    return y if grid == "G1" else refine(y)


def write(path, ndim, points, elems, markers):
    """points (N, ndim); elems list of (vtk_type, nodes); markers {tag: list of (vtk_type, nodes)}."""
    with open(path, "w") as f:
        f.write(f"NDIME= {ndim}\nNELEM= {len(elems)}\n")
        for k, (t, nd) in enumerate(elems):
            f.write(f"{t} {' '.join(map(str, nd))} {k}\n")
        f.write(f"NPOIN= {len(points)}\n")
        for k, p in enumerate(points):
            f.write(" ".join(f"{c:.17g}" for c in p) + f" {k}\n")
        f.write(f"NMARK= {len(markers)}\n")
        for tag, el in markers.items():
            f.write(f"MARKER_TAG= {tag}\nMARKER_ELEMS= {len(el)}\n")
            for t, nd in el:
                f.write(f"{t} {' '.join(map(str, nd))}\n")


def structured(x, y, z, tags):
    """Structured 2-D (z is None) or 3-D box mesh; tags maps face names (ilo, ihi, jlo, jhi, klo, khi) to markers."""
    ni, nj = len(x), len(y)
    if z is None:
        pid = lambda i, j: j * ni + i
        pts = np.array([(x[i], y[j]) for j in range(nj) for i in range(ni)])
        el = [(9, (pid(i, j), pid(i + 1, j), pid(i + 1, j + 1), pid(i, j + 1))) for j in range(nj - 1) for i in range(ni - 1)]
        faces = {"ilo": [(3, (pid(0, j + 1), pid(0, j))) for j in range(nj - 1)],
                 "ihi": [(3, (pid(ni - 1, j), pid(ni - 1, j + 1))) for j in range(nj - 1)],
                 "jlo": [(3, (pid(i, 0), pid(i + 1, 0))) for i in range(ni - 1)],
                 "jhi": [(3, (pid(i + 1, nj - 1), pid(i, nj - 1))) for i in range(ni - 1)]}
        return 2, pts, el, {tags[k]: v for k, v in faces.items() if k in tags}
    nk = len(z)
    pid = lambda i, j, k: (k * nj + j) * ni + i
    pts = np.array([(x[i], y[j], z[k]) for k in range(nk) for j in range(nj) for i in range(ni)])
    el = [(12, (pid(i, j, k), pid(i + 1, j, k), pid(i + 1, j + 1, k), pid(i, j + 1, k),
                pid(i, j, k + 1), pid(i + 1, j, k + 1), pid(i + 1, j + 1, k + 1), pid(i, j + 1, k + 1)))
          for k in range(nk - 1) for j in range(nj - 1) for i in range(ni - 1)]
    q = lambda a, b, c, d: (9, (a, b, c, d))
    faces = {
        "ilo": [q(pid(0, j, k), pid(0, j, k + 1), pid(0, j + 1, k + 1), pid(0, j + 1, k)) for k in range(nk - 1) for j in range(nj - 1)],
        "ihi": [q(pid(ni - 1, j, k), pid(ni - 1, j + 1, k), pid(ni - 1, j + 1, k + 1), pid(ni - 1, j, k + 1)) for k in range(nk - 1) for j in range(nj - 1)],
        "jlo": [q(pid(i, 0, k), pid(i + 1, 0, k), pid(i + 1, 0, k + 1), pid(i, 0, k + 1)) for k in range(nk - 1) for i in range(ni - 1)],
        "jhi": [q(pid(i, nj - 1, k), pid(i, nj - 1, k + 1), pid(i + 1, nj - 1, k + 1), pid(i + 1, nj - 1, k)) for k in range(nk - 1) for i in range(ni - 1)],
        "klo": [q(pid(i, j, 0), pid(i, j + 1, 0), pid(i + 1, j + 1, 0), pid(i + 1, j, 0)) for j in range(nj - 1) for i in range(ni - 1)],
        "khi": [q(pid(i, j, nk - 1), pid(i + 1, j, nk - 1), pid(i + 1, j + 1, nk - 1), pid(i, j + 1, nk - 1)) for j in range(nj - 1) for i in range(ni - 1)],
    }
    return 3, pts, el, {tags[k]: v for k, v in faces.items() if k in tags}


def slab_y(kind, re, grid):
    h = wall_half(re, grid)
    if kind == "open":
        return h
    return np.concatenate([h, 2.0 - h[-2::-1]])           # mirrored about y = 1


def slab(kind, re, grid, dim, out):
    y = slab_y(kind, re, grid)
    x = np.linspace(0.0, L_SLAB, NX_SLAB + 1)
    z = np.linspace(0.0, W_SLAB, NZ + 1) if dim == 3 else None
    tags = dict(ilo="inlet", ihi="outlet", jlo="lower", jhi="upper", klo="front", khi="back")
    nd, pts, el, mk = structured(x, y, z, tags)
    write(out, nd, pts, el, mk)
    return dict(nodes=len(pts), cells=len(el), ny=len(y) - 1, y1=float(y[1]))


def pipe(re, grid, out):
    """Wedge: axis along x; radial nodes from the wall inward; prisms at the axis."""
    yw = wall_half(re, grid)                                # distance from the wall, 0 .. 1
    r = (1.0 - yw)[::-1]                                    # radius, 0 (axis) .. 1 (wall)
    nr = len(r)
    x = np.linspace(0.0, L_SLAB, NX_SLAB + 1)
    ni = len(x)
    th = (0.0, math.radians(WEDGE_DEG))
    pts, idx = [], {}
    for i in range(ni):
        idx[(i, 0, 0)] = idx[(i, 0, 1)] = len(pts)
        pts.append((x[i], 0.0, 0.0))
        for j in range(1, nr):
            for t in (0, 1):
                idx[(i, j, t)] = len(pts)
                pts.append((x[i], r[j] * math.cos(th[t]), r[j] * math.sin(th[t])))
    P = lambda i, j, t: idx[(i, j, t)]
    el = []
    for i in range(ni - 1):
        el.append((13, (P(i, 0, 0), P(i, 1, 0), P(i, 1, 1), P(i + 1, 0, 0), P(i + 1, 1, 0), P(i + 1, 1, 1))))
        for j in range(1, nr - 1):
            el.append((12, (P(i, j, 0), P(i, j + 1, 0), P(i, j + 1, 1), P(i, j, 1),
                            P(i + 1, j, 0), P(i + 1, j + 1, 0), P(i + 1, j + 1, 1), P(i + 1, j, 1))))
    mk = {"wall": [], "inlet": [], "outlet": [], "side0": [], "side1": []}
    for i in range(ni - 1):
        mk["wall"].append((9, (P(i, nr - 1, 0), P(i + 1, nr - 1, 0), P(i + 1, nr - 1, 1), P(i, nr - 1, 1))))
        for t, tag in ((0, "side0"), (1, "side1")):
            for j in range(nr - 1):
                mk[tag].append((9, (P(i, j, t), P(i + 1, j, t), P(i + 1, j + 1, t), P(i, j + 1, t))))
    for i, tag in ((0, "inlet"), (ni - 1, "outlet")):
        mk[tag].append((5, (P(i, 0, 0), P(i, 1, 0), P(i, 1, 1))))
        for j in range(1, nr - 1):
            mk[tag].append((9, (P(i, j, 0), P(i, j + 1, 0), P(i, j + 1, 1), P(i, j, 1))))
    write(out, 3, np.array(pts), el, mk)
    return dict(nodes=len(pts), cells=len(el), ny=nr - 1, y1=float(yw[1]))


def plate_xy(grid):
    x = geometric(DX1, 192, LX)
    y = geometric(Y1_PLATE, 96, HY)
    if grid == "G2":
        x, y = refine(x), refine(y)
    return x, y


def plate(grid, dim, out):
    x, y = plate_xy(grid)
    z = np.linspace(0.0, W_PLATE, NZ + 1) if dim == 3 else None
    tags = dict(ilo="inlet", ihi="outlet", jlo="wall", jhi="farfield", klo="front", khi="back")
    nd, pts, el, mk = structured(x, y, z, tags)
    write(out, nd, pts, el, mk)
    return dict(nodes=len(pts), cells=len(el), nx=len(x) - 1, ny=len(y) - 1, y1=float(y[1]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=["slab", "pipe", "plate"])
    ap.add_argument("--kind", choices=["channel", "open", "couette", "kkh"])
    ap.add_argument("--re", type=float)
    ap.add_argument("--grid", choices=["G1", "G2"], required=True)
    ap.add_argument("--dim", type=int, choices=[2, 3], default=2)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.what == "slab":
        info = slab(a.kind, a.re, a.grid, a.dim, a.out)
    elif a.what == "pipe":
        info = pipe(a.re, a.grid, a.out)
    else:
        info = plate(a.grid, a.dim, a.out)
    print(info)


if __name__ == "__main__":
    sys.exit(main())
