# Judge's own full-tensor finite-S evaluation of the rates of next-form (1)-(8), endless box, all terms on. Exchange from YIK (19) form with moving waves. Nothing shared with endless.cpp.
import numpy as np,subprocess,sys
N,dk,nt,dt=7,.8,4,.15
nu=float(sys.argv[1]); exe=sys.argv[2]; iks=[int(x) for x in sys.argv[3].split(",")]; naz=8
o=subprocess.run([exe,str(nu),str(N),str(dk),str(nt),str(dt),"1","0"],capture_output=True,text=True,check=True).stdout.split("\n")
FR={};FG={}
for l in o:
    w=l.split()
    if not w: continue
    if w[0]=='R':FR[int(w[1])]=np.array(list(map(float,w[2:])))
    else:FG[int(w[1]),int(w[2])]=np.array(list(map(float,w[3:])))
def fU(k,x):return np.exp(-.3*k*(1+.4*x))*(1+.2*k)
def f1(k,x):return .7*x*np.exp(-.2*k)*np.cos(k)
def f2(k,x):return (.3+x)*np.exp(-.25*k)*np.sin(k+.5)
def fg(k,t,s):d=t-s;return np.exp(-d*d*k*(.5+.1*s)),-d*np.exp(-d*k*.6),d*d*k*np.exp(-d*k)*(1+s),-.8*d*np.exp(-.4*d*k*k/(1+k))
rng=np.random.default_rng(11);A=rng.normal(size=(3,3));A-=np.eye(3)*np.trace(A)/3;e=(A+A.T)/2;wm=(A-A.T)/2;I=np.eye(3)
u=rng.normal(size=3);u/=np.linalg.norm(u);x=np.cross(u,[1,0,0]);x/=np.linalg.norm(x);y=np.cross(u,x)
T=nt*dt
def trap(a,b):
    z=np.zeros(nt+1)
    if b>a: z[a:b+1]=dt; z[a]=z[b]=dt/2
    return z
class W:                      # one label wave: waves, G, R at all times, finite S
    def __init__(s,k0,S):
        s.k=np.array([k0-j*dt*S*(A.T@k0) for j in range(nt+1)]); n=np.linalg.norm(k0); kh=k0/n; ke=kh@e@kh
        s.P=np.array([I-np.outer(k,k)/(k@k) for k in s.k])
        s.G=np.zeros((nt+1,nt+1,3,3)); s.R=np.zeros((nt+1,3,3))
        for i in range(nt+1):
            s.R[i]=s.P[i]@(fU(n,i*dt)*I+S*(f1(n,i*dt)*e+f2(n,i*dt)*ke*I))@s.P[i]
            for j in range(i+1):
                a=fg(n,i*dt,j*dt); s.G[i,j]=s.P[i]@(a[0]*I+S*(a[1]*e+a[2]*ke*I+a[3]*wm))@s.P[j]
        s.C=np.zeros((nt+1,nt+1,3,3))
        for i in range(nt+1):
            for j in range(nt+1):
                s.C[i,j]=s.G[i,j]@s.R[j] if i>=j else (s.G[j,i]@s.R[i]).T
def Bw(w,k,S): return 2*np.outer(w,w@(S*A))/(w@w)-nu*(w@w-k@k)*I+(S*A.T-S*A)@np.outer(k,k)/(k@k)
def Pv(P,k):   # P_iab(k)=k_a P_ib + k_b P_ia
    return np.einsum('a,ib->iab',k,P)+np.einsum('b,ia->iab',k,P)
