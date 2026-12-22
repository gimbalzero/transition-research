# POST HOC (after S3): SSG pressure-strain, homogeneous rotating shear, P=eps; same curved-channel points
import numpy as np
from scipy.optimize import fsolve
C1,C1s,C2,C3,C3s,C4,C5=3.4,1.8,4.2,0.8,1.3,1.25,0.4
I=np.eye(3)
e=np.zeros((3,3,3))
for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]: e[i,j,k]=1; e[j,i,k]=-1
def res(x,W):
    b11,b22,b12=x; b=np.array([[b11,b12,0],[b12,b22,0],[0,0,-b11-b22]])
    R=2*(b+I/3); G=np.zeros((3,3)); G[0,1]=1; S=.5*(G+G.T)
    Wa=.5*(G-G.T); Wa[0,1]-=W; Wa[1,0]+=W
    P=-(R@G.T+G@R)
    Om=[0,0,W]
    Cor=np.array([[-2*sum(Om[m]*(e[m,k,i]*R[j,k]+e[m,k,j]*R[i,k]) for m in range(3) for k in range(3)) for j in range(3)] for i in range(3)])
    eps=-R[0,1]; II=np.sum(b*b); bS=b@S
    Pi=-(C1*eps+C1s*eps)*b+C2*eps*(b@b-II*I/3)+(C3-C3s*np.sqrt(II))*S+C4*(b@S+S@b-2/3*np.trace(bS)*I)+C5*(b@Wa.T+Wa@b.T)
    T=P+Cor+Pi-2/3*eps*I
    return [T[0,0],T[1,1],T[0,1]]
def solve(W,x0):
    x,info,ier,_=fsolve(res,x0,args=(W,),full_output=True,xtol=1e-12)
    return x,max(abs(np.array(res(x,W))))<1e-8
x0,ok=solve(0,[0.2,-0.13,-0.16]); print('W=0 b11 b22 b12',x0.round(3),ok,'s=',round(-2*x0[2],3))
out={}
for sgn in [1,-1]:
    x=x0
    for W in sgn*np.arange(0,1.01,0.002):
        xn,ok=solve(W,x); b33=-xn[0]-xn[1]
        if not ok or xn[2]>-1e-4 or min(xn[0],xn[1],b33)<-1/3-1e-6 or np.max(abs(xn-x))>0.05: print('lost at W=%.3f'%W,xn.round(3),ok); break
        x=xn; out[round(float(W),3)]=(-2*xn[2],2*(xn[1]+1/3))
ks=np.array(sorted(out)); sv=np.array([out[k][0] for k in ks]); bv=np.array([out[k][1] for k in ks])
for W in [-0.1,-0.06,-0.04,-0.02,0.1,0.33,0.49,0.52,0.6]:
    if ks.min()<=W<=ks.max(): print('W %.2f s/s0 %.2f b/b0 %.2f'%(W,np.interp(W,ks,sv)/out[0.0][0],np.interp(W,ks,bv)/out[0.0][1]))
D='/home/user/transition-research/data/'
h=np.loadtxt(D+'channel_dns/hoyas_jimenez_Re2000.prof',comments='%')
kc=.5*(h[:,3]**2+h[:,4]**2+h[:,5]**2); F=np.linspace(.2,.6,9)
sch=np.interp(F,h[:,0],np.abs(h[:,10])/np.maximum(kc,1e-12))
for R,Rn in [(3,'R3'),(6,'R6'),(10,'R10'),(20,'R20'),(40.5,'R40')]:
    a=np.loadtxt(D+f'curved_channel_dns/{Rn}_Re40000_stats_out.dat',comments='#')
    y=a[:,1];U=a[:,2];k=.5*(a[:,5]**2+a[:,6]**2+a[:,7]**2);uv=a[:,8];g=a[:,9];r=R-.5+y
    y0=y[np.where((uv[:-1]>0)&(uv[1:]<=0)&(y[:-1]>.1)&(y[:-1]<.9))[0][0]]
    for side,yy in [('convex',F*y0),('concave',1-F*(1-y0))]:
        f=lambda q:np.interp(yy,y,q)
        W=-f(U)/f(r)/f(g); s=np.abs(f(uv))/f(k)
        sm=np.where((W>=ks.min())&(W<=ks.max()),np.interp(W,ks,sv),0)/out[0.0][0]; rd=s/sch
        print(Rn,side,'DNS %.2f SSG %.2f med err %.0f%%'%(np.median(rd),np.median(sm),100*np.median(abs(sm/rd-1))))
