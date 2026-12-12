import csv,numpy as np,sys
sys.path.insert(0,'/tmp/claude-0/s/755704392552/scratchpad/hunt_hump')
R='/home/user/transition-research/'; K=0.41
def e2(y,u,w=2):
    o=np.empty(len(y)-2)
    for k in range(1,len(y)-1):
        a,b=max(0,k-w),min(len(y),k+w+1); o[k-1]=np.polyfit(y[a:b]-y[k],u[a:b],2)[1]
    return o
rows=[r for r in csv.DictReader(l for l in open(R+'data/backstep_driver1985_profiles/profiles_alpha0.csv') if not l.startswith('#'))]
P={}
for r in rows: P.setdefault(float(r['x_H']),[]).append([float(r[k]) for k in ('y_H','U','uv')])
print('STEP D&S alpha0, R=l/(kappa y), E2; x_r/H 6.26; phase=(x)/x_r')
for s in sorted(P):
    if s<1 or s>10: continue
    a=np.array(P[s]); a=a[np.argsort(a[:,0])]; y,U,uv=a.T
    g=e2(y,U); st=-uv[1:-1]; yi=y[1:-1]; i=np.argmax(st); band=st>=0.5*st[i]
    with np.errstate(all='ignore'): Rr=np.sqrt(np.clip(st,0,None))/np.abs(g)/(K*yi)
    b=Rr[band]
    print(f' x/H {s:5.1f} ph {s/6.26:.2f}: R_pk {Rr[i]:.2f} (y {yi[i]:.2f}); band n {band.sum()} y {yi[band].min():.2f}-{yi[band].max():.2f}: med {np.nanmedian(b):.2f} max {np.nanmax(b):.2f} frac>1 {np.mean(b>1):.2f} frac>1.1 {np.mean(b>1.1):.2f}')
# SA hump
def zones(f,ncol=3):
    Z={};cur=None
    for line in open(f):
        if line.startswith('ZONE'): cur=float(line.split('=')[2].strip().strip('"')); Z[cur]=[]
        elif cur is not None and line.strip() and not line.startswith(('#','V')): Z[cur].append([float(v) for v in line.split()])
    return {k:np.array(v) for k,v in Z.items()}
D=R+'data/hump_greenblatt2006/sa_cfl3d/'
UV=zones(D+'nasahump_cfl3d_uv_noplenum_sa.dat'); VE=zones(D+'nasahump_cfl3d_vel_noplenum_sa.dat')
print('HUMP SA CFL3D: l_SA=sqrt(-uv)/|dU/dy| (E2), d=y-y_wall (flat for x>=0.9; 0.8 uses min-dist)')
from turbmom import rans2d_curv as RC
X,Y=RC.read_plot3d_2d(R+'data/tmr_hump/hump2newtop_noplenumZ409x109.p2dfmt.gz'); xw,yw=X[:,0],Y[:,0]
def wd(px,py):
    sel=np.abs(xw-px)<0.4; ax,ay=xw[sel],yw[sel]; bx,by=np.diff(ax),np.diff(ay)
    t=np.clip(((px-ax[:-1])*bx+(py-ay[:-1])*by)/(bx**2+by**2),0,1)
    return float(np.min(np.hypot(ax[:-1]+t*bx-px,ay[:-1]+t*by-py)))
for s in (0.8,0.9,1.0,1.1,1.2,1.3):
    u=UV[s]; v=VE[s]; assert np.allclose(u[:,1],v[:,1])
    y=u[:,1]; m=y<0.2; y=y[m]; uv=u[m,2]; U=v[m,2]; x=u[m,0]
    g=e2(y,U); st=-uv[1:-1]; yi=y[1:-1]; i=np.argmax(st)
    d=np.array([wd(p,q) for p,q in zip(x[1:-1],yi)])
    l=np.sqrt(st[i])/abs(g[i])
    band=st>=0.5*st[i]
    with np.errstate(all='ignore'): Rr=np.sqrt(np.clip(st,0,None))/np.abs(g)/(K*d)
    print(f' x/c {s}: SA -uv_pk {1e3*st[i]:.2f}e-3 at d {d[i]:.4f}; l_SA {l:.4f}; l/(kd) {l/(K*d[i]):.3f}; nu_t_eff {st[i]/abs(g[i]):.2e}; band max R {np.nanmax(Rr[band]):.2f} frac>1 {np.mean(Rr[band]>1):.2f}')
