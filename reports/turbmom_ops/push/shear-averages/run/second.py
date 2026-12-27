"""Second code for (1)-(8) of push/next-form/page.md, typed from the page: 3x3 matrices, every wave by itself, no frames, no mirror, no flips.
Slow; for nets of a few waves. Heun steps, trapezoid sums. Trios with a leg outside the net are dropped everywhere (C3). Cap by its own route (scan + polish).
form: cand | h (S=Z=0) | onec (S=Z=0, C in h = G_q(t,r) R_q(t)) | off (h=S=Z=0) ; round_: L in G without shear. Real averages only."""
import numpy as np, itertools
from scipy.linalg import expm
from scipy.optimize import minimize_scalar
I=np.eye(3)
def capM(S,R,k):                                             # change of G: least M with M S M <= R inside the plane across k
    w,v=np.linalg.eigh(np.outer(k,k)); B=v[:,:2]; s=B.T@S@B; r=B.T@R@B; s=(s+s.T)/2; r=(r+r.T)/2
    if np.linalg.eigvalsh(r-s).min()>=0: return None
    w,v=np.linalg.eigh(r); r=(v*np.maximum(w,0))@v.T
    w,v=np.linalg.eigh(s)
    if w[0]>1e-12*w[1]:                                      # M S M = R has one positive root: S^-1/2 (S^1/2 R S^1/2)^1/2 S^-1/2
        a=(v*np.sqrt(w))@v.T; ai=(v/np.sqrt(w))@v.T; x,y=np.linalg.eigh(a@r@a); M=ai@((y*np.sqrt(np.maximum(x,0)))@y.T)@ai
        if np.linalg.eigvalsh(M)[-1]<=1+1e-12: return B@M@B.T+np.outer(k,k)/(k@k)
    f=lambda t:-(np.sqrt(max((lambda e:e@s@e)(np.array([np.cos(t),np.sin(t)])),0))-np.sqrt(max((lambda e:e@r@e)(np.array([np.cos(t),np.sin(t)])),0)))
    g=np.linspace(0,np.pi,721); i=np.argmin([f(x) for x in g]); o=minimize_scalar(f,bounds=(g[i]-.01,g[i]+.01),method='bounded',options=dict(xatol=1e-12)); e=np.array([np.cos(o.x),np.sin(o.x)])
    m=np.sqrt(max(e@r@e,0)/(e@s@e)) if -o.fun>1e-13 else 1.; return B@(np.eye(2)+(m-1)*np.outer(e,e))@B.T+np.outer(k,k)/(k@k)
