"""The most disordered law with the flow's own averages of two, three and four, expanded about strangers.  Settled, weak exchange c -> 0, leading order. The log of its density has the quartic part ( F(u,u,u,u) - 3 sum_m T_m(u,u)^2 ) / 24, energies scaled to 1;
positive in some direction: the EXPANSION about strangers can't be normalised. That does not show the law is missing (judge; page.md section 5). Made-up nets that keep energy, unequal losses, all swirls stirred. The averages are checked against draws first."""
import numpy as np,itertools
rng=np.random.default_rng(3)
def net(n,trios):
    A=np.zeros((n,n,n))
    for i,j,k in trios:
        x=rng.normal(size=3);x-=x.mean()
        for l,(a,b,c) in enumerate(((i,j,k),(j,k,i),(k,i,j))): A[a,b,c]+=x[l]/2;A[a,c,b]+=x[l]/2
    return A
def low(A,lam,R):                              # du = -lam u + A(u,u) + stirring; leading order in A
    S=2*np.einsum('ajk,j,k->ajk',A,R,R);N=lam[:,None,None]+lam[None,:,None]+lam[None,None,:];T=(S+np.transpose(S,(1,0,2))+np.transpose(S,(1,2,0)))/N
    x=2*np.einsum('abk,b,kcd->abcd',A,R,T);G=x+np.transpose(x,(0,2,1,3))+np.transpose(x,(0,3,2,1));F=sum(np.moveaxis(G,0,l) for l in range(4))/(N[...,None]+lam);return T,F
def top(T,F,R):
    s=R**-.5;t=np.einsum('abc,a,b,c->abc',T,s,s,s);H=np.einsum('abcd,a,b,c,d->abcd',F,s,s,s,s);H=H-np.einsum('mab,mcd->abcd',t,t)-np.einsum('mac,mbd->abcd',t,t)-np.einsum('mad,mbc->abcd',t,t)
    n=len(R);M=H.reshape(n*n,n*n);sh=np.abs(np.linalg.eigvalsh(M)).max()*1.5;U=rng.normal(size=(200,n));U/=np.linalg.norm(U,axis=1)[:,None]
    for _ in range(1500): V=np.einsum('ij,ik->ijk',U,U).reshape(200,-1);U=np.einsum('iab,ib->ia',(V@M).reshape(200,n,n),U)+sh*U;U/=np.linalg.norm(U,axis=1)[:,None]
    V=np.einsum('ij,ik->ijk',U,U).reshape(200,-1);return ((V@M)*V).sum(1).max(),np.abs(H).max()
def draws(A,lam,R,c,m=400000,dt=.02,T=14.):    # pairs' R is held through the stirring only at leading order: read T and F at small c
    n=len(R);u=rng.normal(size=(m,n))*R**.5;Q=(2*lam*R*dt)**.5;B=c*A.reshape(n,-1)
    f=lambda u:-lam*u+np.einsum('ij,ik->ijk',u,u).reshape(m,-1)@B.T
    for _ in range(int(T/dt)): k=f(u);v=u+dt*k;u=u+dt/2*(k+f(v))+Q*rng.normal(size=u.shape)
    return u-u.mean(0)
A=net(5,[(0,1,2),(0,3,4)]);lam=np.array([1.,.7,1.5,.9,1.2]);R=np.array([1.,.8,1.3,.6,1.1]);T0,F0=low(A,lam,R);c=.3;u=draws(A,lam,R,c);C=u.T@u/len(u)
i=max(itertools.combinations(range(5),3),key=lambda i:abs(T0[i]));p=u[:,i[0]]*u[:,i[1]]*u[:,i[2]];print(f"check by draws, trio {i}: hand {c*T0[i]:+.4f}, draws {p.mean():+.4f} +- {p.std()/len(p)**.5:.4f}")
for i in((1,2,3,4),(0,0,1,1)): p=np.prod(u[:,i],axis=1);g=C[i[0],i[1]]*C[i[2],i[3]]+C[i[0],i[2]]*C[i[1],i[3]]+C[i[0],i[3]]*C[i[1],i[2]];print(f"foursome {i}: hand {c*c*F0[i]:+.4f}, draws {p.mean()-g:+.4f} +- {p.std()/len(p)**.5:.4f}")
for nm,n,tr in(("one trio",3,[(0,1,2)]),("two trios sharing one swirl",5,[(0,1,2),(0,3,4)]),("nets of six, ten trios",6,None),("nets of ten, sixty trios",10,60)):
    r=[]
    for z in range(20):
        al=list(itertools.combinations(range(n),3));t=tr if isinstance(tr,list) else [al[i] for i in rng.choice(len(al),tr or 10,replace=False)]
        A=net(n,t);lam=np.exp(rng.normal(size=n)*.5);R=np.exp(rng.normal(size=n)*.7);b,h=top(*low(A,lam,R),R);r.append(b/h)
    print(f"{nm}: {sum(x>1e-6 for x in r)} of 20 nets have a positive direction in the expanded exponent; largest quartic part over its largest entry: {min(r):+.3f} to {max(r):+.3f}")
