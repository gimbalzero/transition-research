"""Checks on the full 2-D PIV field (no flow control) against the committed TMR profile extract.

1. Grid summary per region: size, x/c and y/c range, zeroed points, points inside the hump body, lowest point above
   the wall.
2. U_inf: ratio of the dimensional field to data/hump_greenblatt2006/noflow_vel_and_turb.exp.dat on coincident points.
3. Region overlaps (2/3 near x/c 0.95-0.966, 3/4 near x/c 1.16): agreement of U and uv.
4. Field linearly interpolated in x to x/c = 0.8, 0.9, 1.0, 1.1, then in y onto the points of
   data/hump_greenblatt2006/profiles_piv.csv: max and rms differences in U and uv, and the peak -uv.
5. New station x/c = 0.70 (region 1, not in the extract): coverage and headline values.
Run from the repository root: python -I data/hump_greenblatt2006_2dpiv/check_2dpiv.py (log: check_2dpiv.log)
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import read_2dpiv as r  # noqa: E402

EXTRACT = HERE.parent / "hump_greenblatt2006" / "noflow_vel_and_turb.exp.dat"
PROFILES = HERE.parent / "hump_greenblatt2006" / "profiles_piv.csv"
VARS = ("U", "V", "uu", "vv", "uv")


def column_at(reg, xq):
    """Interpolate each grid row j linearly in x to xq. Returns y and variables (rows with xq outside, or with a
    masked neighbour, are dropped)."""
    out = {k: [] for k in ("y",) + VARS}
    for j in range(reg["x"].shape[0]):
        x = reg["x"][j]
        o = np.argsort(x)
        x = x[o]
        if not (x[0] <= xq <= x[-1]):
            continue
        k = min(max(np.searchsorted(x, xq) - 1, 0), len(x) - 2)
        i0, i1 = o[k], o[k + 1]
        if not (reg["mask"][j, i0] and reg["mask"][j, i1]):
            continue
        w = (xq - x[k]) / (x[k + 1] - x[k])
        for v in ("y",) + VARS:
            out[v].append((1 - w) * reg[v][j, i0] + w * reg[v][j, i1])
    a = {k: np.array(v) for k, v in out.items()}
    o = np.argsort(a["y"])
    return {k: v[o] for k, v in a.items()}


def region_for(regs, xq):
    """Region whose x range contains xq with the largest margin (avoids the overlap edges)."""
    best, bm = None, -1.0
    for n, reg in regs.items():
        m = min(xq - reg["x"].min(), reg["x"].max() - xq)
        if m > bm:
            best, bm = n, m
    return best if bm >= 0 else None


regs = {n: r.load_region(n) for n in (1, 2, 3, 4)}

print("1. Grids (x, y over c; U_inf = %.4g m/s)" % r.UINF)
for n, g in regs.items():
    nj, ni = g["x"].shape
    good = g["mask"]
    hw = g["y"] - r.wall_y(g["x"])
    print(f"  region {n}: I x J = {ni} x {nj}, x/c {g['x'].min():.4f}..{g['x'].max():.4f}, "
          f"y/c {g['y'].min():.4f}..{g['y'].max():.4f}, zeroed {g['n_zeroed']}, inside/on body {g['n_inside']}, "
          f"usable {good.sum()}, lowest usable point {np.nanmin(hw[good]):.4f} c above wall"
          f"{' (x/c >= 0.6585 only)' if np.isnan(hw[good]).any() else ''}")

print("2. U_inf from coincident points with the TMR extract")
ext = np.loadtxt(EXTRACT, comments=("#", "variables", "zone"))
ru, rs, nm = [], [], 0
for n in regs:
    ni, nj, d = r.read_raw(n)
    pts = np.c_[d["x"].ravel(), d["y"].ravel()]
    for e in ext:
        dd = np.hypot(pts[:, 0] - e[0], pts[:, 1] - e[1])
        k = dd.argmin()
        if dd[k] < 1e-6:
            nm += 1
            if abs(e[2]) > 1e-3:
                ru.append(d["U"].ravel()[k] / e[2])
            if abs(e[6]) > 1e-5:
                rs.append(np.sqrt(d["uv"].ravel()[k] / e[6]))
print(f"  {nm} of {len(ext)} extract points coincide with field grid points; U_dim/U_ext = {np.mean(ru):.5f} "
      f"(range {min(ru):.5f}..{max(ru):.5f}); sqrt(uv_dim/uv_ext) = {np.mean(rs):.5f}")

print("3. Region overlaps (field interpolated in x, compared on common y, usable points only)")
for a, b, xq in ((2, 3, 0.958), (3, 4, 1.1605)):
    ca, cb = column_at(regs[a], xq), column_at(regs[b], xq)
    lo, hi = max(ca["y"].min(), cb["y"].min()), min(ca["y"].max(), cb["y"].max())
    yy = ca["y"][(ca["y"] >= lo) & (ca["y"] <= hi)]
    du = np.interp(yy, cb["y"], cb["U"]) - np.interp(yy, ca["y"], ca["U"])
    duv = np.interp(yy, cb["y"], cb["uv"]) - np.interp(yy, ca["y"], ca["uv"])
    print(f"  regions {a}/{b} at x/c {xq}: {len(yy)} points, U diff rms {np.sqrt(np.mean(du**2)):.4f} "
          f"max {np.abs(du).max():.4f}; uv diff rms {np.sqrt(np.mean(duv**2))*1e3:.2f}e-3 "
          f"max {np.abs(duv).max()*1e3:.2f}e-3 (peak -uv {-min(ca['uv'].min(), cb['uv'].min())*1e3:.1f}e-3)")

print("4. Field at x/c = 0.8, 0.9, 1.0, 1.1 vs data/hump_greenblatt2006/profiles_piv.csv")
prof = []
with open(PROFILES) as f:
    for row in csv.DictReader(ln for ln in f if not ln.startswith("#")):
        prof.append({k: float(v) for k, v in row.items()})
for st in (0.8, 0.9, 1.0, 1.1):
    p = [q for q in prof if abs(q["station"] - st) < 1e-9]
    xe = np.mean([q["x_c"] for q in p])
    ye = np.array([q["y_c"] for q in p])
    n = region_for(regs, st)
    c = column_at(regs[n], st)
    sel = (ye >= c["y"].min()) & (ye <= c["y"].max())
    du = np.interp(ye[sel], c["y"], c["U"]) - np.array([q["U"] for q in p])[sel]
    duv = np.interp(ye[sel], c["y"], c["uv"]) - np.array([q["uv"] for q in p])[sel]
    pk_f, pk_e = -c["uv"].min(), -min(q["uv"] for q in p)
    print(f"  x/c {st}: region {n}; extract column at x/c {xe:.5f} ({len(p)} pts, {sel.sum()} compared); "
          f"U diff rms {np.sqrt(np.mean(du**2)):.4f} max {np.abs(du).max():.4f}; "
          f"uv diff rms {np.sqrt(np.mean(duv**2))*1e3:.3f}e-3 max {np.abs(duv).max()*1e3:.3f}e-3; "
          f"peak -uv field {pk_f*1e3:.2f}e-3 vs extract {pk_e*1e3:.2f}e-3; "
          f"U_min field {c['U'].min():.3f} vs extract {min(q['U'] for q in p):.3f}")

print("5. New station x/c = 0.70 (region 1)")
c = column_at(regs[1], 0.70)
yw = float(r.wall_y(0.70))
k = c["uv"].argmin()
print(f"  {len(c['y'])} points, y/c {c['y'].min():.4f}..{c['y'].max():.4f}; wall y/c {yw:.4f}; lowest point "
      f"{c['y'].min()-yw:.4f} c above wall; U {c['U'].min():.3f}..{c['U'].max():.3f}; "
      f"peak -uv {-c['uv'][k]*1e3:.2f}e-3 at y/c {c['y'][k]:.4f}")
