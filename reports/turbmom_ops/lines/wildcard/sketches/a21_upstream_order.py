"""Audition 21 (screen-grade; declared in STATE.md at 87210eb before this run): does any of three upstream-state groups
order the five separated flows' excess (bubble < step DNS < hump < curved step < hill) monotonically? Chance ~5%."""
import sys
import numpy as np
from scipy.stats import spearmanr
R = "../../../../../data/"
for sub in ("hump_uzun2017_wrles", "periodic_hill_krank2018", "backstep_le_moin_kim1997", "curvedstep_bentaleb2012_les", "separation_bubble_coleman2018"):
    sys.path.insert(0, R + sub)
import read_uzun as RU, read_krank as RK, read_lmk as RL, read_cbfs as RC, read_crs as RB

def peak_groups(uu, vv, ww, uv):
    k = int(np.argmax(-uv)); kk = 0.5 * (uu[k] + vv[k] + ww[k])
    return vv[k] / uu[k], abs(uv[k]) / kk
def Kmax(x, Ue, nu, mask):
    K = nu / Ue ** 2 * np.gradient(Ue, x); return float(np.max(K[mask]))
F = {}
# bubble
c = RB.columns()[-1.4]; s = RB.surface("C")
F["bubble"] = (0.68, *peak_groups(c["uu"], c["vv"], c["ww"], c["uv"]), Kmax(s["x"], s["Ue"], RB.nu("C"), s["x"] <= -1.439))
# step DNS
d = RL.profile(360)
F["step DNS"] = (1.09, *peak_groups(d["urms"] ** 2, d["vrms"] ** 2, d["wrms"] ** 2, d["uv"]), 0.0)
# hump WRLES
c = RU.columns()[0.66]; x, cp = RU.surface("Cp")
F["hump WRLES"] = (1.44, *peak_groups(c["uu"], c["vv"], c["ww"], c["uv"]), Kmax(x, np.sqrt(np.maximum(1 - cp, 1e-9)), 1 / 936000, x <= 0.659))
# curved step
c = RC.columns()[0.9]; w = RC.wall()
F["curved step"] = (1.50, *peak_groups(c["uu"], c["vv"], c["ww"], c["uv"]), Kmax(w["x"], np.sqrt(np.maximum(1 - w["Cp"], 1e-9)), 1 / 13700, w["x"] <= 0.812))
# hill Re 10595
d = RK.station(10595, 2); wb = RK.wall(10595, "bottom")
m = ((wb["x_H"] >= 4.6) & (wb["x_H"] <= 9.0)) | (wb["x_H"] <= 0.195)
F["hill 10595"] = (1.70, *peak_groups(d["uu"], d["vv"], d["ww"], d["uv"]), Kmax(wb["x_H"], np.sqrt(np.maximum(1 - wb["cp"], 1e-9)), 1 / 10595, m))
order = ["bubble", "step DNS", "hump WRLES", "curved step", "hill 10595"]
print("flow          excess   G1 vv/uu   G2 a1=|uv|/k   G3 K_max upstream")
for f in order:
    r, g1, g2, g3 = F[f]; print(f"{f:12}  {r:5.2f}    {g1:7.3f}    {g2:7.3f}        {g3:+.2e}")
hits = []
for j, name in ((1, "G1 vv/uu"), (2, "G2 a1"), (3, "G3 K_max")):
    v = np.array([F[f][j] for f in order]); dv = np.diff(v)
    mono = bool(np.all(dv > 0) or np.all(dv < 0)); rho = spearmanr([F[f][0] for f in order], v).correlation
    print(f"{name:9}: strictly monotone along the target order: {'YES' if mono else 'no'};  Spearman rho {rho:+.2f}")
    if mono: hits.append(name)
print(f"RESULT (declared rule): groups ordering all five: {hits if hits else 'none'}  (chance level about 5% for three candidates; a hit generates a hypothesis only)")
