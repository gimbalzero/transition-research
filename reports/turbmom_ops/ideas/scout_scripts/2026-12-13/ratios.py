import numpy as np
def load(f):
    return np.array([[float(x) for x in l.split()] for l in open(f) if l.strip() and not l.lstrip().startswith(('%','#'))])
def rep(name,yd,uu,vv,ww,uv,pts=(0.1,0.2,0.3,0.5,0.7,0.9)):
    print(name)
    print("  y/d    uu/-uv  vv/-uv  ww/-uv  -uv/k  N/-uv  ww/vv  tan2D(=2|uv|/N)")
    for p in pts:
        i=np.argmin(abs(yd-p)); k=0.5*(uu[i]+vv[i]+ww[i]); t=-uv[i]
        print("  %.2f  %6.2f  %6.2f  %6.2f  %6.3f  %6.2f  %5.2f  %6.2f"%(yd[i],uu[i]/t,vv[i]/t,ww[i]/t,t/k,(uu[i]-vv[i])/t,ww[i]/vv[i],2*t/(uu[i]-vv[i])))
for Re in (1000,5200):
    d=load('wall_budget_dns/channel_lee_moser/LM_Channel_%d_vel_fluc_prof.dat'%Re)
    rep('channel LM %d'%Re,d[:,0],d[:,2],d[:,3],d[:,4],d[:,5])
for box in ('020PI','100PI'):
    d=load('couette_dns_lee_moser2018/LM_Couette_R0500_%s_vel_fluc_prof.txt'%box)
    yd=d[:,0]; m=yd<=1.0001
    # Couette y/delta from 0 (wall) to 1 (centre)? check
    print('Couette yrange',yd.min(),yd.max())
    rep('Couette LM 500 '+box,yd,d[:,2],d[:,3],d[:,4],d[:,5],pts=(0.1,0.2,0.3,0.5,0.7,0.9,0.99))
