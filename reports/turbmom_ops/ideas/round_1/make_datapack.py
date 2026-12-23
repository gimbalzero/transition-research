"""Data pack for the source "measurements only" of idea round 1: calibration flows, numbers only, no scored row or twin.

Run from the repository root:  python reports/turbmom_ops/ideas/round_1/make_datapack.py > reports/turbmom_ops/ideas/round_1/datapack.txt
Wall flows are checked with tools/b1d_row_guard.py (its lines go to stderr); a flow it stops is left out.
"""
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tools"))
from b1d_row_guard import NearRow, RowGuard  # noqa: E402

DATA = ROOT / "data"
guard = RowGuard("idea round 1 data pack", log=lambda s: print(s, file=sys.stderr))


def clear(problem, **n):
    try:
        with guard.solve(problem, **n) as s:
            s.result(**n)
        return True
    except NearRow:
        return False


def numbers(path, comment="%#*"):
    out = []
    for line in Path(path).read_text(errors="replace").splitlines():
        if not line.strip() or line.strip()[0] in comment:
            continue
        try:
            out.append([float(x) for x in line.split()])
        except ValueError:
            continue
    n = max(set(map(len, out)), key=[len(o) for o in out].count)
    return np.array([o for o in out if len(o) == n])


def table(head, rows, fmt="{:.4g}"):
    print(" ".join(head))
    for r in rows:
        print(" ".join(fmt.format(x) for x in r))


YP = [1, 2, 5, 8, 12, 16, 22, 30, 45, 70, 100, 150, 220, 320, 450]
print("CHANNEL (two fixed walls)")
kept = 0
for f in sorted((DATA / "channel_dns_bpo2014").glob("*.dat")):
    d = numbers(f)
    re_tau = float(np.median(d[1:, 1] / d[1:, 0]))
    y, u = np.r_[0, d[:, 0], 1], np.r_[0, d[:, 2], d[-1, 2]]
    kept += clear("plane", Re_tau=re_tau, Re_b=re_tau * float(np.trapezoid(u, y)))
print("not given\n" if not kept else f"{kept} clear\n")

print("SMOOTH PIPE, experiment. R radius, u_tau friction speed; Re_D = U_bulk D/nu, R+ = u_tau R/nu, U_b+ = U_bulk/u_tau")
fr = [r.split(",") for r in (DATA / "superpipe_mckeon2004/friction.csv").read_text().splitlines()[1:]]
pr = [r.split(",") for r in (DATA / "superpipe_mckeon2004/profiles.csv").read_text().splitlines()[1:]]
rows, use = [], []
for r in fr:
    if r[0][-2] in "bcd" or not clear("pipe", Re_b=float(r[2])):
        continue
    use.append(r)
    p = np.array([[float(x) for x in q[4:8]] for q in pr if q[0] == r[0]])
    rows.append([float(r[2]), float(r[3]), np.sqrt(8 / float(r[4])), float(np.median(p[:, 2] + p[:, 3]))])
table(["Re_D", "R+", "U_b+", "U_centre+"], rows, "{:.5g}")
for r in use[::4]:
    p = np.array([[float(x) for x in q[4:7]] for q in pr if q[0] == r[0]])
    print(f"profile, R+ = {float(r[3]):.5g}")
    table(["y/R", "y+", "U+"], p[p[:, 0] <= 1][::4])

print("\nFLAT-PLATE BOUNDARY LAYER, zero pressure gradient, simulations. d99 thickness; stresses in wall units; -uv = -<u'v'>")
for name in ("vel_1000_dns.prof", "vel_4060_dns.prof"):
    d = numbers(DATA / "bl_dns" / name)
    re_tau = float(np.median(d[1:, 1] / d[1:, 0]))
    h = re.search(r"H_\{12\}\s*=\s*([\d.]+)", (DATA / "bl_dns" / name).read_text()).group(1)
    grid = [v for v in YP if v < 0.3 * re_tau] + [f * re_tau for f in (0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.2)]
    print(f"Re_theta {name[4:8]}, Re_tau {re_tau:.5g}, H {h}")
    cols = [np.interp(grid, d[:, 1], c) for c in (d[:, 0], d[:, 1], d[:, 2], d[:, 12], d[:, 3] ** 2, d[:, 4] ** 2, d[:, 5] ** 2, -d[:, 6])]
    table(["y/d99", "y+", "U+", "dU+/dy+", "uu+", "vv+", "ww+", "-uv+"], np.array(cols).T)
s = np.genfromtxt(DATA / "bl_zpg_sillero2013/profile_ReTheta_6500.csv", delimiter=",", names=True)
grid = YP + [f * 1989.5 for f in (0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.2)]
print("Re_theta 6500 (another group and code), Re_tau 1989.5, H 1.3633")
table(["y/d99", "y+", "U+", "dU+/dy+", "uu+", "vv+", "ww+", "-uv+"],
      np.array([np.interp(grid, s["y_plus"], s[c]) * g for c, g in (("y_over_d99", 1), ("y_plus", 1), ("U_plus", 1), ("dUdy_plus", 1),
                ("uu_plus", 1), ("vv_plus", 1), ("ww_plus", 1), ("uv_plus", -1))]).T)

