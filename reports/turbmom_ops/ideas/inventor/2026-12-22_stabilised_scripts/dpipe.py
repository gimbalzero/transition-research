import numpy as np, glob
D='/home/user/transition-research/data/rotating_pipe_dns/'
def load(Re,N):
    f=D+f'stats_inn_Retau{Re}_N{N}.dat'
    h=open(f).read().split('\n')
    a=np.loadtxt([l for l in h if l and not l.startswith('#')])
    return a
def case(Re,N):
    a=load(Re,N)
    # Re_b: from mean azimuthal vorticity identity at the wall
    lam={ }
    yf,yc,Ut,Ur,Uz=a[:,0],a[:,1],a[:,2],a[:,3],a[:,4]
    rt_,rr_,rz_=a[:,5],a[:,6],a[:,7]
    uzur,dUz,Pk=a[:,8],a[:,9],a[:,13]
    mwt,mwr,mwz,w2t,w2r,w2z=a[:,14],a[:,15],a[:,16],a[:,17],a[:,18],a[:,19]
    nuRe={180:5300,500:17000,1140:44001,2000:82500}[Re]
    Reb=nuRe
    # actual Re_tau from wall vorticity
    i0=0
    wall=np.polyfit(yc[:4],mwt[:4],1)[1]
    ReT=np.sqrt(wall*Reb)
    var=(w2t-mwt**2)+(w2r-mwr**2)+(w2z-mwz**2)
    eps_w=var*Reb**2/ReT**4
    r=ReT-yc          # r+ (cell centres)
    rr,tt,zz=rr_**2,rt_**2,rz_**2
    def d(q): return np.gradient(q,r)
    ddR=d(d(r*rr)-tt)/r
    eps=eps_w+2*ddR
    k=0.5*(rr+tt+zz)
    Ub=Reb/(2*ReT)
    Va=Ut+N*Ub*r/ReT
    dV=d(Va); Vr=Va/r
    rtm=dV-Vr   # <u_r u_theta>, r positive outward, = nu (V'-V/r)
    return dict(ReT=ReT,y=yc/ReT,yp=yc,r=r,rr=rr,tt=tt,zz=zz,k=k,eps=eps,eps0=eps_w,P=Pk,
        rz=uzur,dU=d(Uz),dUfile=dUz,Va=Va,dV=dV,Vr=Vr,rt=rtm,Reb=Reb,Ub=Ub)
