import sys, numpy as np
sys.path.insert(0,'/home/user/transition-research/data/hump_greenblatt2006_2dpiv'); import read_2dpiv as r
for reg,xt in ((1,[0.66,0.70]),(2,[0.75,0.80,0.85,0.90]),(3,[1.0,1.05,1.10]),(4,[1.2,1.3,1.39])):
    d=r.load_region(reg); X=d['x']
    ax=0 if np.ptp(X[:,0])>np.ptp(X[0,:]) else 1
    xv=X[:,0] if ax==0 else X[0,:]
    for x0 in xt:
        j=np.argmin(np.abs(xv-x0)); sl=(j,slice(None)) if ax==0 else (slice(None),j)
        m=d['mask'][sl]; uv=np.where(m,d['uv'][sl],np.nan); i=np.nanargmin(uv)
        uu=d['uu'][sl][i]; vv=d['vv'][sl][i]
        # also profile-integrated ratio over |uv|>0.5 peak
        w=m&(uv< 0.5*uv[i])
        A=np.nansum(-d['uv'][sl][w])/np.nansum(0.75*(d['uu'][sl][w]+d['vv'][sl][w]))
        print('hump x/c %.3f  a1 %.2f  Ruv %.2f  a1(half-stress band) %.2f'%(xv[j],-uv[i]/(0.75*(uu+vv)),-uv[i]/np.sqrt(uu*vv),A))
