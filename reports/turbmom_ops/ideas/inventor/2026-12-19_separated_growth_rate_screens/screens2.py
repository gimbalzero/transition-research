"""Follow-up screens (post hoc, after screens.py): layer inclination / frame artefact (candidate 0), wall descent under the
layer (candidate F), confinement, Xiao main bubbles only. Screen-grade. Usage: python -I screens2.py <repo>"""
import sys, runpy, io, contextlib
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
here = Path(__file__).resolve().parent
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path(str(here / "screens.py"), run_name="screens")
flows, res, analyse, station = g["flows"], g["res"], g["analyse"], g["station"]
G_own = g["G_own"]; D = Path(sys.argv[1]) / "data"
# wall height per station: we need raw y_wall; recompute from data sources
import csv
def wall_line(name):
    if name.startswith("D&S") or name.startswith("Coleman"): return lambda x: 0.0 * x
    if name.startswith("Krank"):
        # Krank hill geometry (Almeida polynomial) via data: use the min y of each station file
        ys = {}
        re = name.split()[-1]
        for n, x in zip(range(1, 11), (0.05, 0.5, 1, 2, 3, 4, 5, 6, 7, 8)):
            A = np.array([[float(v) for v in l.replace(",", " ").split()] for l in open(D / "periodic_hill_krank2018" / f"KKW_DNS_Periodic_Hill_Re{re}_Station{n:02d}.dat") if l.strip() and not l.startswith("%")])
            ys[x] = A[:, 0].min()
        xx = np.array(sorted(ys)); yy = np.array([ys[k] for k in xx]); return lambda x: np.interp(x, xx, yy)
    if name == "curved step":
        A = np.loadtxt(D / "curvedstep_bentaleb2012_les" / "columns.csv", delimiter=",", skiprows=1)
        xt = np.unique(A[:, 0]); yy = np.array([A[A[:, 0] == t, 2].min() for t in xt]); xx = np.array([A[A[:, 0] == t, 1].mean() for t in xt])
        return lambda x: np.interp(x, xx, yy)
    if name == "hump Uzun":
        A = np.loadtxt(D / "hump_uzun2017_wrles" / "columns_retheta5000.csv", delimiter=",", skiprows=1)
        xt = np.unique(A[:, 0]); return lambda x: np.interp(x, [A[A[:, 0] == t, 1][0] for t in xt], [A[A[:, 0] == t, 2][0] for t in xt])
    if name == "hump PIV":
        A = np.loadtxt(D / "hump_uzun2017_wrles" / "columns_retheta5000.csv", delimiter=",", skiprows=1)  # same geometry
        xt = np.unique(A[:, 0]); return lambda x: np.interp(x, [A[A[:, 0] == t, 1][0] for t in xt], [A[A[:, 0] == t, 2][0] for t in xt])
    return None
phx = g["phx"]
def extra(name, wl):
    F = flows[name]; xi, Lb = F["xi"], F["Lb"]; xs = (F.get("xs"))
    S = F["st"]; ym = np.array([s["ym"] for s in S]); dom = np.array([s["dom"] for s in S])
    w = (xi / Lb >= 0.1) & (xi / Lb <= 0.75)
    x = xi + F["xs0"]
    yw = wl(x)
    phi = np.gradient(ym, xi)                     # layer inclination dy_m/dx
    h = ym - yw                                   # layer height above the local wall
    dwall = -np.gradient(yw, xi)                  # wall descent rate under the layer
    conf = dom / np.maximum(h, 1e-9)
    return dict(phi=float(np.mean(phi[w])), dwall=float(np.mean(dwall[w])), dh=float(np.polyfit(xi[w], h[w], 1)[0]),
                conf=float(np.mean(conf[w])), h_over_Lb=float(np.mean(h[w]) / Lb))
xs0 = {"D&S a0": 0, "D&S a6": 0, "hump PIV": 0.665, "curved step": 0.812, "Krank hill 10595": 0.195, "Krank hill 5600": 0.156}
cf = None
for nm in flows:
    if nm in xs0: flows[nm]["xs0"] = xs0[nm]
for nm in ("hump Uzun", "Coleman A", "Coleman B", "Coleman C"):
    pass
# recover xs for fresh flows from their xi/x: stations stored as x - xs; we stored no xs, recompute
import re as _re
flows["hump Uzun"]["xs0"] = g["xs_u"]
for c, xs in {"A": -0.849, "B": -1.198, "C": -1.439}.items(): flows[f"Coleman {c}"]["xs0"] = xs
print("flow | ratio_l | layer slope dy_m/dx | wall descent | d(h)/dxi | conf delta_om/h | U_lo/dU")
rows = []
for nm in [f for f in flows if not f.startswith("X ")]:
    o = res[nm]
    if o is None: continue
    e = extra(nm, wall_line(nm))
    S = flows[nm]["st"]; w = (flows[nm]["xi"] / flows[nm]["Lb"] >= 0.1) & (flows[nm]["xi"] / flows[nm]["Lb"] <= 0.75)
    ulo = np.mean([s["Ulo"] / s["dU"] for s, k in zip(S, w) if k])
    print(f"{nm:18s} {o['ratio_l']:.2f} | {e['phi']:+.3f} | {e['dwall']:+.3f} | {e['dh']:+.3f} | {e['conf']:.2f} | {ulo:+.3f}")
print("\nXiao main bubbles only (L_b > 2):")
X = []
for nm in phx.cases():
    key = "X " + nm; o = res.get(key) or analyse(key)
    if o is None or flows[key]["Lb"] < 2: continue
    c = phx.case(nm); flows[key]["xs0"] = c["x_sep"]
    xw, yw = c["x"], c["y_wall"]; Lx = xw.max()
    wl = lambda x, xw=xw, yw=yw: np.interp(x, xw, yw)
    e = extra(key, wl); e.update(o); e["nm"] = nm; e["alpha"] = float(nm[4:6] if nm[5] != "7" and nm[5] != "2" else nm[4:7]) / (10 if nm[5] not in "72" else 100)
    X.append(e)
    print(f"  {nm:20s} Lb {flows[key]['Lb']:.2f} ratio_l {o['ratio_l']:.2f} ratio_om {o['ratio_om']:.2f} slope {e['phi']:+.3f} wall_desc {e['dwall']:+.3f} dh {e['dh']:+.3f} conf {e['conf']:.2f} K {o['K']:+.4f} rho {o['rho']:.3f} eps {o['eps']:+.4f}")
rl = np.array([x["ratio_l"] for x in X])
for k in ("alpha", "phi", "dwall", "dh", "conf", "K", "rho", "eps", "Te", "e_rel"):
    v = np.array([x[k] for x in X]); s = spearmanr(rl, v); print(f"  Spearman(ratio_l, {k}) = {s.statistic:+.2f} (p {s.pvalue:.4f}), n {len(v)}")
