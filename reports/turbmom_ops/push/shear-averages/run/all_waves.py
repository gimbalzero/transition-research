"""Second addendum, section 3: closures on ALL waves (one of k, -k; no mirror shortcut), same equations, cap, net labels 4, d = 1 and ages; joined.c unchanged, only the list of waves is longer.
1. early: candidate and 1c, S tau0 = 0 and 4, 12 and 24 ages to .125 tau0. Exchange sum, line 1e-12 twice: 'overall' = largest |sum of tr X| over the ages / largest sum of |tr X|; 'by age' = largest over the ages, first age included, of |sum of tr X| / sum of |tr X| at the same age.
2. mirror: candidate, S tau0 = 4, 48 ages to 1.5 tau0: |Y(all waves) - Y(mirror)|/|Y| at 1 and 1.5 tau0, over all waves, line 1e-6; its exchange sums are held to the same two lines.
Printed: error sizes and yes/no only. Saved outside the repository.   usage: all_waves.py START"""
import sys, itertools
from closures import *
import joined
W=NET[1]; r=range(-W,W+1); full=joined.Net([n for n in itertools.product(r,r,r) if any(n)])
def aname(which,sh,form,J): return name(which,1,sh,form,W,J,1).replace('early_','earlyall_')
def solveall(which,sh,form,TT,J,at):
    b=full; R=R0(which,1,b.kn); b.run(R,shear(SH[sh]),NU,TT,J,dead=2,nth=4,**FORMS[form]); R3=b.R3(); E=b.E[:b.nk]; rr=np.einsum('nxa,nab,nyb->nxy',E[:,0],R,E[:,0]); Y=[]
    for i in range(1,J+1):
        y=b.Ylin[:b.nk,i-1]; rr=y@rr@np.swapaxes(y,1,2)
        if i in at: Y.append(six(R3[:,i]-np.einsum('nxa,nxy,nyb->nab',E[:,i],rr,E[:,i])))
    t=b.mult*np.trace(np.einsum('nixa,inxy,niyb->inab',E,b.X,E),axis1=2,axis2=3)[1:]; g=np.abs(t.sum(1)); n=np.abs(t).sum(1); return np.array(Y),g.max()/n.max(),(g/n).max(),bool(np.isfinite(R3).all())
def to_box(Y):                                               # all-wave Y at the representatives of the mirror net
    ix={full.key(k):i for i,k in enumerate(full.kn)}; return Y[:,[ix[full.key(full.canon(k)[0])] for k in box(W).kn]]
def from_box(Yb):                                            # mirror-net Y at all waves; the mirror image has entries 13, 23 with the other sign
    ix={box(W).key(k):i for i,k in enumerate(box(W).kn)}; o=[]
    for k in full.kn: c,f=box(W).canon(k); o.append(Yb[:,ix[c]]*(np.array([1,1,-1,1,-1,1.]) if f else 1.))
    return np.stack(o,1)
def yes(*x): return 'yes' if all(x) else 'NO'
if __name__=='__main__':
    which=sys.argv[1]; good=[]
    for sh in (0,4):
        for form in ('candidate','1c'):
            for J in (12,24):
                Y,a,c,ok=solveall(which,sh,form,TAU0/8,J,[J]); m=yes(ok,a<=1e-12,c<=1e-12); good.append(m=='yes'); f=aname(which,sh,form,J); np.savez(f+'.tmp.npz',Y=to_box(Y)); os.replace(f+'.tmp.npz',f)
                print('start',which,'d 1 S tau0',sh,'%-9s'%form,'all waves',full.nk,'ages',J,'to .125 tau0 | finite',yes(ok),'| exchange sum overall %.1e, by age %.1e | both <= 1e-12: %s'%(a,c,m),flush=True)
    Y,a,c,ok=solveall(which,4,'candidate',T,48,[32,48]); Z=from_box(np.load(name(which,1,4,'candidate',W,48))['Y']); d=[np.sqrt((W6*(y-z)**2).sum()/(W6*y*y).sum()) for y,z in zip(Y,Z)]; m=yes(ok,a<=1e-12,c<=1e-12); m2=yes(max(d)<=1e-6); good+=[m=='yes',m2=='yes']
    print('start',which,'d 1 S tau0 4 candidate all waves',full.nk,'ages 48 to 1.5 tau0 | finite',yes(ok),'| exchange sum overall %.1e, by age %.1e | both <= 1e-12: %s'%(a,c,m)); print('start',which,'d 1 S tau0 4 candidate ages 48 | change of Y, all waves against mirror, at 1 and 1.5 tau0: %.1e %.1e | <= 1e-6: %s'%(*d,m2)); print('start',which,'ALL LINES MET:',yes(*good))
