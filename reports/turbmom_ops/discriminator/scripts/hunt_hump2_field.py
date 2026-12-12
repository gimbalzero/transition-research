# Data-only reductions on the committed 2-D PIV field. Screen-grade.
import sys, numpy as np
R='/home/user/transition-research/'
sys.path.insert(0,R+'data/hump_greenblatt2006_2dpiv'); sys.path.insert(0,R+'src')
import read_2dpiv as rp
from turbmom import rans2d_curv as RC
K=0.41
X,Y=RC.read_plot3d_2d(R+'data/tmr_hump/hump2newtop_noplenumZ409x109.p2dfmt.gz')
xw,yw=X[:,0],Y[:,0]
def wd(px,py):
    sel=np.abs(xw-px)<0.4; ax,ay=xw[sel],yw[sel]; bx,by=np.diff(ax),np.diff(ay)
    t=np.clip(((px-ax[:-1])*bx+(py-ay[:-1])*by)/(bx**2+by**2),0,1)
    return float(np.min(np.hypot(ax[:-1]+t*bx-px,ay[:-1]+t*by-py)))
def smooth(f,n):
    if n==0: return f
    g=f.copy(); 
    for _ in range(n):
        p=np.pad(g,1,mode='edge'); s=np.zeros_like(g); c=np.zeros_like(g)
        for a in (0,1,2):
            for b in (0,1,2):
                w=[1,2,1][a]*[1,2,1][b]; v=p[a:a+g.shape[0],b:b+g.shape[1]]; ok=np.isfinite(v)
                s+=np.where(ok,w*v,0); c+=np.where(ok,w,0)
        g=np.where(np.isfinite(f),s/np.maximum(c,1e-12),np.nan)
    return g
def grads(x,y,f):
    # curvilinear chain rule on (j,i) index grid; NaN propagates
    xj,xi=np.gradient(x); yj,yi=np.gradient(y); fj,fi=np.gradient(f)
    J=xi*yj-xj*yi
    fx=(fi*yj-fj*yi)/J; fy=(fj*xi-fi*xj)/J
    return fx,fy
def load(n,ns=0):
    d=rp.load_region(n); m=d['mask']
    o={k:np.where(m,d[k],np.nan) for k in ('U','V','uu','vv','uv')}
    o['x'],o['y'],o['mask']=d['x'],d['y'],m
    for k in ('U','V','uu','vv','uv'): o[k+'_s']=smooth(o[k],ns)
    for k in ('U','V','uv'):
        o[k+'x'],o[k+'y']=grads(o['x'],o['y'],o[k+'_s'])
    U,V,uu,vv,uv=(o[k+'_s'] for k in ('U','V','uu','vv','uv'))
    o['S']=o['Uy']+o['Vx']
    o['div']=o['Ux']+o['Vy']
    o['P12']=-(uu*o['Vx']+vv*o['Uy'])-uv*o['div']*0  # 2-D incompressible form; div term reported separately
    o['P12full']=-(uu*o['Vx']+vv*o['Uy'])-uv*o['div']
    o['A']=U*o['uvx']+V*o['uvy']
    th=np.arctan2(V,U); o['th']=th
    c2,s2=np.cos(2*th),np.sin(2*th)
    o['uvs']=uv*c2+(vv-uu)/2*s2
    o['Ss']=o['S']*c2+(o['Vy']-o['Ux'])*s2   # 2*S'_sn in streamline frame
    o['d']=np.array([[wd(a,b) for a,b in zip(rx,ry)] for rx,ry in zip(o['x'],o['y'])])
    with np.errstate(all='ignore'):
        st=-o['uv']
        o['R_dudy']=np.sqrt(np.clip(st,0,None))/np.abs(o['Uy'])/(K*o['d'])
        o['R_S']=np.sqrt(np.clip(st,0,None))/np.abs(o['S'])/(K*o['d'])
        o['R_s']=np.sqrt(np.clip(-o['uvs'],0,None))/np.abs(o['Ss'])/(K*o['d'])
    return o
