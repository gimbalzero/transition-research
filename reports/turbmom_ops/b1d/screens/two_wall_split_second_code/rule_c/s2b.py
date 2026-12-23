from c import *
def run(name,kind,tfC,pts,Rg,p=None,scale=1.0):
    for label,C0 in pts:
        j={}
        for r in ('C','V1'):
            a,b=(solve(kind,tfC(C0+d*scale),Rg,r,p)['DU'] for d in (-1e-9,1e-9))
            j[r]=(b-a)/abs(a)
        xs=np.unique(C0+scale*np.r_[-np.linspace(.01,.6,30),-np.logspace(-7,-2,16),0,np.logspace(-7,-2,16),np.linspace(.01,.6,30)])
        D=np.array([solve(kind,tfC(x),Rg,'C',p)['DU'] for x in xs]); dd=np.diff(D)
        sign=np.sign(D[-1]-D[0]); bad=int((sign*dd < -1e-9*np.abs(D[:-1])).sum())
        print(f"  {name} Rg {Rg} {label}: jump(+-1e-9) C {j['C']:+.1e} V1 {j['V1']:+.1e}; C folds {bad} of {len(xs)-1} steps")
for Rg,p in ((2000,3.0),):
    ri=p-.5; ro=ri+1
    run(f'curved {p:.0f}','curved',lambda C,p=p:cur(p,C,1.0),[('tau_o=0',-ro*ro/2),('tau_i=0',-ri*ri/2)],Rg,p,scale=p*p*0.3)
G_.close()
