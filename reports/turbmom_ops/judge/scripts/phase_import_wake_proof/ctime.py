# Degree (epsilon) expansion with heat factors, nu=1, exact phase charges; numerical time integration.
import numpy as np
from scipy.integrate import solve_ivp
kv=np.array([(1,1,0),(-1,0,1),(0,1,1),(1,-1,0)],float)
av=np.array([(2,-2,-1),(0,3,0),(1,-2,2),(2,2,-1)],float)
allowed={tuple(s*kv[i]) for i in range(4) for s in (1,-1)}
def build(A,galerkin,maxdeg=4):
    # charge sets per degree
    sets=[None,[]]
    for i in range(4):
        for sgn in (1,-1):
            e=[0]*4; e[i]=sgn; sets[1].append(tuple(e))
    pairs={}
    for n in range(2,maxdeg+1):
        S=set(); pl=[]
        for n1 in range(1,n):
            n2=n-n1
            for g in sets[n1]:
                for l in sets[n2]:
                    h=tuple(a+b for a,b in zip(g,l)); k=tuple(np.array(h)@kv)
                    if k==(0,0,0): continue
                    if galerkin and k not in allowed: continue
                    S.add(h); pl.append((n1,g,n2,l,h))
        sets.append(sorted(S)); pairs[n]=pl
    idx={n:{h:i for i,h in enumerate(sets[n])} for n in range(1,maxdeg+1)}
    Kv={n:np.array([np.array(h)@kv for h in sets[n]]) for n in range(1,maxdeg+1)}
    # precompile pair lists as index arrays
    comp={}
    for n,pl in pairs.items():
        comp[n]=[(n1,idx[n1][g],n2,idx[n2][l],idx[n][h]) for (n1,g,n2,l,h) in pl]
    c0=np.zeros((len(sets[1]),3),complex)
    for j,h in enumerate(sets[1]):
        i=int(np.argmax(np.abs(h))); c0[j]=A[i]*av[i]
    sizes=[len(sets[n]) for n in range(1,maxdeg+1)]
    def unpack(y):
        out={}; o=0
        for n in range(1,maxdeg+1):
            m=sizes[n-1]*3; out[n]=y[o:o+m].reshape(-1,3); o+=m
        return out
    def rhs(t,y):
        U=unpack(y); dy=[]
        for n in range(1,maxdeg+1):
            k=Kv[n]; k2=(k*k).sum(1)
            d=-k2[:,None]*U[n]
            if n>=2:
                acc=np.zeros_like(U[n])
                for (n1,i1,n2,i2,io) in comp[n]:
                    kk=k[io]; cg=U[n1][i1]; cl=U[n2][i2]
                    w=np.dot(kk,cg)*cl; w=w-kk*np.dot(kk,w)/np.dot(kk,kk)
                    acc[io]+=-1j*w
                d=d+acc
            dy.append(d.reshape(-1))
        return np.concatenate(dy)
    y0=np.concatenate([c0.reshape(-1)]+[np.zeros(s*3,complex) for s in sizes[1:]])
    return sets,unpack,rhs,y0
def T_at(sets,U,degtot):
    tot=0
    for n1 in range(1,degtot):
        for n2 in range(1,degtot-n1):
            n3=degtot-n1-n2
            if n3<1: continue
            d3={h:i for i,h in enumerate(sets[n3])}
            for i1,h1 in enumerate(sets[n1]):
                if tuple(np.array(h1)@kv)!=tuple(kv[0]): continue
                for i2,h2 in enumerate(sets[n2]):
                    if tuple(np.array(h2)@kv)!=tuple(kv[1]): continue
                    h3=tuple(a+b for a,b in zip(h1,h2))
                    if h3 in d3:
                        tot+=(av[0]@U[n1][i1])*(av[1]@U[n2][i2])*np.conj(av[2]@U[n3][d3[h3]])
    return tot.imag/81
C=lambda t:(727/48)*np.exp(-6*t)-(667/8)*np.exp(-8*t)+(1881/32+981*t/8)*np.exp(-10*t)+(-119/6+61*t-27*t*t)*np.exp(-12*t)+(937/32)*np.exp(-14*t)
CR=lambda t:20*np.exp(-6*t)*(1-np.exp(-2*t))**3
times=[0.05,0.2,0.223,0.224,0.5,1.0,2.0]
for gal in ():
    sets,unpack,rhs,y0=build([1,1,1,1.5],gal)
    sol=solve_ivp(lambda t,y: rhs(t,y.view(complex)).view(float) ,[0,2.0],y0.view(float),t_eval=times,rtol=1e-11,atol=1e-14,method='DOP853')
    for j,t in enumerate(times):
        U=unpack(sol.y[:,j].view(complex))
        print('galerkin' if gal else 'full', t, 'eps4',T_at(sets,U,4),'eps6',T_at(sets,U,6), 'formula', CR(t) if gal else C(t))
# imbalance: amplitudes (1+d,1,1,1.5) eps4 term
for d in [0.01,0.1]:
    sets,unpack,rhs,y0=build([1+d,1,1,1.5],False,maxdeg=2)
    sol=solve_ivp(lambda t,y: rhs(t,y.view(complex)).view(float) ,[0,1.0],y0.view(float),t_eval=[0.001,0.1,1.0],rtol=1e-11,atol=1e-14,method='DOP853')
    for j,t in enumerate([0.001,0.1,1.0]):
        U=unpack(np.ascontiguousarray(sol.y[:,j]).view(complex)); print('imbalance d',d,'t',t,'eps4 term',T_at(sets,U,4), ' 30XY-18YZ-12XZ times t approx', (30*(1+d)**2-18-12*(1+d)**2)*t)
