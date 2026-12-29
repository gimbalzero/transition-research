"""Known answer from outside: the weak-shear equations of Yoshida, Ishihara & Kaneda (2003), Phys. Fluids 15, 2385, eqs (14)-(24), typed from the printed page, against endless.cpp's rates
with our extra terms off (viscosity 0, no scattered part, waves unmoved inside the exchange). Made-up smooth functions, a random gradient, a random direction of k. Same nodes in size and time, so agreement must be to rounding.
(23) is taken with a factor c: c = 1 as printed, c = 2 as our record finds (first_principles/lineD_theory/Q2_factor_of_two.md).   python endless_outside.py endless_test_binary"""
import numpy as np,subprocess,sys
N,dk,nt,dt=7,.8,4,.15; o=subprocess.run([sys.argv[1],"0",str(N),str(dk),str(nt),str(dt),"0","2"],capture_output=True,text=True,check=True).stdout.split("\n")
FR={};FG={}
for l in o:
    w=l.split()
    if not w: continue
    if w[0]=='R':FR[int(w[1])]=np.array(list(map(float,w[2:])))
    else:FG[int(w[1]),int(w[2])]=np.array(list(map(float,w[3:])))
rng=np.random.default_rng(5);A=rng.normal(size=(3,3));A-=np.eye(3)*np.trace(A)/3;e=(A+A.T)/2;w=(A-A.T)/2;I=np.eye(3);h=1e-5
def fU(k,x):return np.exp(-.3*k*(1+.4*x))*(1+.2*k)
def f1(k,x):return .7*x*np.exp(-.2*k)*np.cos(k)
def f2(k,x):return (.3+x)*np.exp(-.25*k)*np.sin(k+.5)
def fg(k,t,s):d=t-s;return np.exp(-d*d*k*(.5+.1*s)),-d*np.exp(-d*k*.6),d*d*k*np.exp(-d*k)*(1+s),-.8*d*np.exp(-.4*d*k*k/(1+k))
def P(k):return I-np.outer(k,k)/(k@k)
def Q1(k,s,S):n=np.linalg.norm(k);p=P(k);ke=k@e@k/n**2;return p*fU(n,s)+S*(f1(n,s)*p@e@p+f2(n,s)*ke*p)                       # (45)
def G(k,t,s,S):n=np.linalg.norm(k);p=P(k);ke=k@e@k/n**2;a=fg(n,t,s);return p*a[0]+S*(a[1]*p@e@p+a[2]*ke*p+a[3]*p@w@p)          # (46)
def Q(k,t,s,S):return G(k,t,s,S)@Q1(k,s,S)                                                                                       # (25)
def P3(k):p=P(k);return np.einsum('m,in->imn',k,p)+np.einsum('n,im->imn',k,p)
T=nt*dt; tw=[dt/2 if j in(0,nt) else dt for j in range(nt+1)]
u=rng.normal(size=3);u/=np.linalg.norm(u);x=np.cross(u,[1,0,0]);x/=np.linalg.norm(x);y=np.cross(u,x)
def D(ik,S):                                                                                                                      # (18),(19)
    k=ik*dk*u;H=np.zeros((3,3));Pk=P3(k)
    for ip in range(1,N+1):
        for iq in range(1,N+1):
            if not abs(ip-iq)<=ik<=ip+iq: continue
            pm,qm,kk=ip*dk,iq*dk,ik*dk;wt=2*np.pi/kk*pm*qm*dk*dk*(.5 if ik in(abs(ip-iq),ip+iq) else 1);ct=(kk**2+pm**2-qm**2)/(2*kk*pm);st=np.sqrt(max(0,1-ct*ct))
            for f in np.arange(8)*np.pi/4:
                p=pm*(ct*u+st*(np.cos(f)*x+np.sin(f)*y));q=k-p;Pp=P3(p)
                for j in range(nt+1):
                    s=j*dt;Gp=G(p,T,s,S);Qq=Q(q,T,s,S);Qk=Q(-k,T,s,S);Gk=G(-k,T,s,S);Qp=Q(p,T,s,S)
                    H+=wt/8*tw[j]*(-np.einsum('iab,cde,ac,bd,je->ij',Pk,Pp,Gp,Qq,Qk)+.5*np.einsum('iab,ecd,je,ac,bd->ij',Pk,Pk,Gk,Qp,Qq))
    return H+H.T
def K(ik,S):k=u;q=Q1(ik*dk*u,T,S);kk=np.outer(k,k);m=-(P(k)-kk)@(S*A)@q;return m+m.T                                             # (20) without k d/dk, which only relabels moving waves
def JL(ik,js,S,c):                                                                                                                # (23),(24)
    k=ik*dk*u;J=np.zeros((3,3));s0=js*dt;Gs=G(k,T,s0,S)
    for ip in range(1,N+1):
        for iq in range(1,N+1):
            if not abs(ip-iq)<=ik<=ip+iq: continue
            pm,qm,kk=ip*dk,iq*dk,ik*dk;wt=2*np.pi/kk*pm*qm*dk*dk*(.5 if ik in(abs(ip-iq),ip+iq) else 1);ct=(kk**2+pm**2-qm**2)/(2*kk*pm);st=np.sqrt(max(0,1-ct*ct))
            for f in np.arange(8)*np.pi/4:
                p=pm*(ct*u+st*(np.cos(f)*x+np.sin(f)*y));q=k-p
                Qs=sum((dt/2 if j in(js,nt) else dt)*Q(-q,T,j*dt,S) for j in range(js,nt+1))
                J-=c*wt/8*np.outer(P(k)@p,p@Gs)*(p@Qs@k)/(p@p)
    return J-P(k)@(S*A)@Gs
def parts(F,sym):                                                                                                                 # functions out of a tensor function of S
    F0=(F(h)+F(-h))/2;F1=(F(h)-F(-h))/(2*h);p=P(u);z=np.trace(F0)/2;B=[p@e@p,(u@e@u)*p]+([] if sym else [p@w@p]);M=np.array([b.ravel() for b in B]).T;c,r,_,_=np.linalg.lstsq(M,(p@F1@p).ravel(),rcond=None)
    return np.concatenate([[z],c]),np.abs(M@c-(p@F1@p).ravel()).max()
wR=wJ1=wJ2=wf=0
for ik in (1,3,6):
    a,r=parts(lambda S:D(ik,S)+K(ik,S),1);wR=max(wR,np.abs(a-FR[ik]).max()/np.abs(FR[ik]).max());wf=max(wf,r/np.abs(a).max());print("R rates, wave",ik,"published",a,"program",FR[ik])
    for js in (0,2):
        b,r=parts(lambda S:JL(ik,js,S,2.),0);b1,_=parts(lambda S:JL(ik,js,S,1.),0);f=FG[ik,js];wJ2=max(wJ2,np.abs(b-f).max()/np.abs(f).max());wJ1=max(wJ1,np.abs(b1-f).max()/np.abs(f).max());wf=max(wf,r/np.abs(b).max())
print(f"largest relative difference: averages (14),(18)-(20) {wR:.1e} | memory (16),(23),(24): with the factor 2 {wJ2:.1e}, as printed {wJ1:.1e} | part not covered by the two and three functions {wf:.1e}")
