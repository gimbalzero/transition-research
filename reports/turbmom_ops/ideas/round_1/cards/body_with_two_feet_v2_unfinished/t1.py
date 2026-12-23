from f9 import *
import time
DATA='/home/user/transition-research/data'
def hj(Re):
    r=[l.split() for l in open(f'{DATA}/channel_dns/hoyas_jimenez_Re{Re}.prof') if l.strip() and not l.lstrip().startswith('%')]
    a=np.array(r,float); return dict(y=a[:,1],U=a[:,2],uv=-a[:,10],Ret=a[-1,1]/a[-1,0],k=0.5*(a[:,3]**2+a[:,4]**2+a[:,5]**2))
def chan_inputs(Re,mode,**kw):
    d=hj(Re); H=d['Ret']; P=Plane(grid(H,**kw),mode)
    S=np.gradient(d['U'],d['y']); yf=P.yf; dist=np.minimum(yf,2*H-yf)
    G=np.interp(dist,d['y'],S)*np.where(yf<H,1,-1)
    return d,P,G
for mode in ('ball','local'):
    d,P,G=chan_inputs(550,mode)
    t=time.time(); Pi,R,psi,it,err=apriori(P,G,20,C[mode])
    n=len(P.yf)//2
    print(mode,P.n,'it',it,err,time.time()-t,[(v,round(float(np.interp(v,P.yf[:n+1],Pi[:n+1])),3),round(float(np.interp(v,d['y'],d['uv'])),3)) for v in (2,5,10,30,100,300)])
