"""Convert a NASA TMR 2-D flat-plate PLOT3D grid (formatted, 2D, one block) to a native SU2 mesh.

    python -I tools/su2_plot3d_mesh.py GRID.p2dfmt OUT.su2

The grid file is downloaded (untrusted) data: run with -I and keep it in its own directory (data/sources/).
Numpy only. Boundary markers follow the TMR boundary-condition sketch for VERIF/2DZP
(https://tmbwg.github.io/turbmodels/flatplate.html, figure "flat plate grid layout & BCs", and the neutral map
files flatplate_clust2_*.nmf in the TMR grid archive):
  symmetry   j = 1,   x < 0      (ahead of the plate, -0.33333 <= x <= 0)
  wall       j = 1,   x >= 0     (adiabatic no-slip plate, 0 <= x <= 2)
  inlet      i = 1               (total pressure and total temperature)
  outlet     i = imax            (static pressure)
  farfield   j = jmax            (Riemann farfield, y = 1)
The plate starts at the grid node with x = 0 exactly (i = 97 of 545 on the finest grid; checked below).
Cells are quadrilaterals (SU2 type 9) ordered counter-clockwise; boundary edges are lines (SU2 type 3).
"""
import sys

import numpy as np


def read_p2dfmt(path):
    t = open(path).read().split()
    nbl = int(t[0])
    if nbl != 1:
        raise ValueError(f"expected one block, found {nbl}")
    ni, nj = int(t[1]), int(t[2])
    a = np.array(t[3:3 + 2 * ni * nj], dtype=float)
    if a.size != 2 * ni * nj:
        raise ValueError("file shorter than its header says")
    x = a[:ni * nj].reshape(nj, ni)   # Fortran order: i fastest
    y = a[ni * nj:].reshape(nj, ni)
    return x, y


def write_su2(x, y, out):
    nj, ni = x.shape
    pid = lambda i, j: j * ni + i          # 0-based point index
    # plate start: first node on j = 0 with x >= 0; it must be x = 0 to round-off
    i0 = int(np.argmax(x[0] >= -1e-12))
    if abs(x[0, i0]) > 1e-12:
        raise ValueError(f"no grid node at x = 0 on the lower boundary (nearest x = {x[0, i0]})")
    # counter-clockwise check on the first cell
    e1 = (x[0, 1] - x[0, 0], y[0, 1] - y[0, 0])
    e2 = (x[1, 0] - x[0, 0], y[1, 0] - y[0, 0])
    if e1[0] * e2[1] - e1[1] * e2[0] <= 0:
        raise ValueError("grid is left-handed; expected i along x and j along y")
    lines = [f"NDIME= 2", f"NELEM= {(ni - 1) * (nj - 1)}"]
    k = 0
    for j in range(nj - 1):
        for i in range(ni - 1):
            lines.append(f"9 {pid(i, j)} {pid(i + 1, j)} {pid(i + 1, j + 1)} {pid(i, j + 1)} {k}")
            k += 1
    lines.append(f"NPOIN= {ni * nj}")
    for j in range(nj):
        for i in range(ni):
            lines.append(f"{x[j, i]:.17g} {y[j, i]:.17g} {pid(i, j)}")
    markers = {
        "symmetry": [(pid(i, 0), pid(i + 1, 0)) for i in range(0, i0)],
        "wall": [(pid(i, 0), pid(i + 1, 0)) for i in range(i0, ni - 1)],
        "outlet": [(pid(ni - 1, j), pid(ni - 1, j + 1)) for j in range(nj - 1)],
        "farfield": [(pid(i + 1, nj - 1), pid(i, nj - 1)) for i in range(ni - 1)],
        "inlet": [(pid(0, j + 1), pid(0, j)) for j in range(nj - 1)],
    }
    lines.append(f"NMARK= {len(markers)}")
    for tag, edges in markers.items():
        lines.append(f"MARKER_TAG= {tag}")
        lines.append(f"MARKER_ELEMS= {len(edges)}")
        lines.extend(f"3 {a} {b}" for a, b in edges)
    with open(out, "w") as f:
        f.write("\n".join(lines) + "\n")
    return ni, nj, i0, ni - i0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    x, y = read_p2dfmt(sys.argv[1])
    ni, nj, i0, nplate = write_su2(x, y, sys.argv[2])
    print(f"{sys.argv[1]}: {ni} x {nj}, plate starts at i = {i0 + 1} (1-based), {nplate} points on the plate, "
          f"x in [{x.min():.6g}, {x.max():.6g}], y in [{y.min():.3g}, {y.max():.6g}] -> {sys.argv[2]}")
