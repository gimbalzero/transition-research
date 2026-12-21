"""Build the NASA TMR 3-D bump-in-channel (VERIF/3DB) grids and write them as SU2 meshes.

    python tools/su2_tmr_bump3d_mesh.py LEVEL OUT.su2 [--grids DIR]

LEVEL is the number of spanwise points idim (5, 9, 17, 33, 65): the 3-D grid is idim x jdim x kdim with
(jdim, kdim) = (45,21), (89,41), (177,81), (353,161), (705,321). The 2-D PLOT3D grid files
(bump_<n>levelsdown_<jdim>x<kdim>.p2dfmt[.gz], downloaded from TMR, see data/tmr_bump3d/README.md) are read from
--grids (default data/tmr_bump3d/grids). The 3-D grid is built exactly as TMR's make3d_bump.f90
(Bump3d/Grids/make3d_bump.f90): i is spanwise (y = 0 down to -1 in idim-1 equal steps), j streamwise, k up (z);
x(i,j,k) = x2d(j,k) + 0.3 sin^4(pi y) for 1 < j < jdim, z from the 2-D file.
Boundaries follow the TMR neutral map file (grid17x177x81.nmf): k = 1 is the lower wall, viscous for
the nodes with 0 <= x <= 1.5 of the 2-D grid (j = 25..65, 49..129, 97..257 of 89, 177, 353; 1-based) and symmetry elsewhere; k = kdim top and i = 1, i = idim sides are symmetry;
j = 1 inflow, j = jdim outflow. SU2 markers: wall, symmetry, inlet, outlet.
Hexahedra are SU2 type 12, boundary quadrilaterals type 9, boundary quads ordered with the outward normal.
"""
import argparse
import gzip
import os
import sys

import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
WALL_J = {}                      # nj -> (first, last) node index of the viscous wall, set by build() (x = 0 and x = 1.5)
LEVELS = {5: (45, 21, 5), 9: (89, 41, 4), 17: (177, 81, 3), 33: (353, 161, 2), 65: (705, 321, 1)}


def read_p2d(path):
    op = gzip.open if path.endswith(".gz") else open
    with op(path, "rt") as f:
        tok = f.read().split()
    nb, jd, kd = int(tok[0]), int(tok[1]), int(tok[2])
    assert nb == 1
    v = np.array(tok[3:3 + 2 * jd * kd], dtype=float)
    x = v[:jd * kd].reshape(kd, jd).T       # x[j, k]
    z = v[jd * kd:].reshape(kd, jd).T
    return x, z


def build(level, gdir, shift=0.30):
    jd, kd, lv = LEVELS[level]
    stem = f"bump_{lv}levelsdown_{jd}x{kd}.p2dfmt"
    p = os.path.join(gdir, stem)
    if not os.path.exists(p):
        p += ".gz"
    x2, z2 = read_p2d(p)
    delta = float(np.float32(1.0 / (level - 1)))
    pi = float(np.float32(np.pi))               # make3d_bump.f90 uses pi = acos(-1.) in default (single) real
    WALL_J[jd] = (int(np.argmin(abs(x2[:, 0]))), int(np.argmin(abs(x2[:, 0] - 1.5))))
    y = -delta * np.arange(level)
    X = np.empty((level, jd, kd))
    for i in range(level):
        X[i] = x2
        X[i, 1:-1] += shift * np.sin(pi * y[i]) ** 4
    Y = np.broadcast_to(y[:, None, None], X.shape).copy()
    Z = np.broadcast_to(z2[None], X.shape).copy()
    return X, Y, Z


