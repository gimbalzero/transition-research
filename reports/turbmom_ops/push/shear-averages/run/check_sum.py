"""Why is the exchange sum of start II's short-age closures 2e-12? Closures only, candidate, d = 1. Error sizes only.
a: |sum over waves of tr X|, largest over the ages, over the largest sum of |tr X| (the measure used in closures.py);
b: the same rounding over the size of what cancels: sum over waves of |X| (all entries); c: sum of |tr X| over sum of |X| (how much of X is trace, at its largest)
usage: check_sum.py"""
from closures import *
for which in ('I','II'):
    for sh in (0,4):
        for TT,J,nm in ((TAU0/8,12,'.125 tau0'),(TAU0/8,24,'.125 tau0'),(T,48,'1.5 tau0')):
            b=box(NET[1]); b.run(R0(which,1,b.kn),shear(SH[sh]),NU,TT,J,dead=2,nth=4,**FORMS['candidate'])
            E=b.E[:b.nk]; X=np.einsum('nixa,inxy,niyb->inab',E,b.X,E)[1:]; t=b.mult*np.trace(X,axis1=2,axis2=3); g=np.abs(t.sum(1)); n=np.abs(t).sum(1); a=(b.mult[:,None,None]*np.abs(X)).sum((1,2,3))
            print('start',which,'S tau0',sh,'to',nm,'ages',J,'| a %.1e'%(g.max()/n.max()),'worst age %d'%(g.argmax()+1),'| b %.1e'%(g.max()/a.max()),'| c %.1e'%(n.max()/a.max()),flush=True)
