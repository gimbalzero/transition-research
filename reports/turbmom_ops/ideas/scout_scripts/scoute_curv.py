# screen-grade: streamline-curvature group at the -uv peak, step (alpha 0, 6) and hump
import sys, csv, numpy as np
R='/home/user/transition-research/data/backstep_driver1985_profiles/'
def rd(f): return list(csv.DictReader([l for l in open(f) if not l.startswith('#')]))
def stepcurv(a):
    p=rd(R+f'profiles_alpha{a}.csv'); xs=sorted(set(float(r['x_H']) for r in p))
    yg=np.linspace(0.1,3.0,59); F={}
    for x in xs:
        g=sorted([r for r in p if float(r['x_H'])==x],key=lambda r:float(r['y_H']))
        y=np.array([float(r['y_H']) for r in g])
        F[x]={q:np.interp(yg,y,np.array([float(r[q]) for r in g]),left=np.nan,right=np.nan) for q in ('U','V','uv','uu','vv')}
    out=[]
    for ix,x in enumerate(xs):
        if x<1 or x>10 or ix==0 or ix==len(xs)-1: continue
        xm,xp=xs[ix-1],xs[ix+1]
        f=F[x]; U,V=f['U'],f['V']
        Ux=(F[xp]['U']-F[xm]['U'])/(xp-xm); Vx=(F[xp]['V']-F[xm]['V'])/(xp-xm)
        Uy=np.gradient(U,yg); Vy=np.gradient(V,yg)
        ax=U*Ux+V*Uy; ay=U*Vx+V*Vy; q=np.hypot(U,V)
        kap=(U*ay-V*ax)/q**3
        i=np.nanargmin(f['uv'])
        dU=np.nanmax(U)-np.nanmin(U)
        out.append((x,-f['uv'][i]/dU**2, U[i]*kap[i]/Uy[i], -f['uv'][i]/(0.75*(f['uu'][i]+f['vv'][i])), f['vv'][i]/dU**2, f['uu'][i]/f['vv'][i]))
    return out
for a in (0,6):
    print(f'step alpha {a}:  x/H  -uv/dU2  Ucurv/(dU/dy)  a1   vv/dU2  uu/vv')
    for t in stepcurv(a): print('   %5.1f  %.4f  %+.3f  %.2f  %.4f  %.2f'%t)
sys.path.insert(0,'/home/user/transition-research/data/hump_greenblatt2006_2dpiv'); import read_2dpiv as r
print('hump:  x/c  -uv/dU2  Ucurv/(dU/dy)  a1  vv/dU2 uu/vv')
for reg,xt in ((2,[0.80,0.85,0.90,0.94]),(3,[0.98,1.0,1.03,1.06,1.10,1.15]),(4,[1.2,1.3])):
    d=r.load_region(reg); X=d['x'];Y=d['y']
    U=np.where(d['mask'],d['U'],np.nan);V=np.where(d['mask'],d['V'],np.nan)
    # regions 2-4 Cartesian: x const along j? determine axes
    if np.ptp(X[:,0])>np.ptp(X[0,:]): ax_x=0
    else: ax_x=1
    xv=X[:,0] if ax_x==0 else X[0,:]; yv=Y[0,:] if ax_x==0 else Y[:,0]
    Ux=np.gradient(U,xv,axis=ax_x); Uy=np.gradient(U,yv,axis=1-ax_x)
    Vx=np.gradient(V,xv,axis=ax_x); Vy=np.gradient(V,yv,axis=1-ax_x)
    axx=U*Ux+V*Uy; ayy=U*Vx+V*Vy; q=np.hypot(U,V); kap=(U*ayy-V*axx)/q**3
    for x0 in xt:
        j=np.argmin(np.abs(xv-x0)); sl=(j,slice(None)) if ax_x==0 else (slice(None),j)
        uv=np.where(d['mask'][sl],d['uv'][sl],np.nan); i=np.nanargmin(uv)
        Uc=U[sl]; dU=np.nanmax(Uc)-np.nanmin(Uc)
        print('   %5.3f  %.4f  %+.3f  %.2f  %.4f  %.2f'%(xv[j],-uv[i]/dU**2,Uc[i]*kap[sl][i]/Uy[sl][i], -uv[i]/(0.75*(d['uu'][sl][i]+d['vv'][sl][i])), d['vv'][sl][i]/dU**2, d['uu'][sl][i]/d['vv'][sl][i]))