def write_su2(X, Y, Z, out):
    ni, nj, nk = X.shape
    pid = np.arange(ni * nj * nk).reshape(ni, nj, nk)       # (i, j, k) -> point id; i slowest
    ie, je, ke = np.meshgrid(np.arange(ni - 1), np.arange(nj - 1), np.arange(nk - 1), indexing="ij")
    ie, je, ke = ie.ravel(), je.ravel(), ke.ravel()
    # (i, j, k) = (-y, x, z) is right-handed; SU2 hexahedron: bottom face (k) counter-clockwise, then top face.
    cols = [pid[ie, je, ke], pid[ie + 1, je, ke], pid[ie + 1, je + 1, ke], pid[ie, je + 1, ke],
            pid[ie, je, ke + 1], pid[ie + 1, je, ke + 1], pid[ie + 1, je + 1, ke + 1], pid[ie, je + 1, ke + 1]]
    hexa = np.stack(cols, axis=1)
    w0, w1 = WALL_J[nj]                                      # wall: element j-index range [w0, w1)
    # boundary quads; node orders give outward normals (checked by check_normals)
    def quads(ia, ja, ka, order):
        a = np.stack([pid[t] for t in order], axis=1)
        return a
    I, J, K = np.meshgrid(np.arange(ni - 1), np.arange(nj - 1), np.arange(nk - 1), indexing="ij")
    mk = {}
    # k = 0 (bottom, outward = -z): nodes (i,j),(i,j+1),(i+1,j+1),(i+1,j) at k=0
    ii, jj = np.meshgrid(np.arange(ni - 1), np.arange(nj - 1), indexing="ij")
    ii, jj = ii.ravel(), jj.ravel()
    bot = np.stack([pid[ii, jj, 0], pid[ii, jj + 1, 0], pid[ii + 1, jj + 1, 0], pid[ii + 1, jj, 0]], axis=1)
    isw = (jj >= w0) & (jj < w1)
    mk["wall"] = bot[isw]
    sym = [bot[~isw]]
    top = np.stack([pid[ii, jj, nk - 1], pid[ii + 1, jj, nk - 1], pid[ii + 1, jj + 1, nk - 1], pid[ii, jj + 1, nk - 1]], axis=1)
    sym.append(top)
    jk = np.meshgrid(np.arange(nj - 1), np.arange(nk - 1), indexing="ij")
    jj2, kk2 = jk[0].ravel(), jk[1].ravel()
    # i = 0 (y = 0, outward = +y?) The (i,j,k) frame has i = -y, so i = 0 face has outward normal -i = +y.
    s0 = np.stack([pid[0, jj2, kk2], pid[0, jj2 + 1, kk2], pid[0, jj2 + 1, kk2 + 1], pid[0, jj2, kk2 + 1]], axis=1)
    s1 = np.stack([pid[ni - 1, jj2, kk2], pid[ni - 1, jj2, kk2 + 1], pid[ni - 1, jj2 + 1, kk2 + 1], pid[ni - 1, jj2 + 1, kk2]], axis=1)
    sym += [s0, s1]
    mk["symmetry"] = np.concatenate(sym)
    ik = np.meshgrid(np.arange(ni - 1), np.arange(nk - 1), indexing="ij")
    ii3, kk3 = ik[0].ravel(), ik[1].ravel()
    mk["inlet"] = np.stack([pid[ii3, 0, kk3], pid[ii3, 0, kk3 + 1], pid[ii3 + 1, 0, kk3 + 1], pid[ii3 + 1, 0, kk3]], axis=1)
    mk["outlet"] = np.stack([pid[ii3, nj - 1, kk3], pid[ii3 + 1, nj - 1, kk3], pid[ii3 + 1, nj - 1, kk3 + 1], pid[ii3, nj - 1, kk3 + 1]], axis=1)
    pts = np.stack([X.ravel(), Y.ravel(), Z.ravel()], axis=1)
    ctr = np.array([0.75, -0.5, 2.5])
    for name in mk:                                           # orient every boundary quad outward (box-like domain)
        q = mk[name]
        p4 = pts[q]
        n = np.cross(p4[:, 2] - p4[:, 0], p4[:, 3] - p4[:, 1])
        bad = np.einsum("ij,ij->i", n, p4.mean(axis=1) - ctr) < 0
        q[bad] = q[bad][:, [0, 3, 2, 1]]
    with open(out, "w") as f:
        f.write(f"NDIME= 3\nNELEM= {len(hexa)}\n")
        eid = np.arange(len(hexa))[:, None]
        np.savetxt(f, np.hstack([np.full((len(hexa), 1), 12), hexa, eid]), fmt="%d")
        f.write(f"NPOIN= {len(pts)}\n")
        np.savetxt(f, np.hstack([pts, np.arange(len(pts))[:, None]]), fmt="%.17g %.17g %.17g %d")
        f.write(f"NMARK= {len(mk)}\n")
        for name, q in mk.items():
            f.write(f"MARKER_TAG= {name}\nMARKER_ELEMS= {len(q)}\n")
            np.savetxt(f, np.hstack([np.full((len(q), 1), 9), q]), fmt="%d")
    return mk, pts


def check_normals(pts, mk, X):
    """Outward normal check: for each marker the quad area vector must point away from the domain centre."""
    ctr = np.array([0.75, -0.5, 2.5])
    res = {}
    for name, q in mk.items():
        p = pts[q]
        n = 0.5 * np.cross(p[:, 2] - p[:, 0], p[:, 3] - p[:, 1])
        c = p.mean(axis=1)
        s = np.einsum("ij,ij->i", n, c - ctr)
        res[name] = (len(q), float((s > 0).mean()), float(np.linalg.norm(n, axis=1).sum()))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("level", type=int)
    ap.add_argument("out")
    ap.add_argument("--grids", default=os.path.join(ROOT, "data/tmr_bump3d/grids"))
    a = ap.parse_args()
    X, Y, Z = build(a.level, a.grids)
    mk, pts = write_su2(X, Y, Z, a.out)
    ni, nj, nk = X.shape
    print(f"grid {ni}x{nj}x{nk}: {(ni-1)*(nj-1)*(nk-1)} cells, {ni*nj*nk} points")
    for k, v in check_normals(pts, mk, X).items():
        print(f"marker {k}: {v[0]} quads, outward fraction {v[1]:.3f}, area {v[2]:.6g}")


if __name__ == "__main__":
    main()
