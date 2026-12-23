"""How well simulations of one plane channel agree in D = U+(40) - U+(10), for the limit of the forced-channel line.  Data only: no law, no model.
Other codes minus Lee & Moser, moved to the same Re_tau between Lee & Moser's neighbouring cases.
   python reports/turbmom_ops/b1d/screens/buffer_gain_scatter.py > reports/turbmom_ops/b1d/screens/buffer_gain_scatter_output.txt"""
import re
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[4] / "data"
LM = ["channel_dns_lm2015/LM_Channel_0180_mean_prof.txt", "channel_dns_lm2015/LM_Channel_0550_mean_prof.txt",
      "wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat", "channel_dns_lm2015/LM_Channel_2000_mean_prof.txt",
      "wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat"]


def gain(a):
    yh, yp, U = a[:, 0], a[:, 1], a[:, 2]
    k = yp > 0.5
    return yp[-1] / yh[-1] if yh[-1] <= 1.0001 else yp[np.argmin(abs(yh - 1))] / yh[np.argmin(abs(yh - 1))], np.subtract(*np.interp(np.log([40, 10]), np.log(yp[k]), U[k]))


ref = np.array([gain(np.loadtxt(D / p, comments="%")) for p in LM])
for R, d in ref:
    print(f"Lee & Moser Re_tau {R:7.1f}   D {d:.3f}")
for n in (180, 550, 950, 2000):
    R, d = gain(np.loadtxt(D / f"channel_dns/hoyas_jimenez_Re{n}.prof", comments="%"))
    print(f"Hoyas & Jimenez Re_tau {R:7.1f}   minus Lee & Moser {d - np.interp(np.log(R), np.log(ref[:, 0]), ref[:, 1]):+.3f}")
for n in (180, 550, 1000, 2000):
    a = np.array([[float(v) for v in q.split()] for q in open(D / f"channel_dns_bpo2014/bpo_chann{n}.dat") if re.match(r"\s*[-+]?[\d.]+E?[-+]?\d*\s", q)])
    R, d = gain(a)
    print(f"Bernardini et al. Re_tau {R:7.1f}   minus Lee & Moser {d - np.interp(np.log(R), np.log(ref[:, 0]), ref[:, 1]):+.3f}")
