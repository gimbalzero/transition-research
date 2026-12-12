"""Sketch S11 (SCREEN-GRADE): peak k/U_c^2 by source, spatial vs temporal plane jets (S9's rival)."""
import csv, pathlib
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[5]; D = ROOT / "data"
ro = [r for r in csv.DictReader(l for l in open(D / "plane_jet_temporal" / "vrh2014_fig4_overlays.csv") if not l.startswith("#")) if r["panel"] == "e"]
ov = {s: max(float(r["value"]) for r in ro if r["source"] == s) for s in ("GW", "RC", "dSP")}
rv = [r for r in csv.DictReader(l for l in open(D / "plane_jet_temporal" / "vrh2014_fig4.csv") if not l.startswith("#")) if r["panel"] == "e"]
vrh = max(float(r["value"]) for r in rv)
rc = [r for r in csv.DictReader(l for l in open(D / "plane_jet_temporal" / "cimarelli2021_fig4.csv") if not l.startswith("#"))]
U0 = float(rc[0]["U"]); cim = max(np.sqrt(0.5 * (float(r["u_rms"])**2 + float(r["v_rms"])**2 + float(r["w_rms"])**2)) / U0 for r in rc)
blocks, cur, name = {}, [], None
for l in open(D / "free_shear_agard" / "SHL31_planejet.dat"):
    if l.startswith("# eta"):
        if name: blocks[name] = np.array(cur)
        name, cur = l.split()[-1], []
    elif not l.startswith("#") and l.strip():
        cur.append([float(v) for v in l.split()])
blocks[name] = np.array(cur)
x = np.linspace(0, 2.2, 221); g = lambda k: np.interp(x, blocks[k][:, 1], blocks[k][:, 2])
gwt = np.sqrt(0.5 * (g("u'")**2 + g("v'")**2 + g("w'")**2)).max()
cls = {"spatial": {"GW76 table (hot wire)": gwt, "GW76 overlay (hot wire)": ov["GW"], "RC85 overlay (spatial)": ov["RC"]},
       "temporal DNS": {"vRH14 panel e": vrh, "Cimarelli21 fig 4": cim, "dSP08 overlay": ov["dSP"]}}
med = {}
for c, d in cls.items():
    print(c)
    for k, v in d.items():
        print("   %-26s peak sqrt(k)/U_c %.3f   k/U_c^2 %.4f" % (k, v, v * v))
    ks = np.array([v * v for v in d.values()]); med[c] = np.median(ks)
    print("   within-class spread (max/min of k) %.2f, median %.4f" % (ks.max() / ks.min(), med[c]))
gap = med["temporal DNS"] / med["spatial"]
print("between-class gap (median ratio) %.2f; sqrt(gap) %.2f" % (gap, np.sqrt(gap)))
sp = {c: max(v * v for v in d.values()) / min(v * v for v in d.values()) for c, d in cls.items()}
print("decision: S9 survives iff every within-class spread < sqrt(gap):", all(s < np.sqrt(gap) for s in sp.values()))
