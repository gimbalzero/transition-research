from v2 import *
import v2
chs=list(CH.values())
def F5q(p,q):   # size from the spin at the eddy's centre only
    qq=dict(q); S0=np.interp(q['y0'],q['ye'],q['Se']); qq['M2']=np.repeat((S0**2)[:,None],NR,1)
    return F5(p,qq)
tied=lambda a,cd,A: [a,cd,0.312/a,A]
g=lambda p,q: F5q(tied(p[0],1.0,p[1]),q)
s=least_squares(res,[0.27,57],bounds=([0.05,5],[1.0,300]),args=(g,chs),x_scale=[0.3,30])
p=tied(s.x[0],1.0,s.x[1]); print('F5q point-spin size',np.round(p,3),'ch',round(rms(s.fun),3),'|',bl_line(F5q,p))
# F6: size from carried turning rate W = eps/K (measured dissipation, channel Re 1000 budget)
from load import rows,R
b=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_RSTE_k_prof.dat')
v=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_vel_fluc_prof.dat')
m=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat')
Re=1000.5; y=m[:,0]; q=prep_ch(dict(Re=Re,y=y,dU=m[:,3],uv=-v[:,5],uu=v[:,2],vv=v[:,3],ww=v[:,4])); ball_tables(q)
W=np.abs(b[:,7])*Re/np.maximum(v[:,8],1e-12); W[0]=W[1]
def F6(p,q):
    a,ct,A=p; Wq=np.interp(q['y0'],np.r_[y,2-y[::-1][1:]],np.r_[W,W[::-1][1:]])
    qq=dict(q); qq['M2']=np.repeat((Wq**2)[:,None],NR,1)
    return F5([a,1.0,ct,A],qq)
s=least_squares(res,[0.27,0.3,57],bounds=([0.02,0.02,1],[2,30,400]),args=(F6,[q]),x_scale=[0.3,0.3,30])
print('F6 carried W (Re1000 only)',s.x.round(3),'rms',round(rms(s.fun),3))
# homogeneous shear: W/S = 2|b12|/(P/e) -> a ct implied
print('tie implies a*ct =',0.312*0.312/1.55,' fitted a*ct',s.x[0]*s.x[1])
s2=least_squares(res,[0.27,0.3,57],bounds=([0.02,0.02,1],[2,30,400]),args=(F5q,[q]) ) if False else None
g=lambda p,q: F6([p[0],0.0628/p[0],p[1]],q)
s=least_squares(res,[0.27,57],bounds=([0.02,1],[2,400]),args=(g,[q]),x_scale=[0.3,30]); print('F6 tied',s.x.round(3),'rms',round(rms(s.fun),3))
