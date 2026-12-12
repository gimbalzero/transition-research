import sys; sys.path.insert(0,'/tmp/claude-0/s/755704392552/scratchpad/hunt_hump2')
import numpy as np
from field import *
ns=int(sys.argv[1]) if len(sys.argv)>1 else 0
F={n:load(n,ns) for n in (1,2,3,4)}
def region_for(xs):
    for n,lo,hi in ((1,0.633,0.727),(2,0.742,0.963),(3,0.953,1.158),(4,1.163,1.39)):
        if lo<=xs<=hi: return n
def column(o,xs):
    # nearest column by mean x
    i=np.nanargmin(np.abs(np.nanmean(o['x'],axis=0)-xs)); return i
stations=[0.66,0.68,0.70,0.72,0.80,0.90,1.00,1.05,1.10,1.15,1.20,1.25,1.30]
print(f'smoothing passes {ns}')
for xs in stations:
    n=region_for(xs); o=F[n]; i=column(o,xs)
    col={k:o[k][:,i] for k in ('x','y','d','U','V','uv','uu','vv','Uy','Vx','S','Ss','uvs','R_dudy','R_S','R_s','A','P12','div','th','Ux')}
    good=np.isfinite(col['uv'])&np.isfinite(col['A'])&np.isfinite(col['R_S'])
    st=-col['uv']; st[~good]=np.nan
    ipk=np.nanargmax(st); band=(st>=0.5*st[ipk])
    flank=band&(col['d']<col['d'][ipk])
    print(f"\nx/c {np.nanmean(col['x']):.4f} region {n} col {i}; -uv_pk {1e3*st[ipk]:.2f}e-3 at d {col['d'][ipk]:.4f}; U {col['U'][ipk]:.3f}; flow angle {np.degrees(col['th'][ipk]):+.1f} deg")
    def q(k,idx): return col[k][idx]
    print(f"  peak: dU/dy {q('Uy',ipk):.2f} dV/dx {q('Vx',ipk):+.2f} (ratio {q('Vx',ipk)/q('Uy',ipk):+.3f}); R dUdy {q('R_dudy',ipk):.3f} R_S {q('R_S',ipk):.3f} R_stream {q('R_s',ipk):.3f}; A/P {q('A',ipk)/q('P12',ipk):+.3f}; div/|dUdy| {q('div',ipk)/abs(q('Uy',ipk)):+.3f}")
    fl=np.where(flank&good)[0]
    if len(fl):
        print(f"  lower flank pts {len(fl)} d {col['d'][fl].min():.4f}-{col['d'][fl].max():.4f}: R dUdy max {np.nanmax(q('R_dudy',fl)):.2f} | R_S max {np.nanmax(q('R_S',fl)):.2f} | R_stream max {np.nanmax(q('R_s',fl)):.2f}; frac>1 dUdy/S/s {np.mean(q('R_dudy',fl)>1):.2f}/{np.mean(q('R_S',fl)>1):.2f}/{np.mean(q('R_s',fl)>1):.2f}")
        ap=q('A',fl)/q('P12',fl)
        print(f"  flank A/P median {np.nanmedian(ap):+.3f} range {np.nanmin(ap):+.3f}..{np.nanmax(ap):+.3f}; median |dV/dx/dUdy| {np.nanmedian(np.abs(q('Vx',fl)/q('Uy',fl))):.3f}; median div/|Uy| {np.nanmedian(q('div',fl)/np.abs(q('Uy',fl))):+.3f}")
        print('    d       U      -uv*1e3  dUdy   dVdx   R_dUdy R_S   R_str  A/P    U*uvx/P V*uvy/P')
        for k in fl:
            P=col['P12'][k]
            print(f"    {col['d'][k]:.4f} {col['U'][k]:+.3f} {1e3*st[k]:6.2f} {col['Uy'][k]:6.2f} {col['Vx'][k]:+6.2f} {col['R_dudy'][k]:5.2f} {col['R_S'][k]:5.2f} {col['R_s'][k]:5.2f} {col['A'][k]/P:+.3f}")
    ub=band&(col['d']>col['d'][ipk])&good
    if ub.any():
        ap=col['A'][ub]/col['P12'][ub]; print(f"  upper flank A/P median {np.nanmedian(ap):+.3f} range {np.nanmin(ap):+.3f}..{np.nanmax(ap):+.3f}")
