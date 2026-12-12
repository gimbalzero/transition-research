"""Sketch S9 (SCREEN-GRADE): a1 = |u'v'|/k and k_peak/U_s^2, spatial vs temporal plane jet and temporal wake."""
import csv, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[5]
D = ROOT / "data"
x = np.linspace(0.3, 1.8, 151)

# GW76 blocks
blocks, cur, name = {}, [], None
for l in open(D / "free_shear_agard" / "SHL31_planejet.dat"):
    if l.startswith("# eta"):
        if name: blocks[name] = np.array(cur)
        name, cur = l.split()[-1], []
    elif not l.startswith("#") and l.strip():
        cur.append([float(v) for v in l.split()])
blocks[name] = np.array(cur)
g = lambda k: np.interp(x, blocks[k][:, 1], blocks[k][:, 2])
kS = 0.5 * (g("u'")**2 + g("v'")**2 + g("w'")**2); uvS = np.abs(g("u'v'"))
# vRH temporal
rv = [r for r in csv.DictReader(l for l in open(D / "plane_jet_temporal" / "vrh2014_fig4.csv") if not l.startswith("#"))]
pc = {p: np.array(sorted((float(r["x"]), float(r["value"])) for r in rv if r["panel"] == p)) for p in "ce"}
uvT = np.interp(x, *pc["c"].T); kT = np.interp(x, *pc["e"].T) ** 2
# Cimarelli: rms in Kolmogorov units, flux phi13 = <u'w'>; normalise by U_cl^2, half-width 72.2
rc = [r for r in csv.DictReader(l for l in open(D / "plane_jet_temporal" / "cimarelli2021_fig4.csv") if not l.startswith("#"))]
z = np.array([float(r["z"]) for r in rc]) / 72.2; Ucl = float(rc[0]["U"])
cv = lambda c: np.array([float(r[c]) for r in rc])
kC = np.interp(x, z, 0.5 * (cv("u_rms")**2 + cv("v_rms")**2 + cv("w_rms")**2) / Ucl**2)
uvC = np.interp(x, z, np.abs(cv("phi13")) / Ucl**2)
# MRE temporal wake: b full width -> xi = 2 y/b; uv from identity S xi f (Gaussian), S 0.060 / 0.105
rows = [r for r in csv.DictReader(l for l in open(D / "plane_wake_moser1998" / "fig5_normal_stresses.csv") if not l.startswith("#"))]
def wake(case, S):
    comp = {c: np.array(sorted((2 * float(r["y_over_b"]), float(r["value"])) for r in rows if r["case"] == case and r["component"] == c)) for c in ("u2", "v2", "w2")}
    k = 0.5 * sum(np.interp(x, *comp[c].T, right=0) for c in comp)
    return k, S * x * np.exp(-np.log(2) * x**2)
kWu, uvWu = wake("unf", 0.060); kWf, uvWf = wake("wf", 0.105)

print("flow                         k_peak/Us^2  |uv|_peak/Us^2  a1 at uv-peak  a1 over xi 0.5-1.5 (min-max)")
res = {}
for nm, k, uv in (("spatial jet GW76", kS, uvS), ("temporal jet vRH", kT, uvT), ("temporal jet Cimarelli", kC, uvC),
                  ("temporal wake MRE unf (uv from S)", kWu, uvWu), ("temporal wake MRE wf (uv from S)", kWf, uvWf)):
    j = np.argmax(uv); m = (x >= 0.5) & (x <= 1.5)
    a1 = uv / np.maximum(k, 1e-12)
    res[nm] = (k.max(), a1[j])
    print("%-34s %.4f      %.4f          %.3f          %.3f-%.3f" % (nm, k.max(), uv.max(), a1[j], a1[m].min(), a1[m].max()))
aS, kSp = res["spatial jet GW76"][1], res["spatial jet GW76"][0]
print("\nrelative to the spatial jet: a1 ratio / k_peak ratio")
for nm, (kp, a) in res.items():
    print("  %-34s a1 x%.2f   k_peak x%.2f" % (nm, a / aS, kp / kSp))
