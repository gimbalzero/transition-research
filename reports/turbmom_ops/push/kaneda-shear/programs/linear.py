"""Known answer: without exchange (settle way 3) every wave is linear. Own integration of dR/dt = L R + R L^T + f P (|k|^2 <= 3.2), fine steps, against the form's program.
python linear.py S f nu K2 dt T start form.bin"""
import numpy as np, sys
S,f,nu,K2,dt,T,st=map(float,sys.argv[1:8]); a=np.fromfile(sys.argv[8]); i=0; last=None
while i<len(a):
    t,n=a[i],int(a[i+1]); b=a[i+2:i+2+12*n].reshape(n,12); i+=2+12*n; last=(t,b)
t,b=last; F={tuple(np.rint(x[:3]+[0,S*t*x[0],0]).astype(int)):x[3:].reshape(3,3) for x in b}
A=np.zeros((3,3)); A[0,1]=S
def k(n,s): return np.array([n[0],n[1]-S*s*n[0],n[2]],float)
def rhs(n,s,R,on):
    q=k(n,s); q2=q@q; L=-A+2*np.outer(q,q@A)/q2-nu*q2*np.eye(3); d=L@R; return d+d.T+(CONV*f*(np.eye(3)-np.outer(q,q)/q2) if on else 0)
for CONV in (1.,):
    E=u=0; worst=0; tot=sum(np.trace(R) for R in F.values())
    for n,R0 in F.items():
        g=np.arange(0,round(t/dt)+1)*dt; q=[k(n,s)@k(n,s) for s in g]; j=next(i for i in range(len(g)) if all(x<=K2 for x in q[i:]))
        p=np.eye(3)-np.outer(k(n,g[j]),k(n,g[j]))/q[j]; R=st*p if (j==0 and q[0]<=3.2) else np.zeros((3,3)); m=20; h=dt/m
        for i in range(j,len(g)-1):
            for c in range(m):
                s=g[i]+c*h; on=k(n,s+h/2)@k(n,s+h/2)<=3.2
                a1=rhs(n,s,R,on);a2=rhs(n,s+h/2,R+h/2*a1,on);a3=rhs(n,s+h/2,R+h/2*a2,on);a4=rhs(n,s+h,R+h*a3,on);R=R+h/6*(a1+2*a2+2*a3+a4)
        E+=np.trace(R);u+=2*R[0,1];worst=max(worst,abs(R-R0).max()/tot)
    print(f"stirring x{CONV:.0f}: t {t} energy own {E:.6f} form {tot:.6f} | u1u2 own {u:.6f} form {2*sum(R[0,1] for R in F.values()):.6f} | largest miss of a wave / energy {worst:.1e}")
