import csv, numpy as np
R='/home/user/transition-research/data/backstep_driver1985_profiles/profiles_alpha0.csv'
rows=[r for r in csv.DictReader(l for l in open(R) if not l.startswith('#'))]
P={}
for r in rows: P.setdefault(float(r['x_H']),[]).append([float(r[k]) for k in ('y_H','U','V','uu','vv','uv','uvv','vuu')])
P={k:np.array(sorted(v)) for k,v in P.items()}
xs=sorted(P)
def g(y,f):
    o=np.empty_like(f)
    for k in range(len(y)):
        a,b=max(0,k-2),min(len(y),k+3); o[k]=np.polyfit(y[a:b]-y[k],f[a:b],2)[1]
    return o
K=0.41
print('step alpha0: per station, flank = half-peak band below the -uv peak; T12=-d(uvv)/dy; A12=U duv/dx + V duv/dy (dx from neighbour stations)')
for x in (3,4,5,5.5,6,6.5,7,8):
    a=P[x]; y,U,V,uu,vv,uv,uvv,uuv=a.T
    Uy=g(y,U); uvy=g(y,uv); T=-g(y,uvv); Pr=-vv*Uy
    i=xs.index(x); xm,xp=xs[i-1],xs[i+1]
    uvm=np.interp(y,P[xm][:,0],P[xm][:,5]); uvp=np.interp(y,P[xp][:,0],P[xp][:,5])
    uvx=(uvp-uvm)/(xp-xm); A=U*uvx+V*uvy
    st=-uv; ip=np.argmax(st); fl=(st>=0.5*st[ip])&(y<y[ip])
    Rr=np.sqrt(np.clip(st,0,None))/np.abs(Uy)/(K*y)
    print(f'\nx/H {x}: peak y {y[ip]:.2f}; flank n {fl.sum()}; integrated T/P {T[fl].sum()/Pr[fl].sum():+.2f}  A/P {A[fl].sum()/Pr[fl].sum():+.2f}; peak(+-1) T/P {T[ip-1:ip+2].sum()/Pr[ip-1:ip+2].sum():+.2f} A/P {A[ip-1:ip+2].sum()/Pr[ip-1:ip+2].sum():+.2f}')
    for k in np.where(fl)[0]:
        print(f'   y {y[k]:.2f} U {U[k]:+.3f} R {Rr[k]:.2f} T/P {T[k]/Pr[k]:+.2f} A/P {A[k]/Pr[k]:+.2f} -uv/vv {st[k]/vv[k]:.2f}')
print('\nenergy transport on the step: Tk = -0.5 d/dy(vuu + vvv + vww), vww taken = vvv (assumption); Pk = -uv dU/dy')
for x in (4,5,5.5,6,6.5,7,8):
    a=P[x]; y,U,V,uu,vv,uv,uvv,uuv=a.T
    vvv=np.array([float(r['vvv']) for r in rows if float(r['x_H'])==x]); yy=np.array([float(r['y_H']) for r in rows if float(r['x_H'])==x]); vvv=vvv[np.argsort(yy)]
    Uy=g(y,U); Tk=-0.5*g(y,uuv+2*vvv); Pk=-uv*Uy
    st=-uv; ip=np.argmax(st); fl=(st>=0.5*st[ip])&(y<y[ip])
    print(f' x/H {x}: flank Tk/Pk {Tk[fl].sum()/Pk[fl].sum():+.2f}; points ' + ' '.join(f'y{y[k]:.2f}:{Tk[k]/Pk[k]:+.2f}' for k in np.where(fl)[0]))