def solve(waves,R0,A,nu,T,J,form='cand',cap=0,round_=0):
    n=np.array([w for w in waves],float); n=np.concatenate([n,-n]); N=len(n); ix={tuple(np.round(x,9)+0.):i for i,x in enumerate(n)}; R0=np.concatenate([R0,R0])
    pl=np.array([[ix.get(tuple(np.round(n[k]+n[q],9)+0.),-1) for q in range(N)] for k in range(N)]); neg=np.array([ix[tuple(-x+0.)] for x in n])
    dt=T/J; K=np.array([n@expm(-A*i*dt) for i in range(J+1)])   # rows k(t) = exp(-A^T t) n
    Pr=I-np.einsum('ika,ikb->ikab',K,K)/(K**2).sum(-1)[...,None,None]
    def L(k,full=1): k2=k@k; return (-A+2*np.outer(k,k@A)/k2 if full else np.outer(k,k@A)/k2)-nu*k2*I
    Lf=np.array([[L(K[i,k]) for k in range(N)] for i in range(J+1)]); Lg=np.array([[L(K[i,k],not round_) for k in range(N)] for i in range(J+1)])
    G=np.zeros((J+1,J+1,N,3,3)); C=np.zeros((J+1,J+1,N,3,3)); R=np.zeros((J+1,N,3,3)); R[0]=R0; G[0,0]=Pr[0]; C[0,0]=R0
    tr=[(k,q,pl[k,q]) for k in range(N) for q in range(N) if pl[k,q]>=0]; kk,qq,mm=map(np.array,zip(*tr))
    def B(k,w): k2=(k*k).sum(-1); w2=(w*w).sum(-1); return 2*np.einsum('na,nb->nab',w,w@A)/w2[:,None,None]-nu*(w2-k2)[:,None,None]*I+np.einsum('na,nb->nab',k@(A.T-A).T,k)/k2[:,None,None]
    def cint(i):                                             # tables for step i: C both ways round
        for j in range(i+1): C[i,j]=G[i,j]@R[j]; C[j,i]=np.swapaxes(C[i,j],-1,-2)
    def rhsG(i):                                             # dG(t_i,s_j)/dt for all j <= i
        out=np.zeros((i+1,N,3,3)); k,q,m=K[i][kk],K[i][qq],K[i][mm]; m2=(m*m).sum(-1); Pq=np.einsum('nab,nb->na',Pr[i][kk],q); Bm,Bq=B(k,m),B(k,q)
        Cp=np.einsum('jqab,qbc->jqac',G[i,:i+1],R[i]) if form=='onec' else C[i,:i+1]
        jv=np.zeros((i+1,len(kk),3))                         # j(r) = int_r^t dr1 G_m(r1,r)^T q(r1)
        for r in range(i):
            w=np.full(i-r+1,dt); w[[0,-1]]=dt/2; jv[r]=np.einsum('x,xnba,xnb->na',w,G[r:i+1,r][:,mm],K[r:i+1][:,qq])
        for j in range(i+1):
            out[j]=Lg[i]@G[i,j]
            if j==i or form=='off': continue
            w=np.full(i-j+1,dt); w[[0,-1]]=dt/2; rr=range(j,i+1)
            ctt=np.einsum('x,xnab,xnb->na',w,Cp[j:i+1][:,qq],K[j:i+1][:,kk]); h=2*np.einsum('n,na,nb->nab',(k*ctt).sum(-1)/m2,Pq,Pq); a=np.zeros((N,3,3)); np.add.at(a,kk,h); out[j]-=a@G[i,j]
            if form!='cand': continue
            S=np.zeros((len(kk),3,3)); Z=np.zeros_like(S)
            for x,r in enumerate(rr):
                kr,qr=K[r][kk],K[r][qq]; Gk=G[r,j][kk]
                c1=np.einsum('x,xnab,xnb->na',w,C[r,j:i+1][:,qq],K[j:i+1][:,kk])            # c_q(t,r)
                v=np.full(r-j+1,dt); v[[0,-1]]=dt/2
                if r==j: v[:]=0
                c2=np.einsum('x,xnab,xnb->na',v,C[i,j:r+1][:,qq],K[j:r+1][:,kk])            # c_q(r,t)
                S+=w[x]*G[i,r][mm]@(((kr*c1).sum(-1))[:,None,None]*I+np.einsum('na,nb->nab',c1,qr))@Gk
                Z+=w[x]*(np.einsum('na,nb->nab',c2,qr)-C[i,r][qq]@(np.einsum('na,nb->nab',kr,jv[r])+np.einsum('na,nb->nab',jv[r],qr)))@Gk
            a=np.zeros((N,3,3)); np.add.at(a,kk,Bm@S+Bq@Z); out[j]+=Pr[i]@a
        return out
    def V(i,k):  return .5*(np.einsum('nab,nc->nabc',Pr[i][k],K[i][k])+np.einsum('nac,nb->nabc',Pr[i][k],K[i][k]))   # du_k = -i V_abc u_p,b u_q,c
    def X(i):                                                # k = p + q ; here p = -q', q = m : du_k/dt = -i V u_p u_q
        p,q=neg[qq],mm; w=np.full(i+1,dt); w[[0,-1]]=dt/2; Vk=V(i,kk); o=np.zeros((len(kk),3,3))
        if i==0: return np.zeros((N,3,3))
        for r in range(i+1):
            o+=w[r]*(2*np.einsum('nabc,nbd,nce,nfde,ngf->nag',Vk,C[i,r][p],C[i,r][q],V(r,kk),G[i,r][kk],optimize=True)
                    -4*np.einsum('nabc,nbf,nfde,ngd,nce->nag',Vk,G[i,r][p],V(r,p),C[i,r][kk],C[i,r][q],optimize=True))
        a=np.zeros((N,3,3)); np.add.at(a,kk,o); return a+np.swapaxes(a,-1,-2)
    def LR(i): return Lf[i]@R[i]+np.swapaxes(Lf[i]@R[i],-1,-2)
    XX=[X(0)]
    for i in range(1,J+1):
        r0=LR(i-1)+XX[-1]; g0=rhsG(i-1); R[i]=R[i-1]+dt*r0; G[i,:i]=G[i-1,:i]+dt*g0; G[i,i]=Pr[i]
        for ev in range(3):
            if ev: R[i]=R[i-1]+dt/2*(r0+r1); G[i,:i]=G[i-1,:i]+dt/2*(g0+g1[:i])
            R[i]=Pr[i]@R[i]@Pr[i]
            for j in range(i):
                G[i,j]=Pr[i]@G[i,j]
                if cap:
                    for k in range(N):
                        M=capM(G[i,j,k]@R[j,k]@G[i,j,k].T,R[i,k],K[i,k])
                        if M is not None: G[i,j,k]=M@G[i,j,k]
            cint(i); Xi=X(i); r1=LR(i)+Xi; g1=rhsG(i)
        XX.append(Xi)
    return R[:,:N//2],G[:,0,:N//2],np.array(XX)[:,:N//2]
