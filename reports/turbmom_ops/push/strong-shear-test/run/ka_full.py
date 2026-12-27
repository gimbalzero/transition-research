"""Known answers for C2. (a) b at fixed places against finite differences of a separate plain solver (numpy, rotation-free form) for the full equations of v, sheared, viscous.
(b) weak v: the same as given partners. (c) energy of v kept without viscosity and shear."""
from exact import *
def plain(v0,A,nu,T,n,N):
    f=np.fft.fftfreq(N,1/N); m=np.stack(np.meshgrid(f,f,f,indexing='ij')); keep=(abs(m).max(0)<=(N-1)//3); h=T/n
    def rhs(v,t):
        K=np.einsum('ba,b...->a...',expm(-A*t),m); k2=(K*K).sum(0); k2[0,0,0]=1; u=np.fft.ifftn(v,axes=(1,2,3))*N**3; o=-np.einsum('ij,j...->i...',A,v)
        for i in range(3):
            for j in range(3): o[i]-=1j*K[j]*np.fft.fftn(u[i]*u[j])/N**3
        # pressure takes out what lies along K, but K itself moves: d(K.v)/dt=0 gives the factor 2 on A v
        c=(K*o).sum(0)-(K*np.einsum('ij,j...->i...',A,v)).sum(0); return (o-K*c/k2-nu*k2*v)*keep
    out=[v0]
    v=v0
    for i in range(n): t=i*h; a=rhs(v,t);b=rhs(v+h/2*a,t+h/2);c=rhs(v+h/2*b,t+h/2);d=rhs(v+h*c,t+h); v=v+h/6*(a+2*b+2*c+d)
    return v
if __name__=="__main__":
    k=(1,0,1); W=waves(3); e=strength(k,W); rng=np.random.default_rng(9); a=amps(W,e,rng); N=16; A=shear(2.); nu=.05; T=.8
    s=Setup(k,W,A,nu,T,40,2,N,False,M=8); G,F,ed,ven=s.draw(a,mode=1,K=5); put=lambda a,b,x: None
    v0=np.zeros((3,N,N,N),complex)
    for q,z in zip(W,a): v0[(slice(None),)+tuple(q%N)]=z
    D=np.zeros((3,3),complex)
    for E in s.E:
        r=[]
        for x in (1,-1,1j,-1j):       # real nudge eps(b e^{ikx}+cc) and its quarter shift; together the complex one
            b=np.zeros_like(v0); b[(slice(None),)+tuple(np.array(k)%N)]=E*x; b[(slice(None),)+tuple(-np.array(k)%N)]=E*np.conj(x); r.append(plain(v0+1e-4*b,A,nu,T,40,N)[(slice(None),)+tuple(np.array(k)%N)])
        z=((r[0]-r[1])-1j*(r[2]-r[3]))/2/1e-4/2; D+=np.outer(z,E)
    print("(a) b at fixed places against differences of the plain solver: %.1e of %.2f"%(abs(D-F[-1]).max(),abs(D).max())); v=plain(v0,A,nu,T,40,N); print("    energy of v: %.8f against %.8f"%((abs(v)**2).sum(),ven[-1]))
    x=1e-3; g=Setup(k,W,A,nu,T,40,2,N,False,M=8); G1=g.draw(a*x,mode=1,K=5)[0]; G0=g.draw(a*x,K=5)[0]; L=g.draw(a*0,K=5)[0]; print("(b) weak v: full against given %.1e, against the change made by v %.1e"%(abs(G1-G0).max(),abs(G0-L).max()))
    s=Setup(k,W,shear(0.),0.,T,40,2,N,False,M=8); print("(c) energy",s.draw(a,mode=1,K=5)[3])
