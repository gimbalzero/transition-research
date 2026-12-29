"""Which memory belongs to the CUT equations? Second order in one partner pair (q,-q), linear answers inside, uniform shear U = S y, viscosity, waves that come in and leave.
Direct: the cut equations themselves, nudge at k, read along the cut transport  d psi/dt = K psi, K_nm = -i k_n.u_(n-m) for n, m, n-m all in the net. Second order by central differences in the partner's strength.
Kernel: (3)-(8) of push/next-form (first term of (7) corrected), three ways:
  trio : a coupling at time r counts only if k, q and m = k+q are all in the net at r; a wave that leaves is a loss that happens at once: jump -P_k S_q (m leaves), -P_k Z_q (q leaves)
  path : the same on the fluid's true paths (Ealhswith, version 3, for waves that stay in or out; coming in and leaving added here)
  leaky: what settle.cpp ran first (partner's loss h kept although m is out)      drop: settle.cpp's leaky = 0 (partner dropped if m is out now)"""
import numpy as np, sys
def run(S,nu,K2,k0,q0,a,T,N,only=None,read='cut',signs=(1,-1)):
    A=np.zeros((3,3));A[0,1]=S; I3=np.eye(3); w=lambda n,t:np.array([n[0],n[1]-S*t*n[0],n[2]],float)
    P=lambda k:I3-np.outer(k,k)/(k@k)
    def L(k):return -A+2*np.outer(k,k@A)/(k@k)-nu*(k@k)*I3
    h=T/N; ts=np.arange(N+1)*h
    def inn(n,j):x=w(n,ts[j]+1e-9);return 1e-9<x@x<=K2          # state on [j, j+1)
    k0,q0=np.array(k0),np.array(q0)
    lab=[tuple(s1*k0*c+s2*q0*d) for c in (0,1) for d in range(-3,4) for s1 in (1,-1) for s2 in (1,)]; lab=sorted(set(tuple(int(z) for z in x) for x in lab)-{(0,0,0)}); lab=[x for x in lab]; ix={x:i for i,x in enumerate(lab)};M=len(lab)
    alive=np.array([[inn(x,j) for x in lab] for j in range(N+1)])
    trip=[(i,p,ix[tuple(np.subtract(lab[i],lab[p]))]) for i in range(M) for p in range(M) if tuple(np.subtract(lab[i],lab[p])) in ix]
    Ti,Tp,Tq=map(np.array,zip(*trip))
    def rhs(t,u,psi,al):
        W=np.array([w(x,t) for x in lab]); on=al[Ti]&al[Tp]&al[Tq]; c=np.einsum('ij,ij->i',W[Ti],u[Tq])*on
        nl=np.zeros_like(u); np.add.at(nl,Ti,-1j*c[:,None]*u[Tp]); K=np.zeros((M,M),complex); K[Ti,Tp]=-1j*(c if read=='cut' else np.einsum('ij,ij->i',W[Ti],u[Tq]))
        du=np.zeros_like(u)
        for i in range(M):
            if al[i]: kk=W[i]; du[i]=L(kk)@u[i]+nl[i]-kk*(kk@nl[i])/(kk@kk)
        return du,K@psi
    def direct(eps,dl,v):
        u=np.zeros((M,3),complex); e0=alive[0]
        for s in (1,-1):
            u[ix[tuple(s*q0)]]+=eps*a if e0[ix[tuple(s*q0)]] else 0; u[ix[tuple(s*k0)]]+=dl*v
        psi=np.eye(M,dtype=complex); o=[]
        for j in range(N+1):
            u=u*alive[j][:,None]
            o.append((np.linalg.inv(psi)@u)[ix[tuple(k0)]])
            if j==N:break
            t=ts[j];al=alive[j]
            a1,b1=rhs(t,u,psi,al);a2,b2=rhs(t+h/2,u+h/2*a1,psi+h/2*b1,al);a3,b3=rhs(t+h/2,u+h/2*a2,psi+h/2*b2,al);a4,b4=rhs(t+h,u+h*a3,psi+h*b3,al)
            u=u+h/6*(a1+2*a2+2*a3+a4);psi=psi+h/6*(b1+2*b2+2*b3+b4)
        return np.array(o)
    def resp(eps,v): d=.01; return (direct(eps,d,v)-direct(eps,-d,v))/(2*d)
    k00=w(k0,0)
    if only is None: B0=np.linalg.svd(P(k00))[0][:,:2]
    D=[]
    for v in (B0.T if only is None else []):
        r0=resp(0,v); f=[(resp(e,v)+resp(-e,v)-2*r0)/(2*e*e) for e in (.02,.04)]; D.append(((4*f[0]-f[1])/3).real)
    D=np.array(D)                                                   # [nudge][time][3]
    # kernel with linear answers
    def Y(n):
        y=[I3.copy()]
        for j in range(N):
            t=ts[j];f=lambda t,y:L(w(n,t))@y; a1=f(t,y[-1]);a2=f(t+h/2,y[-1]+h/2*a1);a3=f(t+h/2,y[-1]+h/2*a2);a4=f(t+h,y[-1]+h*a3);y.append(y[-1]+h/6*(a1+2*a2+2*a3+a4))
        return np.array(y)
    Yk=Y(k0);W=lambda n:np.array([w(n,t) for t in ts]);kW=W(k0)
    def tw(lo,hi):                                                  # trapezoid weights on [lo,hi]
        z=np.zeros(N+1)
        if hi>lo: z[lo:hi+1]=h; z[lo]=z[hi]=h/2
        return z
    def kern(way):
        rate=np.zeros((N+1,3,3)); rate2=rate.copy(); jumps=[]
        for sg in signs:
            q=sg*q0;m=k0+q
            if not m.any(): continue
            qW,mW=W(q),W(m); Yq=Y(q)
            al=lambda n:np.array([inn(n,j) for j in range(N)]+[inn(n,N-1)]); aq=al(q); am=al(m)
            Ym=Y(m); 
            def span(x):
                i=np.flatnonzero(x[:N]); return (i[0],i[-1]+1) if len(i) else (0,0)
            (q1,q2),(m1,m2)=span(aq),span(am); a0=a if q1==0 and q2>0 else 0*a
            uq=np.array([Yq[j]@a0 for j in range(N+1)])
            lo,hi=(max(q1,m1),min(q2,m2)) if way in('trio','path') else (0,q2)
            iY=np.array([np.linalg.inv(y)@P(x) for y,x in zip(Ym,mW)]); G0=Yk   # a push at r on wave m starts across m
            def SZp(i):                                             # true paths: the path moves with q as long as q is in; u_m is fed only while all three are in
                pt=min(i,q2); ku=np.einsum('ri,ri->r',kW,uq); cum=np.concatenate([[0],np.cumsum((ku[1:]+ku[:-1])/2*h)]); sh=cum[pt]; top=min(i,hi)
                Sq=np.zeros((3,3));Zq=np.zeros((3,3)); wt=tw(lo,top); wa=tw(0,pt)
                if m1<=i<=m2:
                    for r in range(lo,top+1):
                        c=uq[r]*sh; Sq+=wt[r]*Ym[i]@iY[r]@((kW[r]@c)*I3+np.outer(c,qW[r]))@G0[r]
                if i<=q2:
                    for r in range(0,pt+1): Zq-=wa[r]*np.outer(uq[i]*cum[r],qW[r])@G0[r]
                    for r in range(lo,top+1):
                        if wt[r]==0: continue
                        j=np.einsum('s,sab,sa->b',tw(r,top),np.einsum('sab,bc->sac',Ym,iY[r]),qW); Zq-=wt[r]*np.outer(uq[i],uq[r])@(np.outer(kW[r],j)+np.outer(j,qW[r]))@G0[r]
                return Sq,Zq,sh
            def SZ(i):
                if way=='path': return SZp(i)
                top=min(i,hi); wt=tw(lo,top); ku=np.einsum('ri,ri->r',kW,uq); 
                shift=(wt*ku).sum()                                 # int k.u_q over partner's whole coupled past
                Sq=np.zeros((3,3));Zq=np.zeros((3,3)); cum=np.concatenate([[0],np.cumsum((ku[1:]+ku[:-1])/2*h)])
                if m1<=i<=m2:
                    for r in range(lo,top+1):
                        c=uq[r]*shift; Sq+=wt[r]*Ym[i]@iY[r]@((kW[r]@c)*I3+np.outer(c,qW[r]))@G0[r]
                for r in range(lo,top+1):
                    if wt[r]==0: continue
                    w2=tw(r,min(i,m2 if way=='trio' else i)); j=np.einsum('s,sab,sa->b',w2,np.einsum('sab,bc->sac',Ym,iY[r]),qW)
                    Cq=np.outer(uq[i],uq[r])
                    crt=uq[i]*(cum[r]-cum[lo])                      # c_q(r,t): shift made from s to r, partner's speed at t
                    Zq+=wt[r]*(-np.outer(crt,qW[r])-Cq@(np.outer(kW[r],j)+np.outer(j,qW[r])))@G0[r]
                return Sq,Zq,shift
            def Bw(x,k):return 2*np.outer(x,x@A)/(x@x)-nu*((x@x)-(k@k))*I3+(A.T-A)@np.outer(k,k)/(k@k)
            for i in range(N+1):
                k=kW[i];Pk=P(k)
                for tgt,side in ((rate,1),(rate2,0)):                # rate: just after t_i, rate2: just before
                    j=min(i,N-1) if side else max(i-1,0); on_m,on_q=am[j],aq[j]
                    if way=='drop' and not on_m: continue
                    if way in('leaky','drop') and not on_q: continue
                    Sq,Zq,sh=SZ(i); g=np.zeros((3,3))
                    if on_q and (on_m or way=='leaky'): pq=Pk@qW[i]; g-=2/(mW[i]@mW[i])*(k@uq[i])*sh*np.outer(pq,pq)@G0[i]
                    if way=='path' and on_q and not on_m: g-=sh*((k@uq[i])*I3+np.outer(Pk@uq[i],qW[i]))@G0[i]      # the path slides past a swirl that q doesn't carry
                    if on_m: g+=Pk@Bw(mW[i],k)@Sq
                    if on_q : g+=Pk@Bw(qW[i],k)@Zq
                    tgt[i]+=g
                if way in('trio','path') and 0<i<N:
                    if am[i-1] and not am[i]: jumps.append((i,-Pk@SZ(i)[0]))
                    if aq[i-1] and not aq[i]: jumps.append((i,-Pk@SZ(i)[1]))
        x=np.zeros((3,3));o=[x]
        for i in range(N):
            st=Yk[i+1]@np.linalg.inv(Yk[i]); x=st@(x+h/2*rate[i])+h/2*rate2[i+1]
            for (j,J) in jumps:
                if j==i+1:x=x+J
            o.append(x)
        return np.array(o)
    if only: return Yk[N]@P(k0*1.),P(w(k0,T))@kern(only)[N]@P(k0*1.)
    size=np.abs(D).max()
    res={}
    for way in ('trio','leaky','drop') if read=='cut' else ('path','leaky','trio'):
        k=kern(way); Kk=np.array([[P(kW[i])@k[i]@v for i in range(N+1)] for v in B0.T]); Dp=np.array([[P(kW[i])@D[c][i] for i in range(N+1)] for c in range(2)]); res[way]=np.abs(Kk-Dp).max()/size
    ev=[]
    for nm,n in (('q',q0),('k+q',k0+q0),('k-q',k0-q0)):
        s=[inn(n,j) for j in range(N)]; ev.append(f"{nm} {'in' if all(s) else 'out' if not any(s) else 'in until %.2f'%ts[s.index(False)] if s[0] else 'in from %.2f'%ts[s.index(True)]}")
    return size,res,'; '.join(ev)
cases=[("all in, no shear",0,.1,30,(1,0,0),(0,1,1),1.),("k+q out, no shear",0,.1,3.5,(1,1,0),(0,1,1),1.),("all in, shear",1,.05,30,(1,0,0),(0,1,1),1.),
 ("one bent wave out, n1=0",1,.05,3.5,(0,1,1),(0,0,1),1.),
 ("partner leaves",1,.05,5.9,(0,1,1),(1,-1,0),1.),("bent wave leaves later",1,.05,4.2,(0,0,1),(1,0,0),1.),("bent wave comes in",1,.05,5.2,(0,-1,1),(1,2,0),1.)]
if __name__=="__main__":
    for nm,S,nu,K2,k,q,T in cases:
        a=np.cross(q,(.3,.5,-.7)); a=a/np.linalg.norm(a)
        for N in map(int,sys.argv[1:] or [20,40]):
          for rd in ('cut','path'):
            sz,r,ev=run(S,nu,K2,k,q,a,1.9,N,read=rd); print(f"read by {rd:4s} "+f"{nm:26s} N {N:3d} second order size {sz:.3f} | miss/size "+"  ".join(f"{x} {y:.1e}" for x,y in r.items())+f" | {ev}",flush=True)
