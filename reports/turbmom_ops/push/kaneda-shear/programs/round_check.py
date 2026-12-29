"""Kaneda's published step in round decay, from the textbook scalar form (no tensors, nothing shared with endless.cpp but the grid of sizes).
dU_k/dt = -2 nu k² U_k + 4 pi k int int_tri p q dp dq b_kpq int_0^t ds g_k g_p g_q(t,s) U_q(s) [U_p(s) - U_k(s)],   b_kpq = (p/k)(x y + z³),  x, y, z cosines of the angles opposite k, p, q
dg_k(t,s)/dt = -nu k² g_k - c eta g_k,  eta = int d3q [int_s^t U_q(s') g_q(t,s') ds'] k²(1-mu²) q²(1-mu²)/2 / |k+q|²,   c = 2 (c = 1 as printed in 2003)
python round_check.py nu dk N dt T wd [c [markov]]     markov 1: my reading of the Markovianized theory (MLRA): U at the present time t in place of U at s in both memories (the two are one when steady)"""
import numpy as np,sys
nu,dk,N,dt,T,wd=map(float,sys.argv[1:7]);c=float(sys.argv[7]) if len(sys.argv)>7 else 2.;MK=len(sys.argv)>8 and sys.argv[8]=='1';N=int(N);nt=round(T/dt);k=np.arange(1,N+1)*dk
U0=k**2*np.exp(-wd*k**2);U0/=(4*np.pi*k**2*U0*2/3).sum()*dk
K,P,Q=np.meshgrid(np.arange(1,N+1),np.arange(1,N+1),np.arange(1,N+1),indexing='ij');ok=(abs(P-Q)<=K)&(K<=P+Q);i,j,l=np.nonzero(ok);kk,p,q=k[i],k[j],k[l]
w=np.where((abs(j+1-l-1)==i+1)|(i+1==j+l+2),.5,1.)*dk*dk
x=(p*p+q*q-kk*kk)/(2*p*q);y=(kk*kk+q*q-p*p)/(2*kk*q);z=(kk*kk+p*p-q*q)/(2*kk*p);b=p/kk*(x*y+z**3);cT=4*np.pi*kk*p*q*b*w
mu=(p*p-kk*kk-q*q)/(2*kk*q);cE=2*np.pi/kk*q*p*w*kk**2*(1-mu**2)*q**2*(1-mu**2)/2/p**2        # here p = |k+q|
U=np.zeros((nt+1,N));U[0]=U0;g=np.zeros((nt+1,nt+1,N));g[0,0]=1
def rate(t):
    W=np.full(t+1,dt);W[0]=W[-1]=dt/2
    if t==0:W[:]=0
    X=np.zeros(N)
    for s in range(t+1):
        a=g[t,s];V=U[t] if MK else U[s];X+=W[s]*np.bincount(i,cT*a[i]*a[j]*a[l]*V[l]*(V[j]-V[i]),N)
    f=(U[t][None] if MK else U[:t+1])*g[t,:t+1];cum=np.zeros_like(f);
    for s in range(t-1,-1,-1):cum[s]=cum[s+1]+dt/2*(f[s]+f[s+1])
    e=np.array([np.bincount(i,cE*cum[s][l],N) for s in range(t+1)]);return X,c*e
E1=np.exp(-nu*k**2*dt);X0,e0=rate(0)
for t in range(1,nt+1):
    for ph in(0,1):
        h=dt if ph==0 else dt/2;U[t]=E1**2*(U[t-1]+h*X0)+(dt/2*X1 if ph else 0)
        g[t,:t]=E1*(g[t-1,:t]-h*e0*g[t-1,:t])-(dt/2*e1[:t]*g[t,:t] if ph else 0);g[t,t]=1;X1,e1=rate(t)
    X0,e0=X1,e1
print(f"{'MLRA (my reading)' if MK else 'LRA'}, c = {c}: <u'^2>(T) {(4*np.pi*k**2*U[nt]*2/3).sum()*dk:.6f}  v(T)v(0) {(4*np.pi*k**2*U[0]*g[nt,0]*2/3).sum()*dk:.6f}  enstrophy (sum of <u²> = 3 at the start) {(4*np.pi*k**4*U[nt]*2).sum()*dk:.2f}  sum <u²> {(4*np.pi*k**2*U[nt]*2).sum()*dk:.4f}  exchange sum {(k**2*X1).sum()/abs(k**2*X1).sum():.1e}")
