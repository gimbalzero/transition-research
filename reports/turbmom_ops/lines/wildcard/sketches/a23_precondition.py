"""Audition 23 precondition (before the scoring run): case list, K_max per case (frozen at 47893b2: max of
(nu/U_e^2) dU_e/dx over the bottom wall from the previous reattachment, backward around the period, to separation;
U_e = column max U since no wall C_p is posted), and the K_max spread. No g statistic is computed here."""
import sys
import numpy as np
sys.path.insert(0, "../../../../../data/periodic_hills_parameterized_xiao2020"); import read_phx as RP
def kmax(r):
    x, Ue = r["x"], r["U_e"]; K = (1 / RP.RE) / Ue ** 2 * np.gradient(Ue, x); xs, xp = r["x_sep"], r["x_prev_reat"]
    m = ((x >= xp) & (x <= xs)) if xp < xs else ((x >= xp) | (x <= xs))
    return float(K[m].max())
rows = []
for n in RP.cases():
    r = RP.case(n)
    if "columns" not in r: print(f"{n}: not separating"); continue
    rows.append((n, kmax(r))); print(f"{n}: separating, bubble {r['x_sep']:.3f}..{r['x_reat']:.3f}, K_max {rows[-1][1]:.2e}")
k = np.array([v for _, v in rows])
print(f"separating cases: {len(rows)} of {len(RP.cases())}; K_max range {k.min():.2e}..{k.max():.2e}, spread {k.max() / k.min():.1f}x (min 2x required); "
      f"cases with K_max > 1e-6: {int(np.sum(k > 1e-6))}")
