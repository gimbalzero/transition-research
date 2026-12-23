"""Numbers for ideas/brief_wall_layer.md, read from simulated plane channels alone: no model, no fit, no candidate, nothing compared with a rule.
S+ = dU+/dy+ and l+ = sqrt(-uv+)/S+ with -uv+ from the exact balance 1 - y+/Re_tau - S+.   Lee & Moser 2015."""
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[4] / "data"
AT = np.array([5, 10, 15, 20, 30, 40, 60, 80, 100, 150, 200.0])
print("y+                 ", *(f"{a:6.0f}" for a in AT))
for name in ("channel_dns_lm2015/LM_Channel_0180_mean_prof.txt", "wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat",
             "channel_dns_lm2015/LM_Channel_2000_mean_prof.txt", "wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat"):
    t = np.loadtxt(D / name, comments="%")
    Re, y, S = t[-1, 1] / t[-1, 0], t[:, 1], t[:, 3]
    at = AT[AT < 0.5 * Re]
    s = np.exp(np.interp(np.log(at), np.log(y[1:]), np.log(S[1:])))
    l = np.sqrt(1 - at / Re - s) / s
    print(f"Re_tau {Re:6.0f}  S+    ", *(f"{v:6.4f}" for v in s))
    print("               l+/y+ ", *(f"{v:6.3f}" for v in l / at))
    print("               y+ S+ ", *(f"{v:6.2f}" for v in at * s))
