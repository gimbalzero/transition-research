import sys; sys.dont_write_bytecode=True
import numpy as np
from lib import pipe,kasagi,ub_data   # data readers only; no solver is called
P={n:pipe(n) for n in (180,360,550,1000)}; C={k:kasagi(k) for k in ('WL6','WL7')}
def bulk(d): return ub_data(d)
def slope(a,b): return (bulk(b)-bulk(a))/np.log(b['Re']/a['Re'])
s={'p181':slope(P[180],P[360]),'p361':slope(P[180],P[550]),'p550':slope(P[360],P[1000]),'p1000':slope(P[550],P[1000]),'c109':slope(C['WL6'],C['WL7']),'c150':slope(C['WL6'],C['WL7'])}
for n,d in (('p361',P[360]),('p550',P[550]),('p1000',P[1000]),('c109',C['WL6']),('c150',C['WL7']),('p181',P[180])):
    Re=d['Re'];m=2 if d['geo']=='pipe' else 1
    y=np.unique(np.r_[d['y'],10,40]); S=np.interp(y,d['y'],d['S']); k=(y>=10)&(y<=40)
    for sg in (1,-1):
        f=np.expm1(sg*0.017)
        D1=np.trapezoid((S*f*(1-y/Re)**m)[k],y[k])
        yy=np.linspace(10,40,3001); Sy=np.exp(np.interp(np.log(yy),np.log(y[1:]),np.log(S[1:])))
        D2=np.trapezoid(Sy*f*(1-yy/Re)**m,yy)
        e=lambda D,sl: 100*((1+D/(bulk(d)+sl))**-2-1)
        print(f"{n:6s} {'+' if sg>0 else '-'}  err {e(D1,s[n]):+.3f} {e(D2,s[n]):+.3f}  s={s[n]:.2f}  s=0:{e(D1,0):+.3f} s=4:{e(D1,4):+.3f}")
