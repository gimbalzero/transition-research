"""Generate columns_budgets.csv from the TMR archive curvedbackstep_budgets_all.dat (kept in gitignored
data/sources/curvedstep_budgets_tmr/x/). Run from the repo root with: python -I data/curvedstep_budgets_lardeau_les/make_columns.py
Columns: the vertical i-lines nearest x/H = 0.5, 1.0, ..., 5.0 and nearest the I23 stations s = 0.25, 0.5, 0.64, 0.96
of the bubble (x_sep, x_reat from tau_w < 0 in curvedstep_bentaleb2012_les/curvedbackstep_wallquantities.dat)."""
import sys, pathlib, hashlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import tecblock
SRC = HERE.parent / "sources" / "curvedstep_budgets_tmr" / "x" / "curvedbackstep_budgets_all.dat"
names, I, J, a = tecblock.read(SRC)
print("source", SRC.name, "sha256", hashlib.sha256(SRC.read_bytes()).hexdigest(), "vars", len(names), "I", I, "J", J)
sys.path.insert(0, str(HERE.parent / "curvedstep_bentaleb2012_les")); import read_cbfs
wq = read_cbfs.wall(); neg = wq["x"][wq["tau_w"] < 0]; xs, xr = float(neg.min()), float(neg.max())
print("x_sep %.4f x_reat %.4f (tau_w < 0)" % (xs, xr))
xline = a[0][0, :]
targets = sorted(set([round(float(v), 3) for v in np.arange(1.0, 5.01, 1.0)] + [round(xs + s * (xr - xs), 3) for s in (0.25, 0.5, 0.64, 0.96)]))
rows = []
KEEP = [0, 1] + [q for q in range(2, len(names)) if names[q].split(" ")[0].rsplit("_", 1)[-1] in ("k", "uv", "vv")]   # small file
for xt in targets:
    i = int(np.argmin(np.abs(xline - xt)))
    for j in range(J):
        rows.append([xt, i] + [float(a[q][j, i]) for q in KEEP])
hdr = ["x_target", "i"] + [names[q].split(" ")[0] for q in KEEP]
out = HERE / "columns_budgets.csv"
with open(out, "w") as f:
    f.write("# Lardeau/Bentaleb curved backward-facing step LES budgets (TMR), vertical i-lines; see README. Units as source (H, U_ref).\n")
    f.write(",".join(hdr) + "\n")
    for r in rows: f.write(",".join("%.7g" % v for v in r) + "\n")
print("wrote", out.name, len(targets), "columns x", J, "points; targets", targets)
print("output sha256", hashlib.sha256(out.read_bytes()).hexdigest())
