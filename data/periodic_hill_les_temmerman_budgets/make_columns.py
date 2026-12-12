"""Generate columns.csv from the TMR periodic-hill LES archives (Temmerman, Leschziner et al.), kept in gitignored
data/sources/hill_les_budgets_tmr/x/hill_LES_budgets_all.dat and data/sources/hill_les_avg_tmr/x/hill_LES_avgresults.dat
(same 196 x 128 grid). Run from the repo root: python -I data/periodic_hill_les_temmerman_budgets/make_columns.py
The grid's i-lines are not vertical, so each output column is built at a fixed x by interpolating every j-line
(x monotone along it) to that x. Columns at x/h = 0.5, 1.0, ..., 8.5 and at the I23 stations s = 0.25, 0.5, 0.64, 0.96
of the bubble; x_sep and x_reat are the sign changes of U on the first grid line above the bottom wall (j = 0)."""
import sys, pathlib, hashlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import tecblock
S = HERE.parent / "sources"
SB = S / "hill_les_budgets_tmr" / "x" / "hill_LES_budgets_all.dat"; SA = S / "hill_les_avg_tmr" / "x" / "hill_LES_avgresults.dat"
nb, I, J, b = tecblock.read(SB); na, I2, J2, a = tecblock.read(SA)
assert (I, J) == (I2, J2) and np.abs(a[0] - b[0]).max() == 0 and np.abs(a[1] - b[1]).max() == 0
for p in (SB, SA): print("source", p.name, "sha256", hashlib.sha256(p.read_bytes()).hexdigest())
print("vars budgets", len(nb), "mean", len(na), "I", I, "J", J)
u0 = a[na.index("u/Ub")][1, :]; x0 = a[0][1, :]
runs, cur = [], []
for i in range(I):
    if u0[i] < 0: cur.append(i)
    elif cur: runs.append(cur); cur = []
if cur: runs.append(cur)
main = max(runs, key=len)                                  # the main bubble: the longest run of U < 0
xs, xr = float(x0[main[0]]), float(x0[main[-1]])
print("U < 0 runs on j = 1 (x ranges):", [(round(float(x0[r[0]]), 3), round(float(x0[r[-1]]), 3)) for r in runs])
print("x_sep %.4f x_reat %.4f (longest run of U < 0 on the first grid line above the wall, j = 1)" % (xs, xr))
targets = sorted(set([round(float(v), 3) for v in np.arange(1.0, 8.01, 1.0)] + [round(xs + s * (xr - xs), 3) for s in (0.25, 0.5, 0.64, 0.96)]))
mean_names = [n for n in na[2:]]
KEEP = [q for q in range(2, len(nb)) if nb[q].split(" ")[0].rsplit("_", 1)[-1] in ("k", "uv", "vv")]   # small file: k, uv, vv budgets only
bud_names = [nb[q].split(" ")[0] for q in KEEP]
rows = []
for xt in targets:
    for j in range(J):
        xj = a[0][j, :]
        if not (xj.min() <= xt <= xj.max()): continue
        o = np.argsort(xj); f = lambda arr: float(np.interp(xt, xj[o], arr[j, :][o]))
        rows.append([xt, j, f(a[1])] + [f(a[q]) for q in range(2, len(na))] + [f(b[q]) for q in KEEP])
hdr = ["x_target", "j", "y"] + mean_names + bud_names
out = HERE / "columns.csv"
with open(out, "w") as fo:
    fo.write("# Temmerman/Leschziner periodic-hill LES (TMR): mean field and Reynolds-stress budgets at fixed x; see README. Units as source (h, U_b).\n")
    fo.write(",".join(hdr) + "\n")
    for r in rows: fo.write(",".join("%.7g" % v for v in r) + "\n")
print("wrote", out.name, len(targets), "columns,", len(rows), "rows; targets", targets)
print("output sha256", hashlib.sha256(out.read_bytes()).hexdigest())
