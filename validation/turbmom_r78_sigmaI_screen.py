"""Parent screen of Result 78's top lead (Townsend-Gartshore): is the transport length the rms excursion of the
turbulent/non-turbulent interface, i.e. is L_nu/sigma_I the same in every free-shear class?

Pass test (R78, fixed before this screen): every class within 1.15x of the plane wake on L_nu/sigma_I.
Inputs: L_nu/half-width from Result 71 (mean half-width; mixing layer delta_omega/2); sigma_I from
data/intermittency_free_shear (Result 75): Bisset et al. 2002 (plane wake DNS), Westerweel et al. 2009 (round jet),
Wygnanski & Fiedler 1970 gamma profile (mixing layer; sigma from an error-function fit to each edge).
"""
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import curve_fit
from scipy.special import erf, erfc

D = Path(__file__).resolve().parents[1] / "data" / "intermittency_free_shear"
LNU = {"plane wake": 0.189, "round jet": 0.121, "mixing layer": 0.130}   # Result 71

sig = {}
for r in csv.DictReader(open(D / "interface_stats.csv")):
    sig[(r["flow"], r["case"])] = float(r["sigma_over_halfwidth"])
rows = list(csv.DictReader(open(D / "gamma_ml_wf1970.csv")))
get = lambda c: np.array([(float(r["xi"]), float(r["value"])) for r in rows if r["curve"] == c])
g, U = get("gamma"), get("U")
(c, d), _ = curve_fit(lambda x, c, d: 0.5 * (1 + erf((x - c) / d)), U[:, 0], U[:, 1], [0.1, 1.0])
half = d * np.sqrt(np.pi) / 2          # delta_omega/2 in the figure's units
gm = g[:, 1].max()
ml = {}
for side, s in (("low-speed edge", -1), ("high-speed edge", 1)):
    m = g[:, 0] < 0.3 if s < 0 else g[:, 0] > 0.3
    f = lambda x, mu, sg: gm * 0.5 * erfc(s * (x - mu) / (np.sqrt(2) * sg))
    (mu, sg), _ = curve_fit(f, g[m, 0], g[m, 1], [s * 1.0, 0.3])
    ml[side] = abs(sg) / half

cases = [("plane wake (unforced DNS, vorticity envelope)", LNU["plane wake"], sig[("plane wake", "MRE unforced DNS")]),
         ("round jet (Re 2000, scalar envelope)", LNU["round jet"], sig[("round jet", "Re 2000 water jet PIV/LIF")]),
         ("mixing layer, low-speed edge", LNU["mixing layer"], ml["low-speed edge"]),
         ("mixing layer, high-speed edge", LNU["mixing layer"], ml["high-speed edge"])]
ref = cases[0][1] / cases[0][2]
print("flow | L_nu/width | sigma_I/width | L_nu/sigma_I | ratio to plane wake")
worst = 1.0
for n, l, s in cases:
    q = l / s
    worst = max(worst, ref / q, q / ref)
    print(f"{n} | {l:.3f} | {s:.3f} | {q:.3f} | {q / ref:.2f}")
print(f"R78 predicted sigma_I/width for the round jet: {sig[('plane wake', 'MRE unforced DNS')] * LNU['round jet'] / LNU['plane wake']:.3f}"
      f" (measured {sig[('round jet', 'Re 2000 water jet PIV/LIF')]:.2f})")
print(f"worst ratio {worst:.2f}; pass needs <= 1.15 -> {'PASS' if worst <= 1.15 else 'FAIL'}")
print("forced plane wake sigma_I/width:", sig[("plane wake", "MRE forced DNS")],
      "(L_nu/width is unchanged by forcing within 14%, Result 71, so sigma_I fails within the class too)")
