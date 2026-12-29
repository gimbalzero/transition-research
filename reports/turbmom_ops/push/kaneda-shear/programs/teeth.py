"""Has a flow teeth? Settled exact draws beside (1) linear motion without exchange and (2) all waves equal with the draws' own energy. python teeth.py S f nu K2 draws.bin"""
import numpy as np,sys
S,f,nu,K2=map(float,sys.argv[1:5]);D=np.fromfile(sys.argv[5])[2:].reshape(-1,21)
A=np.zeros((3,3));A[0,1]=S
def rhs(k,R): q2=k@k;L=-A+2*np.outer(k,k@A)/q2-nu*q2*np.eye(3);d=L@R;return d+d.T+(f*(np.eye(3)-np.outer(k,k)/q2) if q2<=3.2 else 0)
lin={}
for x in D:
    n=np.rint(x[:3]);k=lambda t:np.array([n[0],n[1]-S*t*n[0],n[2]])          # now at n, earlier at n2 - S t n1 (t < 0)
    if n[0]==0: t0=-200.
    else:
        t0=0.
        while (k(t0-.005)@k(t0-.005))<=K2+1e-9: t0-=.005
    R=np.zeros((3,3));m=max(1,int(round(-t0/(.005 if n[0] else .02))));h=-t0/m
    for i in range(m):
        t=t0+i*h;a=rhs(k(t),R);b=rhs(k(t+h/2),R+h/2*a);c=rhs(k(t+h/2),R+h/2*b);d=rhs(k(t+h),R+h*c);R=R+h/6*(a+2*b+2*c+d)
    lin[tuple(n)]=R
Rd={tuple(np.rint(x[:3])):x[3:12].reshape(3,3) for x in D}
E=sum(np.trace(R) for R in Rd.values());u=2*sum(R[0,1] for R in Rd.values());El=sum(np.trace(R) for R in lin.values());ul=2*sum(R[0,1] for R in lin.values())
eq={k:(np.eye(3)-np.outer(k,k)/np.dot(k,k))*E/2/len(Rd) for k in Rd}
nrm=np.sqrt(sum((R**2).sum() for R in Rd.values()));dist=lambda X:np.sqrt(sum(((X[k]-Rd[k])**2).sum() for k in Rd))/nrm
ns=[k for k in Rd if np.dot(k,k)>3.2]; un=lambda X:sum(np.trace(X[k]) for k in ns)/sum(np.trace(X[k]) for k in X)
print(f"exact: energy {E:.3f} stress {u:.4f} unstirred share {un(Rd):.3f} | linear: energy {El:.3f} ({El/E-1:+.0%}) stress {ul:.4f} ({ul/u-1:+.0%}) unstirred share {un(lin):.3f} averages off by {dist(lin):.2f} | all equal, same energy: stress 0 (-100%) unstirred share {un(eq):.3f} averages off by {dist(eq):.2f}")
