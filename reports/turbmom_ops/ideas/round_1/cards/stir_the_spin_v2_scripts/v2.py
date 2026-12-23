import numpy as np, re
from scipy.optimize import least_squares
from scipy.interpolate import PchipInterpolator
from load import get
D=get()
TXT=open('/home/user/transition-research/reports/turbmom_ops/ideas/round_1/datapack.txt').read()
S_=np.linspace(-1,1,61); W_=1-S_**2; W_/=W_.sum()

def prep_ch(c):
    Re=c['Re']; m=c['y']<=1.0001
    y=c['y'][m]; S=c['dU'][m]*Re; t=c['uv'][m]; k=0.5*(c['uu']+c['vv']+c['ww'])[m]
    ye=np.concatenate([y,2-y[::-1][1:]]); Se=np.concatenate([S,-S[::-1][1:]]); ke=np.concatenate([k,k[::-1][1:]])
    pts=np.unique(np.concatenate([np.geomspace(5/Re,0.1,20),np.linspace(0.1,0.97,20)]))
    idx=np.unique([np.argmin(abs(y-p)) for p in pts])
    g=np.geomspace(y[1]/2,0.05,100)
    y0=np.unique(np.concatenate([g,np.linspace(0.05,1.95,450)[1:],2-g[::-1][1:]]))
    return dict(kind='ch',Re=Re,nu=1/Re,ye=ye,Se=Se,ke=ke,y0=y0,d0=np.minimum(y0,2-y0),yv=y[idx],tv=t[idx],Sv=S[idx],kv=k[idx],dv=y[idx],Lcap=1.0)
def prep_bl():
    out={}
    blk=TXT.split('FLAT-PLATE BOUNDARY LAYER')[1].split('UNIFORM SHEAR')[0]
    for part in blk.split('Re_theta')[1:]:
        Re=float(re.search(r'Re_tau ([\d.]+)',part).group(1))
        a=np.array([[float(x) for x in l.split()] for l in part.split('\n')[2:] if l.strip() and l.strip()[0].isdigit()])
        y=a[:,0];S=a[:,3]*Re;t=a[:,7];k=0.5*(a[:,4]+a[:,5]+a[:,6])
        ye=np.concatenate([[0],y,[1.4,2,4,9]]); Se=np.concatenate([[Re],S,[0,0,0,0]]); ke=np.concatenate([[0],k,[0,0,0,0]])
        y0=np.unique(np.concatenate([np.geomspace(2/Re/10,0.05,150),np.linspace(0.05,3,500)[1:]]))
        out[round(Re)]=dict(kind='bl',Re=Re,nu=1/Re,ye=ye,Se=Se,ke=ke,y0=y0,d0=y0,yv=y[y>5/Re][:-1],tv=t[y>5/Re][:-1],Sv=S[y>5/Re][:-1],kv=k[y>5/Re][:-1],dv=y[y>5/Re][:-1],Lcap=1.0)
    return out
CH={R:prep_ch(c) for R,c in D.items()}
BL=prep_bl()
NR=60
def ball_tables(q):
    # for each centre x0: rms spin^2 and mean shear for trial radii up to d
    fr=np.geomspace(2e-3,1.0,NR)
    y0=q['y0'];d0=q['d0']
    r=fr[None,:]*d0[:,None]
    X=y0[:,None,None]+r[:,:,None]*S_[None,None,:]
    V=np.interp(X,q['ye'],q['Se'])
    q['rt']=r; q['M2']=(V**2)@W_; q['Sm']=V@W_
    q['k0']=np.interp(y0,q['ye'],q['ke'])
for q in list(CH.values())+list(BL.values()): ball_tables(q)

def radius(q,cd,ct):
    r=q['rt']; k0=np.maximum(q['k0'],1e-12)[:,None]; d0=q['d0'][:,None]
    g=1/(cd*d0)**2+q['M2']/(ct**2*k0) - 1/r**2          # increasing in r
    n=len(q['y0']); rad=np.empty(n); Sm=np.empty(n); Q=np.empty(n)
    idx=np.argmax(g>0,axis=1); none=~(g>0).any(axis=1)
    for i in range(n):
        j=idx[i]
        if none[i]: rad[i]=r[i,-1]; Sm[i]=q['Sm'][i,-1]; Q[i]=np.sqrt(q['M2'][i,-1]); continue
        if j==0: rad[i]=r[i,0]; Sm[i]=q['Sm'][i,0]; Q[i]=np.sqrt(q['M2'][i,0]); continue
        w=-g[i,j-1]/(g[i,j]-g[i,j-1])
        rad[i]=r[i,j-1]+w*(r[i,j]-r[i,j-1]); Sm[i]=q['Sm'][i,j-1]+w*(q['Sm'][i,j]-q['Sm'][i,j-1])
        Q[i]=np.sqrt(q['M2'][i,j-1]+w*(q['M2'][i,j]-q['M2'][i,j-1]))
    return rad,Sm,Q
def spread(q,rad,F,yv):
    y0=q['y0'];W=np.gradient(y0)
    z=(yv[:,None]-y0[None,:])/rad[None,:]
    G=np.where(np.abs(z)<1,0.75*(1-z**2),0)/rad[None,:]
    num=(G*W)@F
    return num
def F5(p,q):
    a,cd,ct,A=p
    rad,Sm,Q=radius(q,cd,ct)
    sk=np.sqrt(np.maximum(q['k0'],0))
    nt=a*rad*sk*(1-np.exp(-sk*q['d0']/q['nu']/A))
    return spread(q,rad,nt*Sm,q['yv'])
def F5loc(p,q):                      # control: the same law with no ball
    a,cd,ct,A=p
    y=q['dv']; d=np.minimum(y,2-y) if q['kind']=='ch' else y
    k=q['kv']; S=q['Sv']
    r=1/np.sqrt(1/(cd*d)**2+S**2/(ct**2*np.maximum(k,1e-12)))
    sk=np.sqrt(k)
    return a*r*sk*(1-np.exp(-sk*d/q['nu']/A))*S
def res(p,f,qs):
    return np.concatenate([np.log(np.maximum(f(p,q),1e-12)/q['tv']) for q in qs])
def rms(x): return float(np.sqrt(np.mean(x**2)))
def bl_line(f,p):
    out=[]
    for Re,q in BL.items():
        m=f(p,q)/q['tv']
        out.append(f'BL{Re}: '+' '.join(f"{np.interp(z,q['yv'],m):.2f}" for z in [0.05,0.2,0.4,0.6,0.8,1.0])+f" rms(y/d<=0.9) {rms(np.log(m[q['yv']<=0.9])):.3f}")
    return ' | '.join(out)
