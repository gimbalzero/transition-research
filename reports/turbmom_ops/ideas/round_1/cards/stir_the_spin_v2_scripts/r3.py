from v2 import *
from load import rows,R
b=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_RSTE_k_prof.dat')
v=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_vel_fluc_prof.dat')
m=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat')
Re=1000.5; y=m[:,0]; q=prep_ch(dict(Re=Re,y=y,dU=m[:,3],uv=-v[:,5],uu=v[:,2],vv=v[:,3],ww=v[:,4]))
ball_tables(q)
p=np.load('ball_tied.npy'); a,cd,ct,A=p
rad,Sm,Q=radius(q,cd,ct)
eps=np.abs(b[:,7])*Re; k=v[:,8]
y0=q['y0']; r_at=np.interp(y,y0,rad)
Ce=eps*r_at/np.maximum(k,1e-12)**1.5
for yp in [5,15,30,50,100,200,400,600,800,1000]:
    i=np.argmin(abs(y*Re-yp)); print(yp,'r/d %.2f  r/h %.3f  eps r/K^1.5 %.3f'%(r_at[i]/y[i],r_at[i],Ce[i]))
print('tied homogeneous value Ce = a ct^2/1.55 =',a*ct**2/1.55, 'p=',p)
