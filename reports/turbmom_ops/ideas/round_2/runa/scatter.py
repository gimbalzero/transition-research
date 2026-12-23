import sys, re
sys.dont_write_bytecode = True
import os; W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import numpy as np
from lib import D, ub, Gdata
def case(y, yp, U):
    k = y <= 1.0001; y, yp, U = y[k], yp[k], U[k]
    return dict(Re=yp[-1]/y[-1], y=yp, U=U)
def lm(p):
    a = np.loadtxt(D/p, comments='%'); return case(a[:, 0], a[:, 1], a[:, 2])
LM = [lm('channel_dns_lm2015/LM_Channel_0180_mean_prof.txt'), lm('channel_dns_lm2015/LM_Channel_0550_mean_prof.txt'),
      lm('wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat'), lm('channel_dns_lm2015/LM_Channel_2000_mean_prof.txt'), lm('wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat')]
x = np.log([c['Re'] for c in LM])
def atRe(fn, Re):   # Lee & Moser moved to Re with the neighbouring slope in ln Re
    i = int(np.clip(np.searchsorted(x, np.log(Re)) - 1, 0, 3))
    a, b = fn(LM[i]), fn(LM[i+1]); return a + (np.log(Re) - x[i])/(x[i+1]-x[i])*(b - a)
def hj(n):
    a = np.loadtxt(D/f'channel_dns/hoyas_jimenez_Re{n}.prof', comments='%'); return case(a[:, 0], a[:, 1], a[:, 2])
def bpo(n):
    a = np.array([[float(v) for v in q.split()] for q in open(D/f'channel_dns_bpo2014/bpo_chann{n}.dat') if re.match(r'\s*[-+]?[\d.]+E?[-+]?\d*\s', q)])
    return case(a[:, 0], a[:, 1], a[:, 2])
codes = {'HJ': {n: hj(n) for n in (180, 550, 950, 2000)}, 'BPO': {n: bpo(n) for n in (180, 550, 1000, 2000)}}
diff = {}
for c, v in codes.items():
    for n, d in v.items():
        dU = ub(d) - atRe(ub, d['Re']); dG = Gdata(d) - atRe(Gdata, d['Re']); diff[c, n] = (dU, dG, ub(d))
        print(f'{c:4s}{n:5d}: U_b {100*dU/ub(d):+.2f}% (C_f {100*((ub(d)/(ub(d)-dU))**-2-1):+.2f}%)  G {dG:+.3f}')
print('relative to the same code at 2000 (as W6/W7 take the reference out):')
for (c, n), (dU, dG, u) in diff.items():
    if n < 2000:
        r = diff[c, 2000]
        print(f'{c:4s}{n:5d}: C_f error of that code as a law {100*((1+(dU-r[0])/u)**-2-1):+.2f}%   G miss {dG-r[1]:+.3f}')
