"""Is the exchange sum of the short-age closures rounding? Closures only, d = 1, to .125 tau0; error sizes only, nothing changed in joined.c.
The same program is built from joined.c with every double replaced by an 80-bit long double (19 digits instead of 16; replacements below) and fed the same inputs.
sum: as in closures.py, |sum of tr X| (largest over the ages) over the largest sum of |tr X|; 'long sum' = the double program's X added up in long double.
mirror: waves with n3 = 0 are their own mirror image, so their R13, R23 are zero in exact arithmetic; printed is the largest of them over the largest entry of R.
gap: largest difference of R between the two programs over the largest entry of R.   usage: check_long.py"""
import re, subprocess, ctypes, numpy as np, joined
from closures import *
LD=np.longdouble; src=open(joined.HERE+'/joined.c').read(); t=re.sub(r'\bdouble\b','long double',src)
for a,b in ((r'\bsqrt\(','sqrtl('),(r'\bfabs\(','fabsl('),(r'\bfmax\(','fmaxl('),(r'\bcos\(','cosl('),(r'\bsin\(','sinl('),(r'M_PI\b','M_PIl')): t=re.sub(a,b,t)
def rep(a,b,n):
    global t; assert t.count(a)==n,(a,t.count(a)); t=t.replace(a,b)
rep('memcpy(o,E,48)','memcpy(o,E,96)',1); rep('memcpy(Ek,EE(k,i),48)','memcpy(Ek,EE(k,i),96)',1); rep('memcpy(b,a,32)','memcpy(b,a,64)',1); rep('memcpy(B+4,Bq,32)','memcpy(B+4,Bq,64)',1)
rep('(size_t)(n)*8+63','(size_t)(n)*16+63',1); rep('6*Jp*8)','6*Jp*16)',1); rep('16*row*8)','16*row*16)',2); rep('16*3*(size_t)Jp*8)','16*3*(size_t)Jp*16)',2); rep('16*6*(size_t)Jp*8)','16*6*(size_t)Jp*16)',2); rep('(size_t)16*nw*8*8)','(size_t)16*nw*8*16)',1)
f=joined.TMP+'/long.c'; open(f,'w').write('#define _GNU_SOURCE\n'+t); subprocess.check_call(['gcc','-O2','-march=native','-fopenmp','-shared','-fPIC','-w',f,'-o',joined.TMP+'/long.so','-lm']); FL=ctypes.CDLL(joined.TMP+'/long.so'); FD=joined.F
FL.solve.argtypes=[ctypes.c_int]*4+[ctypes.c_longdouble]*2+[ctypes.c_void_p]*17+[ctypes.c_int]
class Long:                                                  # takes the arrays Net.run hands over, solves in long double, hands back X in long double as well
    def solve(s,nk,nr,nw,J,dt,nu,*a):
        p=list(a); nth=p.pop(); J1=J+1; size={0:9,1:3*nk,2:3*nw,8:9*J1,9:6*nr*J1,10:4*nr*J,11:4*nr*J,12:4*nk*J1,13:4*nk*J1,14:4*nk*J1}; assert len(p)==17
        w=[np.ctypeslib.as_array(x,(size[i],)).astype(LD) if i in size else x for i,x in enumerate(p)]
        FL.solve(nk,nr,nw,J,LD(dt.value),LD(nu.value),*(x.ctypes.data if i in size else ctypes.cast(x,ctypes.c_void_p) for i,x in enumerate(w)),nth); s.X=w[13].reshape(J1,nk,2,2)
        for i in (12,13,14): np.ctypeslib.as_array(p[i],(size[i],))[:]=w[i]
b=box(NET[1]); flat=np.abs(b.kn[:,2])<1e-9
def one(which,sh,form,J,long):
    L=Long(); joined.F=L if long else FD; b.run(R0(which,1,b.kn),shear(SH[sh]),NU,TAU0/8,J,dead=2,nth=4,**FORMS[form]); joined.F=FD
    def m(X): v=b.mult.astype(X.dtype)*np.trace(X,axis1=2,axis2=3)[1:]; return float(np.abs(v.sum(1)).max()/np.abs(v).sum(1).max())
    R=b.R3(); return m(L.X if long else b.X),m(b.X.astype(LD)),np.abs(R[flat][:,:,:2,2]).max()/np.abs(R).max(),b.R.copy()
if __name__=='__main__':
    for which,sh in (('II',4),('II',0),('I',4)):
        for form in ('candidate','1c','candidate, no cap'):
            for J in (6,12,24,48):
                a,l,mi,R=one(which,sh,form,J,0); A,_,Mi,RL=one(which,sh,form,J,1)
                print('start',which,'S tau0',sh,'%-17s'%form,'ages %2d'%J,'| double: sum %.1e, long sum %.1e, mirror %.1e | long double: sum %.1e, mirror %.1e | gap %.1e'%(a,l,mi,A,Mi,np.abs(R-RL).max()/np.abs(R).max()),flush=True)
