# checks of draws.py with no reading of any average in shear: partners off, energy given by partners, aliasing-free products against a direct sum, order of the steps on one single draw at S = 0
import numpy as np, sys
from scipy.integrate import solve_ivp
from draws import *
nu=.08
part=sys.argv[1]
for d,sh in {'a':((1,0),(1,4)),'b':((2,2),),'c':((2,4),),'d':()}[part]:
    W=NET[d]; fl=Flow(W,shear(SH[sh]),nu/d**2,T,STEPS,np.float64); rg=np.random.default_rng(1); u=fl.start(root('II',d,fl.n),rg,2); u0=u
    for j in range(STEPS): u=fl.step(u,j,0)
    # linear motion a third way: the closures' own steps, and an adaptive integrator on 40 waves
    b=Box(W); R=R0('II',d,b.kn); b.run(R*1e-14,shear(SH[sh]),nu/d**2,T,12,dead=2,sc=0,off=1); sel=reps(fl,b.kn); Pf=fl.Phi[-1][sel[0]]
    dc=np.abs(six(Pf@R@np.swapaxes(Pf,-1,-2))-six(b.R3()[:,-1]/1e-14)).max()/np.abs(R).max(); w=0
    for i in rg.choice(fl.nm,40,replace=False):
        n=fl.n[i].astype(float); S=SH[sh]
        def f(t,y):
            k=np.array([n[0],n[1]-S*t*n[0],n[2]]); k2=k@k; return np.array([-S*y[1]+2*k[0]*k[0]*S*y[1]/k2,2*k[1]*k[0]*S*y[1]/k2,2*k[2]*k[0]*S*y[1]/k2])-nu/d**2*k2*y
        y0=u0[:,0,i]
        if abs(y0).max()==0: y0=np.cross(n,[.3,.5,.8])+0j; y1=fl.Phi[-1][i]@y0
        else: y1=u[:,0,i]
        s=solve_ivp(f,(0,T),y0,rtol=1e-11,atol=1e-14,method='DOP853'); w=max(w,abs(s.y[:,-1]-y1).max()/max(abs(y0).max(),abs(y1).max()))
    v=fl.start(root('II',d,fl.n),rg,2); m=np.where(fl.n[:,2]>0,2,1)
    v2=[np.einsum('nab,bmn->amn',fl.P[i],v) for i in (0,97,192)]; g=[abs((m*(q.conj()*fl.part(q,i)).real).sum())/(m*abs(q.conj()*fl.part(q,i))).sum() for i,q in zip((0,97,192),v2)]
    print('d',d,'S tau0',sh,'net points',fl.N,'| partners off, relative miss: adaptive integrator %.1e, closures\' linear steps %.1e | energy made by partners, relative %.1e'%(w,dc,max(g)),flush=True)
if part!='d': sys.exit()
# direct sum over trios inside the net, small net, sheared waves
fl=Flow(2,shear(2.),.1,1.,4,np.float64); rg=np.random.default_rng(2); n=fl.n; u=fl.start(np.einsum('nab->nab',fl.P[0]*np.exp(-.2*(n**2).sum(1))[:,None,None]),rg,1); i=5; k=fl.kk[i]; u=np.einsum('nab,bmn->amn',fl.P[i],u); x=fl.part(u,i)[:,0]; full={}
for q in range(len(n)): full[tuple(n[q])]=(u[:,0,q]); full[tuple(-n[q])]=u[:,0,q].conj()
o=np.zeros_like(x)
for q in range(len(n)):
    for p,up in full.items():
        r=tuple(n[q]-np.array(p))
        if r in full: o[:,q]+=-1j*(k[q]@up)*full[r]
    o[:,q]=fl.P[i][q]@o[:,q]
print('partners\' part against a direct sum over trios inside the net: %.1e'%(abs(o-x).max()/abs(o).max()))
r=[]
for f in (1,2,4):
    fl=Flow(4,shear(0.),nu,T,24*f,np.float64); rg=np.random.default_rng(4); u=fl.start(root('I',1,fl.n),rg,1)
    for j in range(24*f): u=fl.step(u,j)
    r.append(u)
print('one draw, S = 0, steps 24, 48, 96: ratio of changes %.1f (fourth order: 16), last change %.1e'%(abs(r[0]-r[1]).max()/abs(r[1]-r[2]).max(),abs(r[1]-r[2]).max()/abs(r[2]).max()))
