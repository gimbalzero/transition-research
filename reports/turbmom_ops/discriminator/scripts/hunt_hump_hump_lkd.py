import sys, os, csv, gzip
import numpy as np
R='/home/user/transition-research/'
sys.path.insert(0,R+'src')
from turbmom import rans2d_curv as RC
K=0.41
X,Y=RC.read_plot3d_2d(R+'data/tmr_hump/hump2newtop_noplenumZ409x109.p2dfmt.gz')
xw,yw=X[:,0],Y[:,0]
def wd(px,py):
    sel=np.abs(xw-px)<0.4; ax,ay=xw[sel],yw[sel]; bx,by=np.diff(ax),np.diff(ay)
    t=np.clip(((px-ax[:-1])*bx+(py-ay[:-1])*by)/(bx**2+by**2),0,1)
    return float(np.min(np.hypot(ax[:-1]+t*bx-px,ay[:-1]+t*by-py)))
def e1(y,u):
    h1,h2=y[1:-1]-y[:-2],y[2:]-y[1:-1]
    return (h1**2*u[2:]-h2**2*u[:-2]+(h2**2-h1**2)*u[1:-1])/(h1*h2*(h1+h2))
def e2(y,u,w=2):
    o=np.empty(len(y)-2)
    for k in range(1,len(y)-1):
        a,b=max(0,k-w),min(len(y),k+w+1); o[k-1]=np.polyfit(y[a:b]-y[k],u[a:b],2)[1]
    return o
rows=[r for r in csv.DictReader(l for l in open(R+'data/hump_greenblatt2006/profiles_piv.csv') if not l.startswith('#'))]
P={}
for r in rows: P.setdefault(float(r['station']),[]).append([float(r[k]) for k in ('x_c','y_c','U','V','uu','vv','uv')])
def slope_at(x):
    i=np.searchsorted(xw,x); return np.degrees(np.arctan2(yw[i+1]-yw[i-1],xw[i+1]-xw[i-1])), float(np.interp(x,xw,yw))
print('wall: TMR grid j=1, data/tmr_hump/hump2newtop_noplenumZ409x109.p2dfmt.gz')
for s in sorted(P):
    a=np.array(P[s]); a=a[np.argsort(a[:,1])]
    x,y,U,V,uu,vv,uv=a.T
    d=np.array([wd(p,q) for p,q in zip(x,y)])
    th,yws=slope_at(np.mean(x))
    g1=e1(y,U); g2=e2(y,U); g3=e2(y,U,w=4)
    st=-uv[1:-1]; di=d[1:-1]; yi=y[1:-1]
    ipk=np.argmax(st)
    band=st>=0.5*st[ipk]
    def Rr(g): 
        with np.errstate(all='ignore'): return np.sqrt(np.clip(st,0,None))/np.abs(g)/(K*di)
    R1,R2,R3=Rr(g1),Rr(g2),Rr(g3)
    # rotated (surface-aligned) stress at local slope angle th (tunnel frame -> wall frame): u_s v_n = uv cos2t + (vv-uu)/2 sin2t
    t=np.radians(th); uvr=uv*np.cos(2*t)+(vv-uu)/2*np.sin(2*t)
    str_=-uvr[1:-1]
    # wall-normal derivative approx: d/dn ~ cos(t) d/dy (profile vertical; x-variation ignored); U_s = U cos t + V sin t
    Us=U*np.cos(t)+V*np.sin(t); gr=e2(y,Us)*np.cos(t)
    with np.errstate(all='ignore'): Rrot=np.sqrt(np.clip(str_,0,None))/np.abs(gr)/(K*di)
    lowest=d[0]
    print(f'\nx/c {s:.2f}: wall y {yws:.4f} slope {th:+.1f} deg; lowest PIV d {lowest:.4f}; n {len(y)}; spacing {np.median(np.diff(y)):.4f}; -uv_pk {1e3*st[ipk]:.2f}e-3 at d {di[ipk]:.4f} (y {yi[ipk]:.4f})')
    print(f'  at peak: l(E1) {np.sqrt(st[ipk])/abs(g1[ipk]):.4f}  R E1 {R1[ipk]:.3f} E2(5pt) {R2[ipk]:.3f} E2(9pt) {R3[ipk]:.3f} rot {Rrot[ipk]:.3f}  dU/dy {g1[ipk]:.2f}')
    for nm,RR in (('E1',R1),('E2',R2),('E2w',R3),('rot',Rrot)):
        b=RR[band]; print(f'  half-peak band ({band.sum()} pts, d {di[band].min():.4f}-{di[band].max():.4f}) {nm}: R min {np.nanmin(b):.3f} med {np.nanmedian(b):.3f} max {np.nanmax(b):.3f}; frac R>1 {np.mean(b>1):.2f}; frac R>1.2 (20% PIV->~10% on l) {np.mean(b>1.2):.2f}')
    # where R>1 in full profile, with stress level
    m=(R2>1)&(st>0.1*st[ipk])
    if m.any(): print(f'  E2 R>1 with -uv>10% peak at d: {np.round(di[m],4).tolist()[:12]} ; R {np.round(R2[m],2).tolist()[:12]}')
    np.savetxt(f'/tmp/claude-0/s/755704392552/scratchpad/hunt_hump/prof_{s:.2f}.txt',np.c_[di,yi,U[1:-1],st,g1,g2,R1,R2,Rrot],fmt='%.5g',header='d y U -uv dUdyE1 dUdyE2 R_E1 R_E2 R_rot')
