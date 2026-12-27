"""tables for my own reading + sensitivity of f(L), f(E), f(M), f(S) to each leg's memory. sens.py SET N NU"""
import sys, numpy as np
P='/tmp/claude-0/s/114099247258/scratchpad/mirela/reports/turbmom_ops/push/memory-measured'; sys.path.insert(0,P)
import trio
from analyse import F, length, find_f
from theory import Theory, direct, OUT
s,N,nu=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); T=.48; z=np.load(P+'/set%s.npz'%s); n=z['dF'].shape[1]; t=np.linspace(0,T,n); C='LMES'
th=Theory(N,nu); K=int(th.k[-1]); r=np.arange(-K,K+1); q=(r[:,None,None]**2+r[None,:,None]**2+r[None,None]**2).ravel(); cnt=np.bincount(q[q<=th.K2],minlength=th.K2+1)
U=z['spec'].astype(float).mean(0)/np.maximum(cnt,1); U[0]=0; fine=np.linspace(0,4*T,32*(n-1)+1)
def Yof(U): return th.memory(U,fine,True)[1]
Y=Yof(U); visc=np.exp(-nu*np.arange(th.K2+1)[:,None]*t)
def slow(f,Y=Y): return visc*np.exp(-np.array([np.interp(t/fk,fine,y) for fk,y in zip(np.broadcast_to(f,len(Y)),Y)]))
def tr(G,U=U):
    a=th.tables(U,G); return np.array([direct(c,*a)[OUT[c]] for c in C])
o={'t':t}
tab=[]
for f in F: tab.append(tr(slow(f)))
o['tab']=np.array(tab); np.savez('/tmp/claude-0/s/114099247258/scratchpad/mirela_work/tab%s.npz'%s,**o)
base=o['tab'][8]; k=th.k; q1=k<2.5; q2=(k>=2.5)&(k<5); h=(k>=5)&(k<12.7)
def fs(v): return [np.exp(find_f(length(v[i],t,base[i]),np.array([length(x[i],t,base[i]) for x in o['tab']]))) for i in range(4)]
def sho(nm,v): print('%-58s'%nm,'f L M E S',' '.join('%.3f'%x for x in fs(v)),flush=True)
sho('theory',base)
for nm,m in (('Q1 leg',q1),('Q2 leg',q2)):
    for f in (.4,.77,1e3): sho('%s f=%g, others theory'%(nm,f),tr(slow(np.where(m,f,1.0))))
sho('H legs f=.77, partners theory',tr(slow(np.where(h,.77,1.0))))
sho('H legs f=.77, Q1,Q2 f=.4',tr(slow(np.where(h,.77,np.where(q1|q2,.4,1.0)))))
# energy-weighted: theory on each tenth of windows sorted by energy of Q1 waves
if s=='4':
    e=z['spec'][:,:7].sum(1); idx=np.array_split(np.argsort(e),6); acc=0
    for j in idx:
        Uj=z['spec'][j].astype(float).mean(0)/np.maximum(cnt,1); Uj[0]=0; acc=acc+tr(slow(1.0,Yof(Uj)),Uj)*len(j)
    sho('theory averaged over sixths of windows by Q1 energy',acc/84)
