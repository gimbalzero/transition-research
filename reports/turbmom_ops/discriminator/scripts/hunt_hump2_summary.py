import sys; sys.path.insert(0,'/tmp/claude-0/s/755704392552/scratchpad/hunt_hump2')
import numpy as np
from field import *
stations=[0.68,0.70,0.72,0.80,0.90,1.00,1.05,1.10,1.15,1.20,1.25,1.30]
def region_for(xs):
    for n,lo,hi in ((1,0.633,0.727),(2,0.742,0.963),(3,0.953,1.158),(4,1.163,1.39)):
        if lo<=xs<=hi: return n
res={}
for ns in (0,1,2):
    F={n:load(n,ns) for n in (1,2,3,4)}
    for xs in stations:
        n=region_for(xs); o=F[n]; i0=np.nanargmin(np.abs(np.nanmean(o['x'],axis=0)-xs))
        out=[]
        for i in range(i0-2,i0+3):
            if i<1 or i>=o['x'].shape[1]-1: continue
            c={k:o[k][:,i] for k in ('d','uv','uvs','S','Ss','Uy','A','P12','R_S','R_dudy','R_s','div','U','V')}
            g=np.isfinite(c['A'])&np.isfinite(c['R_S'])&np.isfinite(c['uv'])
            st=np.where(g,-c['uv'],np.nan); ip=np.nanargmax(st); band=st>=0.5*st[ip]
            fl=band&(c['d']<c['d'][ip])&g; up=band&(c['d']>c['d'][ip])&g; pk=g&(np.abs(np.arange(len(st))-ip)<=1)
            def rat(m): return np.nansum(c['A'][m])/np.nansum(c['P12'][m]) if m.any() else np.nan
            out.append([c['R_dudy'][ip],c['R_S'][ip],c['R_s'][ip],np.nanmax(np.where(fl,c['R_dudy'],np.nan)) if fl.any() else np.nan,
                        np.nanmax(np.where(fl,c['R_S'],np.nan)) if fl.any() else np.nan, np.nanmax(np.where(fl,c['R_s'],np.nan)) if fl.any() else np.nan,
                        np.mean(c['R_S'][fl]>1) if fl.any() else np.nan, rat(pk),rat(fl),rat(up),
                        np.nanmedian(np.abs(c['div'][band]/c['Uy'][band])), c['d'][ip]])
        res[(ns,xs)]=np.array(out)
hdr='Rpk_dUdy Rpk_S Rpk_str | flankmax dUdy S str | fracS>1 | A/P peak flank upper | med|div/Uy| d_pk'
print('per station: mean over 5 adjacent columns [min..max across columns]; ns = smoothing passes (1-2-1 kernel)')
for xs in stations:
    print(f'\nx/c {xs}: {hdr}')
    for ns in (0,1,2):
        a=res[(ns,xs)]; m=np.nanmean(a,0); lo=np.nanmin(a,0); hi=np.nanmax(a,0)
        print(f' ns{ns}: '+' '.join(f'{m[k]:+.2f}[{lo[k]:+.2f},{hi[k]:+.2f}]' for k in range(11))+f' {m[11]:.4f}')
