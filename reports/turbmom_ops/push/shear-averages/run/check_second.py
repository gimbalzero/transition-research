# joined.c (trios with a leg outside dropped) (this folder) against second.py on a made-up small net, NOT a test case; usage: check_second.py ages part parts; limits at fine steps by extrapolation
import numpy as np, itertools, sys
import joined as jo, second as se
rg=np.random.default_rng(3); W=1; b=jo.Box(W); full=[w for w in itertools.product(range(-W,W+1),repeat=3) if w>(0,0,0)]
def start(k):
    k=np.array(k,float); k2=k@k; P=np.eye(3)-np.outer(k,k)/k2; D=np.diag([.5,1.5,1.]); return .25*np.exp(-.4*k2)*(1+.3*k[0]*k[1])*P@D@P
A=jo.shear(1.7); nu=.1; T=.9; Js=[int(x) for x in sys.argv[1].split(',')]
at={w:i for i,w in enumerate(full)}; pick=[at[tuple(int(x) for x in (k if tuple(k)>(0,0,0) else -k))] for k in b.kn]
ex=lambda a,c:(4*c-a)/3
CASES=(('candidate, cap',dict(cap=1),dict(cap=1)),('candidate',dict(),dict()),('1c, cap',dict(cap=1,sc=0,fade=2),dict(form='onec',cap=1)),('linear+h, cap',dict(cap=1,sc=0),dict(form='h',cap=1)),
              ('round, cap',dict(cap=1,sc=0,round_=1),dict(form='h',cap=1,round_=1)),('memory off, cap',dict(cap=1,sc=0,off=1),dict(form='off',cap=1)),('memory off',dict(sc=0,off=1),dict(form='off')))
b.run(np.array([start(k) for k in b.kn]),A,nu,T,Js[-1],dead=2,sc=0,off=1); off=b.R3()[:,-1].copy()
for nm,o,p in CASES[int(sys.argv[2])::int(sys.argv[3])]:
    a=[];s=[]
    for J in Js:
        b.run(np.array([start(k) for k in b.kn]),A,nu,T,J,dead=2,**o); a.append((b.R3()[:,-1].copy(),np.einsum('nxa,nxy,nyb->nab',b.E[:b.nk,-1],b.G0[:,-1],b.E[:b.nk,0]))); act=b.act.sum()
        R,G,X=se.solve(full,np.array([start(k) for k in full]),A,nu,T,J,**p); s.append((R[-1][pick],G[-1][pick]))
    d=lambda x,y:np.abs(x-y).max()/np.abs(y).max(); far=d(a[-1][0],off)
    print('%-16s capped %5d | R: joined-second at ages %s: %s, extrapolated %.1e | answers: %s, extrapolated %.1e | for scale: this form against memory off (no cap), R: %.1e'%(nm,act,Js,' '.join('%.1e'%d(x[0],y[0]) for x,y in zip(a,s)),d(ex(a[-2][0],a[-1][0]),ex(s[-2][0],s[-1][0])),' '.join('%.1e'%d(x[1],y[1]) for x,y in zip(a,s)),d(ex(a[-2][1],a[-1][1]),ex(s[-2][1],s[-1][1])),far),flush=True)
