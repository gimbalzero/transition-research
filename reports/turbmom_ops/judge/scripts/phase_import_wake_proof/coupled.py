# Independent inviscid Taylor recursion with exact phase-charge bookkeeping.
from fractions import Fraction as Fr
import itertools
kv=[(1,1,0),(-1,0,1),(0,1,1),(1,-1,0)]   # p,q,r,s
av=[(2,-2,-1),(0,3,0),(1,-2,2),(2,2,-1)]
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sc(c,a): return tuple(c*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def K(h): 
    v=(0,0,0)
    for i,hi in enumerate(h): v=add(v,sc(hi,kv[i]))
    return v
def proj(k,u):
    kk=dot(k,k); return tuple(u[i]-Fr(dot(k,u),kk)*k[i] for i in range(3))
def taylor(A,nmax,galerkin=False):
    # R[n][h] real vectors; c_{h,n}=(-i)^n R
    allowed=set()
    for i in range(4):
        allowed.add(kv[i]); allowed.add(sc(-1,kv[i]))
    R=[{}]
    for i in range(4):
        e=[0]*4; e[i]=1; R[0][tuple(e)]=sc(Fr(A[i]),av[i])
        e[i]=-1; R[0][tuple(e)]=sc(Fr(A[i]),av[i])
    for n in range(1,nmax+1):
        new={}
        for j in range(n):
            for g,cg in R[j].items():
                for l,cl in R[n-1-j].items():
                    h=tuple(x+y for x,y in zip(g,l)); k=K(h)
                    if k==(0,0,0): continue
                    if galerkin and k not in allowed: continue
                    w=proj(k,sc(dot(k,cg),cl))
                    new[h]=add(new.get(h,(0,0,0)),w)
        R.append({h:sc(Fr(1,n),v) for h,v in new.items() if any(v)})
    return R
P=[(1,0,0,0),(0,1,0,0),(0,0,1,0)]
def Tcoef(R,order):
    # T=Im E[(ap.u_p)(aq.u_q)conj(ar.u_r)]/81 ; coefficient of t^order
    tot=Fr(0)
    for i in range(order+1):
        for j in range(order+1-i):
            k=order-i-j
            for h1,c1 in R[i].items():
                if K(h1)!=kv[0]: continue
                for h2,c2 in R[j].items():
                    if K(h2)!=kv[1]: continue
                    h3=tuple(x+y for x,y in zip(h1,h2))
                    if h3 in R[k]:
                        val=dot(av[0],c1)*dot(av[1],c2)*dot(av[2],R[k][h3])
                        # (-i)^i(-i)^j (i)^k ; imaginary part
                        z=(-1j)**i*(-1j)**j*(1j)**k
                        tot+=val*Fr(round(z.imag))
    return tot/81
# T'(0) quadratic form
for A in [(1,1,0,0),(0,1,1,0),(1,0,1,0)]:
    R=taylor(A,1); print('T1 basis',A,Tcoef(R,1))
for m in [Fr(0),Fr(1),Fr(7,5),Fr(3,2),Fr(2)]:
    R=taylor((1,1,1,m),3); RG=taylor((1,1,1,m),3,True)
    print('m',m,'T1',Tcoef(R,1),'T3 full',Tcoef(R,3),float(Tcoef(R,3)),'galerkin',Tcoef(RG,3), 'check 440-222m2',440-222*m*m)
# ensembles I, II: T'(0) and stress t^2 coefficient
def Scoef(R,order):
    tot=Fr(0)
    for i in range(order+1):
        j=order-i
        for h,c in R[i].items():
            if h in R[j]:
                d=R[j][h]
                z=(-1j)**i*(1j)**j
                tot+=c[0]*d[1]*Fr(round(z.real))
    return tot
for name,ens in [('I',[(2,2,1,1),(1,1,2,2)]),('II',[(2,1,2,1),(1,2,1,2)])]:
    t1=sum(Tcoef(taylor(A,1),1) for A in ens)/2
    s0=sum(Scoef(taylor(A,0),0) for A in ens)/2
    s2=sum(Scoef(taylor(A,2),2) for A in ens)/2
    s1=sum(Scoef(taylor(A,1),1) for A in ens)/2
    print(name,'T1',t1,'S0',s0,'S1',s1,'S2',s2)
