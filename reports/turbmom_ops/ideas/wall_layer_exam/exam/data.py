"""data readers + momentum-balance checks. No card evaluated here."""
import numpy as np, re
from scipy.interpolate import PchipInterpolator as P
R='data/'
def load(f): return np.loadtxt(R+f,comments=['%','#'])
def lm(re):
    m=load(f'wall_budget_dns/channel_lee_moser/LM_Channel_{re}_mean_prof.dat'); v=load(f'wall_budget_dns/channel_lee_moser/LM_Channel_{re}_vel_fluc_prof.dat')
    Re={'1000':1000.512,'5200':5185.897}[re]
    return dict(y=m[:,1],S=m[:,3],uv=-v[:,5],tau=1-m[:,1]/Re,Re=Re)
def lm180():
    m=load('channel_dns_lm2015/LM_Channel_0180_mean_prof.txt'); Re=182.088
    tau=1-m[:,1]/Re
    return dict(y=m[:,1],S=m[:,3],uv=tau-m[:,3],tau=tau,Re=Re)          # uv from momentum: file has no stress
def kas(n):
    Re={'109':109.429,'150':150.479}[n]; f={'109':'WL6','150':'WL7'}[n]
    L=open(R+'sources/kasagi/CH12__PG.'+f,errors='replace').read().split('\n')
    i=[k for k,l in enumerate(L) if re.search(r'-uv\s+d\(u_mean\)/dy',l)][0]+1
    rows=[]
    for l in L[i:]:
        if l.startswith('#'):
            if rows: break
            continue
        if l.split(): rows.append([float(x) for x in l.split()])
    a=np.array(rows); a=a[a[:,2]<=Re+0.5]; a=a[np.argsort(a[:,2])]
    return dict(y=a[:,2],S=a[:,4],uv=a[:,3],tau=1-a[:,2]/Re,Re=Re)
def pek(n):
    d=load(f'wall_budget_dns/pipe_el_khoury/pipe_{n}.dat'); Re=d[-1,1]/d[-1,0]
    return dict(y=d[:,1],S=-d[:,6],uv=d[:,5],tau=1-d[:,1]/Re,Re=Re)
def ppz():
    d=load('wall_budget_dns/pipe_pirozzoli2021/Pipe_profiles_Retau180.dat'); Re=180.3
    y=np.r_[0,d[:,0]]; U=np.r_[0,d[:,1]]; S=P(y,U).derivative()(y)
    from scipy.interpolate import CubicSpline
    S=CubicSpline(y,U,bc_type=((1,1.0),'not-a-knot'))(y,1)
    return dict(y=y,S=S,uv=np.r_[0,d[:,6]],tau=1-y/Re,Re=Re)
def plate(n):
    a=load(f'bl_dns/vel_{n}_dns.prof'); txt=open(R+f'bl_dns/vel_{n}_dns.prof').read()
    Re=float(re.search(r'Re_\{\\tau\}\s*=\s*([\d.]+)',txt).group(1))
    y,S,uv=a[:,1],a[:,12],-a[:,6]
    return dict(y=y,S=S,uv=uv,tau=S+uv,Re=Re,d99=a[:,0])
def sill():
    a=np.genfromtxt(R+'bl_zpg_sillero2013/profile_ReTheta_4000.csv',delimiter=',',skip_header=1)
    y,S,uv=a[:,1],a[:,3],-a[:,7]
    return dict(y=y,S=S,uv=uv,tau=S+uv,Re=1306.9,d99=a[:,0])
YD=np.array([10,15,20,30,40.])
def at(d,k,y): return P(d['y'],d[k])(y)
def lmix(d,y): return np.sqrt(np.maximum(at(d,'uv',y),0))/at(d,'S',y)
