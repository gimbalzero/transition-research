"""Exploration, screen-grade: does the rule's wrong power at the wall (-uv ~ y^4, exact y^3) cause its excess drag in slow channels?
Line written before the run: a LEAD if giving the rule the right power, refitted to the same high-speed wall layer, removes at least half of
version 1's excess friction at Re_tau 109 (+8.3%) and 150 (+2.9%); otherwise the power is RULED OUT as the main cause. Page: reports/turbmom_ops/ideas/v2_wall_power.md"""
import os
import sys

import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from b1d_row_guard import RowGuard
from scipy.integrate import cumulative_trapezoid as ct
from scipy.optimize import brentq
K, A, P, s = .401, 25.2, .639, .5
def slope(y, t, L): return 2*t/(1+np.sqrt(1+4*L**2*t))
def grid(R, n): return R*(np.sinh(np.linspace(0,1,n)*np.arcsinh(R/.05))*.05/R)
def length(y, t, form, a):
    z = y*t**s
    D = 1-np.exp(-z/a) if form == "v1" else (np.sqrt(1-np.exp(-z/a)) if form == "sqrt" else (1-np.exp(-(z/a)**1.5))**(1/3))
    return D*K*y*t**P
def chan(R, form, a, n=8001):
    y = grid(R, n); t = np.maximum(1-y/R, 0)
    S = slope(y, t, length(y, t, form, a)); U = ct(S, y, initial=0)
    return y, t, S, U, np.trapezoid(U, y)/R
def B(form, a, n=16001):   # constant stress, wall layer only
    y = grid(4000., n); t = np.ones(n); return ct(slope(y, t, length(y,t,form,a)), y, initial=0)[-1]
b0 = B("v1", A)
forms = {"v1": A}
for f in ("sqrt", "cube"): forms[f] = brentq(lambda a: B(f,a)-b0, 3, 400)
print("fitted damping lengths, same high-speed offset:", {k: round(v,1) for k,v in forms.items()})
notes = []
g = RowGuard("wall power", log=notes.append, declared={0:"calibration channel", 1:"calibration channel", 17:"open-channel twin of a fitted channel, version 1 only", 18:"open-channel twin of a fitted channel, version 1 only"})
def solve(R, f, a, n=8001):
    with g.solve("plane", Re_tau=R) as q:
        r = chan(R, f, a, n); q.result(Re_tau=R, Re_b=r[4]*R)
    return r
print("\n1. stress at the wall, simulation / version 1")
for name, R in (("0180",182.088),("0550",543.496)):
    d = np.loadtxt(f"{ROOT}/data/channel_dns_lm2015/LM_Channel_{name}_mean_prof.txt", comments="%")
    yd, Ud, dU = d[:,1], d[:,2], d[:,3]; uv = (1-yd/R) - dU
    y,t,S,U,ub = solve(R,"v1",A)
    m = (yd>.5)&(yd<2); mm = (y>.05)&(y<.5); uv1=t-S
    print(R, "power: sim %.2f, rule %.2f"%(np.polyfit(np.log(yd[m]),np.log(uv[m]),1)[0], np.polyfit(np.log(y[mm]),np.log(uv1[mm]),1)[0]))
    print("   y+  sim  rule:", [(q, round(float(np.interp(q,yd,uv)),4), round(float(np.interp(q,y,uv1)),4)) for q in (1,2,3,5,8,10,15,20,30)])
    for c in (3,5,10,15,30):
        e = np.interp(c,yd,Ud)-np.interp(c,y,U)
        print("   simulation used below y+ %d: friction changes by %+.2f%%"%(c, -200*e*(1-c/R)/ub/(1+1/(K*ub))))
print("\n2. right power, refitted: change of friction at the same flow rate")
def cf_change(R,f,n):
    r = solve(R,"v1",A,n); Q = r[4]*R
    R2 = brentq(lambda x: solve(x,f,forms[f],n)[4]*x-Q, .96*R, 1.04*R, xtol=1e-6*R)
    return 200*np.log(R2/R)
for f in ("sqrt","cube"):
    print(f, "uv = %.5f y^3"%(K**2/forms[f]), {R:(round(float(cf_change(R,f,4001)),2),round(float(cf_change(R,f,8001)),2)) for R in (109.4,150.)})
g.close(); print(notes[-1])
