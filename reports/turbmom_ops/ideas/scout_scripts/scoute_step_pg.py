# screen-grade: step alpha 0 vs alpha 6, layer state and stress at each station
import numpy as np, csv
R='/home/user/transition-research/data/backstep_driver1985_profiles/'
def rd(f):
    rows=[l for l in open(f) if not l.startswith('#')]
    r=list(csv.DictReader(rows)); return r
cp=rd(R+'cp_table2.csv')
for a in (0,6):
    p=rd(R+f'profiles_alpha{a}.csv')
    c=sorted([(float(r['x_H']),float(r['Cp'])) for r in cp if r['wall']=='step_side' and float(r['roof_angle_deg'])==a])
    cx=np.array([t[0] for t in c]); cc=np.array([t[1] for t in c]); dcp=np.gradient(cc,cx)
    print(f'alpha={a}')
    print('  x/H   dU    Umin   dw/H  dpk/dw  lam  -uvpk/dU2 nut/(dUdw) -uv/k  dCp/dx   PG')
    xs=sorted(set(float(r['x_H']) for r in p))
    for x in xs:
        if x<1 or x>10: continue
        g=sorted([r for r in p if float(r['x_H'])==x],key=lambda r:float(r['y_H']))
        y=np.array([float(r['y_H']) for r in g]);U=np.array([float(r['U']) for r in g]);uv=np.array([float(r['uv']) for r in g])
        uu=np.array([float(r['uu']) for r in g]);vv=np.array([float(r['vv']) for r in g])
        Umax=U.max();Umin=U.min();dU=Umax-Umin
        dUdy=np.gradient(U,y);dw=dU/dUdy.max();i=np.argmin(uv);ypk=y[i]
        lam=dU/(Umax+Umin);nut=-uv[i]/dUdy[i];k=0.75*(uu[i]+vv[i])
        dcpx=np.interp(x,cx,dcp);pg=dw/dU**2*0.5*dcpx
        print(f'{x:5.1f} {dU:.3f} {Umin:+.3f} {dw:.3f} {ypk/dw:5.2f}  {lam:.2f}  {-uv[i]/dU**2:.4f}   {nut/(dU*dw):.4f}  {-uv[i]/k:.2f}  {dcpx:+.4f} {pg:+.4f}')
