import sys
sys.dont_write_bytecode = True
import os; W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
from lib import *
for n in (6, 7, 8, 9, 10):
    d = iwa(n); y = d['y']; t = 1 - y/d['Re']
    res = d['S'] + d['uv'] - t; k = y < 0.98*d['Re']
    U2 = np.r_[0, np.cumsum((d['S'][1:]+d['S'][:-1])/2*np.diff(y))]
    print(f"{d['Re']:5.0f}: max|S+uv-tau| {np.abs(res[k]).max():.4f}; profile/header bulk-1 {100*(ub(d)/(d['Rem']/2/d['Re'])-1):+.3f}%; bulk from S column/from U -1 {100*(ub(dict(d, U=U2))/ub(d)-1):+.3f}%;"
          f" G: lin-ln {Gdata(d,'lin')-Gdata(d):+.4f}, pchip-ln {Gdata(d,'pchip')-Gdata(d):+.4f}, S-column integral - U {(U2[-1]-np.interp(np.log(40),np.log(y[1:]),U2[1:]))-Gdata(d):+.4f}; y+40 at y/h {40/d['Re']:.3f}")
print(f"5186: G lin-ln {Gdata(T,'lin')-Gdata(T):+.4f}, pchip-ln {Gdata(T,'pchip')-Gdata(T):+.4f}; Re_tau {Re5:.1f}")
def lm(p):
    a = np.loadtxt(D/p, comments='%'); return dict(Re=a[-1, 1]/a[-1, 0], y=a[:, 1], U=a[:, 2])
a, b = lm('channel_dns_lm2015/LM_Channel_0550_mean_prof.txt'), lm('wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat')
d = iwa(10); w = np.log(d['Re']/a['Re'])/np.log(b['Re']/a['Re'])
for nm, fn in (('U_b+', ub), ('G', Gdata)):
    ref = (1-w)*fn(a) + w*fn(b)
    print(f"Iwamoto 643 - LM interpolated in ln Re: {nm} {fn(d)-ref:+.3f} ({100*(fn(d)/ref-1):+.2f}%)")
