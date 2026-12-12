# screen-grade: Lagrangian growth rate of peak -uv and nu_t in the separated layer per unit peak shear
import sys, csv, numpy as np
R='/home/user/transition-research/data/backstep_driver1985_profiles/'
def cols_step(a):
    p=list(csv.DictReader([l for l in open(R+f'profiles_alpha{a}.csv') if not l.startswith('#')]))
    out=[]
    for x in sorted(set(float(r['x_H']) for r in p)):
        if x<0.9 or x>8.1: continue
        g=sorted([r for r in p if float(r['x_H'])==x],key=lambda r:float(r['y_H']))
        y=np.array([float(r['y_H']) for r in g]);U=np.array([float(r['U']) for r in g]);uv=np.array([float(r['uv']) for r in g])
        Uy=np.gradient(U,y); i=np.argmin(uv)
        out.append((x,-uv[i],-uv[i]/Uy[i],Uy.max(),0.5*(U.max()+U.min()),U[i]))
    return out
def rates(c,lab):
    print(lab,' x  -uv  nut  Smax  Uc | dln(uv)/dt/S  dln(nut)/dt/S  (dt=dx/Uc)')
    for k in range(len(c)-1):
        x0,u0,n0,S0,Uc0,Up0=c[k]; x1,u1,n1,S1,Uc1,Up1=c[k+1]
        Uc=0.5*(Uc0+Uc1); S=0.5*(S0+S1); dt=(x1-x0)/Uc
        print('  %.3f-%.3f  %.4f %.5f %.2f %.2f |  %+.3f  %+.3f'%(x0,x1,u0,n0,S0,Uc0,np.log(u1/u0)/dt/S,np.log(n1/n0)/dt/S))
rates(cols_step(0),'step a0'); rates(cols_step(6),'step a6')
sys.path.insert(0,'/home/user/transition-research/data/hump_greenblatt2006_2dpiv'); import read_2dpiv as r
c=[]
for reg,xt in ((1,[0.67,0.69,0.71,0.725]),(2,[0.75,0.78,0.81,0.84,0.87,0.90,0.93])):
    d=r.load_region(reg); X=d['x']; ax=0 if np.ptp(X[:,0])>np.ptp(X[0,:]) else 1
    xv=X[:,0] if ax==0 else X[0,:]
    for x0 in xt:
        j=np.argmin(np.abs(xv-x0)); sl=(j,slice(None)) if ax==0 else (slice(None),j)
        m=d['mask'][sl]; y=d['y'][sl][m]; U=d['U'][sl][m]; uv=d['uv'][sl][m]; o=np.argsort(y); y,U,uv=y[o],U[o],uv[o]
        Uy=np.gradient(U,y); i=np.argmin(uv)
        c.append((xv[j],-uv[i],-uv[i]/Uy[i],Uy.max(),0.5*(U.max()+U.min()),U[i]))
rates(c,'hump')
