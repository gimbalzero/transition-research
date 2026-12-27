"""The closures of C4 on the cells of reading A. One solve = one saved file (mode 0600, outside the repository). Printed: names, finite, exchange sum, time. Nothing else for S > 0.
usage: closures.py plan  (all solves, start I first; skips what is saved) | closures.py early start (T = .125 tau0 for C8)"""
import sys, os, time, numpy as np
from scipy.interpolate import CubicSpline
from cells import *
_b={}
def box(W):
    if W not in _b: _b[W]=Box(W)
    return _b[W]
def name(which,d,sh,form,W,J,early=0): return f"{LOCAL}/{tag('early' if early else 'closure',which,d,sh,form,W,J)}.npz"
def solve(which,d,sh,form,W,J,early=0,nth=4):
    f=name(which,d,sh,form,W,J,early)
    if os.path.exists(f): return
    t0=time.time(); b=box(W); R=R0(which,d,b.kn); TT=TAU0/8 if early else T; b.run(R,shear(SH[sh]),NU/d**2,TT,J,dead=2,nth=nth,**FORMS[form])
    lin=R.copy(); at=[J] if early else [J*2//3,J]; Y=[]; R3=b.R3(); E=b.E[:b.nk]; r=np.einsum('nxa,nab,nyb->nxy',E[:,0],R,E[:,0])
    for i in range(1,J+1):
        y=b.Ylin[:b.nk,i-1]; r=y@r@np.swapaxes(y,1,2)
        if i in at: Y.append(six(R3[:,i]-np.einsum('nxa,nxy,nyb->nab',E[:,i],r,E[:,i])))
    X=np.einsum('nixa,inxy,niyb->inab',E,b.X,E); tX=np.trace(X,axis1=2,axis2=3); s=np.abs((b.mult*tX).sum(1))[1:].max()/np.abs(b.mult*tX).sum(1)[1:].max()
    ok=bool(np.isfinite(R3).all()); lo=b.low; brk=[bool(not np.isfinite(lo[:i+1]).all() or lo[:i+1].min()<-.01) for i in at]                 # "broken": not finite, or an average below -1% of the total start energy
    np.savez(f+'.tmp.npz',Y=np.array(Y),kn=b.kn,mult=b.mult,brk=brk,**(dict(X=X) if sh==0 and form=='candidate' and not early else {})); os.replace(f+'.tmp.npz',f)
    print('start',which,'d',d,'S tau0',sh,'%-18s'%form,'labels',W,'ages',J,'| finite',('no','yes')[ok],'| exchange sum %.0e'%s,('| broken by 1, 1.5 tau0: %s'%['no yes'.split()[x] for x in brk] if 'no cap' in form and not early else ''),flush=True); print('%.0f s %s'%(time.time()-t0,f),file=sys.stderr,flush=True)
def trivial(which,d,sh,W,J):
    """X_k(t) of candidate + cap at S = 0, projected across the sheared k(t), fed through dY/dt = L Y + Y L^T + P X P."""
    f=name(which,d,sh,'trivial',W,J)
    if os.path.exists(f): z=np.load(f); return z['Y']
    b=box(W); X=np.load(name(which,d,0,'candidate',W,J))['X']; A=shear(SH[sh]); nu=NU/d**2; m=4; h=T/J/m; cs=CubicSpline(np.arange(J+1)*T/J,X); Y=np.zeros((b.nk,3,3)); o=[]
    def rhs(t,Y):
        k=b.kn.copy(); k[:,1]-=SH[sh]*t*k[:,0]; k2=(k*k).sum(1)[:,None,None]; P=np.eye(3)-k[:,:,None]*k[:,None,:]/k2; L=-A+2*k[:,:,None]*(k@A)[:,None,:]/k2-nu*k2*np.eye(3); q=L@Y; return q+np.swapaxes(q,1,2)+P@cs(t)@P
    for i in range(J*m):
        t=i*h; a=rhs(t,Y); q=rhs(t+h/2,Y+h/2*a); c=rhs(t+h/2,Y+h/2*q); e=rhs(t+h,Y+h*c); Y=Y+h/6*(a+2*q+2*c+e)
        if i+1 in (J*m*2//3,J*m): o.append(six(Y))
    np.savez(f,Y=np.array(o),kn=b.kn,mult=b.mult); return np.array(o)
def jobs(which):
    for d in (1,2):
        for sh in (0,2,4):
            for form in FORMS:
                if form=='round' and sh==0: continue          # same as linear + h without shear
                for W,J in ((NET[d],48),(NET_LOW[d],48),(NET[d],72)):
                    if form=='candidate, no cap' and (W,J)!=(NET[d],48): continue
                    yield which,d,sh,form,W,J
if __name__=='__main__':
    if sys.argv[1]=='early':
        for sh in (0,4):
            for form in ('candidate','1c'):
                for J in (12,24): solve(sys.argv[2],1,sh,form,NET[1],J,1)
    elif sys.argv[1]=='plan':
        for w in ('I','II'):
            for d in (1,2):
                for j in jobs(w):
                    if j[1]==d: solve(*j)
        print('all solves saved',flush=True)