print("\nUNIFORM SHEAR U = S y WITHOUT WALLS OR ROTATION. q2 = <uu>+<vv>+<ww>; e dissipation; time in shear units S t")
print("Simulations; three runs started from near-isotropic turbulence. u along the flow, v along the gradient, w spanwise")
for run, S in (("x", 14.142), ("u", 28.284), ("w", 56.5685)):
    d, L = numbers(DATA / f"homogeneous_shear_rogers_moin1987/hom23{run}U.dat"), numbers(DATA / f"homogeneous_shear_rogers_moin1987/hom23{run}L.dat")
    q2 = d[:, 1:4].sum(1)
    print(f"run with S = {S:g}; Lx: streamwise size of u-eddies; units of the simulation")
    lx = [L[np.argmin(abs(L[:, 0] - t)), 1] if min(abs(L[:, 0] - t)) < 0.1 else np.nan for t in d[:, 0]]
    table(["St", "q2", "uu/q2", "vv/q2", "ww/q2", "-uv/q2", "S*q2/e", "production/e", "Lx"],
          np.array([d[:, 0], q2, *(d[:, i] / q2 for i in (1, 2, 3)), -d[:, 4] / q2, S * q2 / d[:, 5], -S * d[:, 4] / d[:, 5], lx]).T)
print("Simulation at very high shear rate (S q2/e about 34 at the start)")
txt = (DATA / "agard_ar345_homogeneous/HOM25/moonlee.dat").read_text()
rows = []
for block in txt.split("FIELD ID\n")[1:]:
    def grab(key, n):
        out = []
        for line in block.split(key + "\n", 1)[1].splitlines():
            out += [float(x) for x in line.split()]
            if len(out) >= n:
                return out
    R, D = grab(" Rij", 6), grab(" Dij", 6)
    q2, e = R[0] + R[3] + R[5], (D[0] + D[3] + D[5]) / 2
    rows.append([grab(" TOTAL SHEAR", 1)[0], q2, R[0] / q2, R[3] / q2, R[5] / q2, -R[1] / q2, 10 * q2 / e, -10 * R[1] / e])
table(["St", "q2", "uu/q2", "vv/q2", "ww/q2", "-uv/q2", "S*q2/e", "production/e"], rows)
print("Wind tunnel, S = 46.8 1/s, centre speed 12.4 m/s, tunnel height h = 305 mm (stresses over U_c^2, times 10^4)")
d = numbers(DATA / "homogeneous_shear_tavoularis_corrsin1981/HOM21A.DAT")
table(["x/h", "uu", "vv", "ww", "-uv/(u'v')"], d)
print("streamwise eddy size Lx: x/h 6 7 8 9 10 11 -> 38.9 42.4 44.8 49.0 53.8 57.8 mm")
print("dissipation: x/h 7 8 9 10 11 -> 1.9 2.1 2.5 2.6 3.4 m2/s3")
for c, S in (("A", 84), ("B", 39.9), ("C", 29.0), ("D", 13.6)):
    print(f"Wind tunnel, S = {S} 1/s, centre speed 13 m/s")
    d = numbers(DATA / f"homogeneous_shear_agard_hom21_hom22/HOM22KT{c}.DAT")
    table(["St", "q2[m2/s2]", "uu/q2", "vv/q2", "ww/q2", "-uv/q2", "Lx[mm]"][:d.shape[1]], d)

print("""
DECAYING TURBULENCE BEHIND GRIDS, no shear. k falls as (t - t0)^(-n)
n = 1.18 +- 0.02 with no trend over U M/nu from 1e4 to 5e6 (one group); others 1.21 to 1.36 (one data set gives 1.25, 1.32, 1.36 by three
fitting methods), 1.21, 1.25, 1.30. Most of the spread is method.

WAKE BEHIND A ROUND BODY, far downstream. Uo centre deficit, theta momentum thickness, d* defined by Uo d*^2 = U_inf theta^2
d*/theta = a (x/theta)^(1/3), Uo/U_inf = b (x/theta)^(-2/3)
disk in a tunnel, U theta/nu = 7300: a 1.14, b 0.77.   simulation from a smooth start with noise, U theta/nu = 1240: a 0.84, b 1.44
the mean deficit has one shape in both: f = (1 + 0.049 e^2 + 0.128 e^4) exp(-0.345 e^2 - 0.134 e^4), e = r/d*
peak rms u'/Uo: disk 1.09 to 1.17; simulation 0.58 to 0.66
rms u'/Uo across the disk wake, r/d*: 0 0.92, 0.5 1.01, 1 1.10, 1.25 1.10, 1.5 0.99, 2 0.62, 2.5 0.27, 3 0.09, 3.5 0.05""")
guard.close()
