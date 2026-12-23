import json, sys
from lib import *
from b1d_row_guard import NearRow
from scipy.optimize import brentq
T=lm(5200); ubT=ub_data(T)
flows={'p361':pipe(360),'p550':pipe(550),'p1000':pipe(1000)}   # W1 only: all the table control must hold
def fit(make,lo,hi):
    rb=reb('ch',T['Re'],ubT)
    return brentq(lambda c: bulk(make(c),'ch',T['Re'],'A',1,rb)/ubT-1,lo,hi,xtol=1e-7)
ctr={}
out={'const':{}}
def add(n,law,c=None):
    ctr[n]=law; out['const'][n]=c
which=sys.argv[1]
if which=='rv':
    a=fit(cardR,20,32); add('R',cardR(a),('A',a))
    add('V1_asis',v1(A1),('A',A1))
    a=fit(v1,20,32); add('V1_refit',v1(a),('A',a))
if which=='sim':
    for m in ('meas','bal'): add('SIM_'+m,None)
if which=='tab':
    for jn,j in (('y100',('y+',100)),('y200',('y+',200)),('cross',('cross',0)),('yh0.2',('yh',0.2))):
        add('TAB_'+jn,tablaw(T,j))
        f=fit(lambda c: tablaw(T,j,fac=c),0.9,1.1); add(f'TAB_{jn}_fac',tablaw(T,j,fac=f),('factor',f))
        try:
            k=fit(lambda c: tablaw(T,j,kout=c),0.85,1.2); add(f'TAB_{jn}_kout',tablaw(T,j,kout=k),('kappa_out/kappa',k))
        except ValueError as e: out['const'][f'TAB_{jn}_kout']='no root in 0.85..1.2'
out['res']={}
for n,law in ctr.items():
    for fn,d in flows.items():
        lw=law if law is not None else simlaw(d,'meas' if n=='SIM_meas' else 'bal')
        try: vals=[friction(lw,d,m,r)*100 for m,r in (('A',1),('A',2),('B',1),('B',2))]
        except NearRow as e: print(f'{n} {fn} STOPPED, not retried: {e}',flush=True); continue
        out['res'][f'{n}|{fn}']=vals
        print(f"{n:18s} {fn:6s} "+' '.join(f'{v:+7.3f}' for v in vals),flush=True)
print(out['const'])
# W4
W4={}
def interp(y,v,at): return np.interp(at,y,v)
at=np.arange(10,41,1.0)
for pn in ('0670','1000'):
    p=flat(pn); tot=p['S']+p['uv']
    tau=lambda z,p=p,tot=tot: np.interp(z,p['y'],tot)
    tauT=lambda z: trat(z,T['Re'])
    Sg=np.gradient(p['U'],p['y'],edge_order=2)
    drise=[np.mean(np.log(interp(p['y'],s,at)/interp(T['y'],s5,at))) for s,s5 in ((p['S'],T['S']),(Sg,np.gradient(T['U'],T['y'],edge_order=2)))]
    ylog=np.exp(np.linspace(np.log(10),np.log(40),31))
    drlog=np.mean(np.log(interp(p['y'],p['S'],ylog)/interp(T['y'],T['S'],ylog)))
    print(f"plate{pn} Re_tau {p['Re']:.0f} data rise (column, grad, ln-spaced) {drise[0]:+.4f} {drise[1]:+.4f} {drlog:+.4f}; total stress at y+10,25,40: "+' '.join(f"{tau(a):.3f}" for a in (10,25,40)))
    rb=p['Re']*np.mean(p['U'][p['y']<=p['Re']])
    for n,law in ctr.items():
        vals=[]
        for res in (at,np.arange(10,40.01,0.25)):
            if law is None:
                m='meas' if n=='SIM_meas' else 'bal'
                pd=dict(p,geo='ch'); lp=simlaw(pd,m); l5=simlaw(T,m)
            else: lp=l5=law
            Sm=shear(lp,p['Re'],tau,res,rb); S5=shear(l5,T['Re'],tauT,res,reb('ch',T['Re'],ubT))
            vals.append((np.mean(np.log(Sm/S5)), np.mean(np.log(Sm/interp(p['y'],p['S'],res)))))
        miss=vals[1][0]-drise[0]
        W4[f'{n}|{pn}']=(vals[0][0]-drise[0],miss,vals[1][1])
        print(f"W4 {n:18s} {pn} miss(rise) {vals[0][0]-drise[0]:+.4f} {miss:+.4f} | alt reading ln(Smodel/Sdata) {vals[1][1]:+.4f}")
out['W4']=W4
json.dump(out,open(f'res_{which}.json','w'),indent=1,default=float)
log=close(); open(f'guard_{which}.log','w').write('\n'.join(log))
print(log[-1]); print('STOPPED lines',sum('STOPPED' in l for l in log))