def rhs(ik,S):
    k0=ik*dk*u; K=W(k0,S); kt=K.k[nt]; Pt=K.P[nt]
    H=np.zeros((3,3)); h=np.zeros((nt+1,3,3)); src=np.zeros((nt+1,3,3))
    for im in range(1,N+1):
        for iq in range(1,N+1):
            if not abs(im-iq)<=ik<=im+iq: continue
            kk,q,m=ik*dk,iq*dk,im*dk; c=np.clip((m*m-kk*kk-q*q)/(2*kk*q),-1,1); st=np.sqrt(1-c*c)
            wt=2*np.pi/kk*q*m*dk*dk*(.5 if ik in(abs(im-iq),im+iq) else 1)/naz
            for f in np.arange(naz)*2*np.pi/naz:
                q0=q*(c*u+st*(np.cos(f)*x+np.sin(f)*y)); m0=k0+q0
                Q=W(q0,S); M=W(m0,S)
                # exchange: legs m (p) and -q  (k = p + (-q)); C is even in the wave, waves P odd
                for r in range(nt+1):
                    wr=trap(0,nt)[r]
                    if wr==0: continue
                    p_r=M.k[r]; q_r=-Q.k[r]; Pp=M.P[r]; Pq=Q.P[r]
                    Pk=Pv(Pt,kt); Gp=M.G[nt,r]; Cp=M.C[nt,r]; Gq=Q.G[nt,r]; Cq=Q.C[nt,r]; Gk=K.G[nt,r]; Ck=K.C[nt,r]
                    t1=-np.einsum('iab,cde,ac,bd,je->ij',Pk,Pv(Pp,p_r),Gp,Cq,Ck,optimize=True)
                    t2=-np.einsum('iab,cde,ac,bd,je->ij',Pk,Pv(Pq,q_r),Gq,Cp,Ck,optimize=True)
                    t3=np.einsum('iab,ecd,je,ac,bd->ij',Pk,Pv(K.P[r],K.k[r]),Gk,Cp,Cq,optimize=True)
                    # sum over p,q symmetric: each ordered pair once => half of the symmetrised first term, half the second
                    H+=wt*wr*.5*(t1+t2+t3)
                # h, S, Z
                c_t=trap(0,nt)@np.einsum('rab,rb->ra',Q.C[nt,:],K.k)      # placeholder, redone per s below
                for s in range(nt+1):
                    cqt=trap(s,nt)@np.einsum('rab,rb->ra',Q.C[nt,:],K.k)
                    Pq=Pt@Q.k[nt]
                    h[s]+=wt*2*(kt@cqt)*np.outer(Pq,Pq)/(M.k[nt]@M.k[nt])
                    Sq=np.zeros((3,3)); Zq=np.zeros((3,3))
                    wrs=trap(s,nt)
                    for r in range(s,nt+1):
                        if wrs[r]==0: continue
                        cqr=trap(s,nt)@np.einsum('rab,rb->ra',Q.C[r,:],K.k)          # c_q(t,r)
                        Sq+=wrs[r]*M.G[nt,r]@((K.k[r]@cqr)*I+np.outer(cqr,Q.k[r]))@K.G[r,s]
                        crt=trap(s,r)@np.einsum('rab,rb->ra',Q.C[nt,:],K.k)           # c_q(r,t)
                        j=trap(r,nt)@np.einsum('rba,rb->ra',M.G[:,r],Q.k)
                        Zq+=wrs[r]*(-np.outer(crt,Q.k[r])-Q.C[nt,r]@(np.outer(K.k[r],j)+np.outer(j,Q.k[r])))@K.G[r,s]
                    src[s]+=wt*Pt@(Bw(M.k[nt],kt,S)@Sq+Bw(Q.k[nt],kt,S)@Zq)
    L=-S*A+2*np.outer(kt,kt@(S*A))/(kt@kt)-nu*(kt@kt)*I
    G={s:L@K.G[nt,s]-h[s]@K.G[nt,s]+src[s] for s in range(nt)}
    return H+H.T,G,K
def proj(F1,sym):
    P=I-np.outer(u,u); B=[P@e@P,(u@e@u)*P]+([] if sym else [P@wm@P]); Mx=np.array([b.ravel() for b in B]).T
    c=np.linalg.lstsq(Mx,(P@F1@P).ravel(),rcond=None)[0]; return c,np.abs(Mx@c-(P@F1@P).ravel()).max()
P=I-np.outer(u,u); eps=1e-5
worst={}
for ik in iks:
    X0,G0,K0=rhs(ik,0.); Xp,Gp,Kp=rhs(ik,eps); Xm,Gm,Km=rhs(ik,-eps); U=fU(ik*dk,T)
    XZ=np.trace(P@X0)/2; c,res=proj((Xp-Xm)/(2*eps),1)
    mine=np.array([XZ,-2*U+c[0],4*nu*T*(ik*dk)**2*U+c[1]]); pr=FR[ik]
    print("ik",ik,"R rates mine",mine,"\n      program",pr,"\n      rel",np.abs(mine-pr)/np.abs(pr).max(),"resid",res)
    for s in range(nt):
        g0=fg(ik*dk,T,s*dt)[0]
        n0=np.trace(P@G0[s])/2/g0 + nu*(ik*dk)**2      # rate of g0 over g0, without viscosity
        n0full=np.trace(P@G0[s])/2
        def Y(S,Gd,Kw): return Kw.P[nt]@Gd[s]@Kw.P[s]-n0full*Kw.P[nt]@Kw.P[s]
        F1=(Y(eps,Gp,Kp)-Y(-eps,Gm,Km))/(2*eps)
        c,res=proj(F1,0); b=fg(ik*dk,T,s*dt)[1:]
        mine=np.array([n0full+nu*(ik*dk)**2*g0, c[0]+nu*(ik*dk)**2*b[0], c[1]+nu*(ik*dk)**2*b[1], c[2]+nu*(ik*dk)**2*b[2]]); pr=FG[ik,s]
        print("   s",s,"mine",mine,"prog",pr,"rel",(np.abs(mine-pr)/np.abs(pr).max()).max(),"resid",res)
