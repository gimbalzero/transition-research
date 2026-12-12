"""Diagnostic d1 (declared in STATE.md before this run; tests ledger assumption H7-A1, not evidence for a law): Q_in = max(-uv)
on the profile at separation / median over the a24 Part 2 scored stations of max(-uv). Also reported: the statistic median
from a24 Part 2 (window 0.1) is not recomputed here; see a24_h6_wallblock.log."""
import sys
import numpy as np
import a24_common as C
W = C.wall_cases()
def mx(uv): return float(np.max(-np.asarray(uv)))
inh = {}
K = C._imp("periodic_hill_krank2018", "read_krank")
for re_ in (5600, 10595): inh[f"hill {re_}"] = mx(K.station(re_, 1)["uv"])
U = C._imp("hump_uzun2017_wrles", "read_uzun"); inh["hump WRLES"] = mx(U.columns()[0.66]["uv"])
L = C._imp("backstep_le_moin_kim1997", "read_lmk"); inh["step DNS"] = mx(L.profile(181)["uv"])
B = C._imp("curvedstep_bentaleb2012_les", "read_cbfs"); inh["curved step"] = mx(B.columns()[0.8]["uv"])
S = C._imp("separation_bubble_coleman2018", "read_crs")
for case, xs in (("C", -1.439), ("A", -0.849), ("B", -1.198)):
    Cc = S.columns(case); k = np.array(sorted(Cc)); inh[f"Coleman {case}"] = mx(Cc[float(k[np.argmin(abs(k - xs))])]["uv"])
P = C._imp("periodic_hills_parameterized_xiao2020", "read_phx")
for n in P.cases():
    r = P.case(n)
    if "columns" in r: inh[f"Xiao {n}"] = mx(r["columns"][0]["uv"])
rows = []
for case, sts in W.items():
    q = inh[case] / np.median([mx(s["uv"]) for s in sts]); rows.append((case, q))
for case, q in rows:
    if not case.startswith("Xiao"): print(f"{case:14} Q_in {q:.2f}")
xq = np.array([q for c, q in rows if c.startswith("Xiao")])
print(f"Xiao (29): Q_in median {np.median(xq):.2f}, range {xq.min():.2f}-{xq.max():.2f}")
