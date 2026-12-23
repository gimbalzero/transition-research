from v2 import *
from load import rows,R
b=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_RSTE_k_prof.dat')
v=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_vel_fluc_prof.dat')
m=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat')
Re=1000.5; y=m[:,0]; q=prep_ch(dict(Re=Re,y=y,dU=m[:,3],uv=-v[:,5],uu=v[:,2],vv=v[:,3],ww=v[:,4])); ball_tables(q)
a,cd,ct,A=0.268,1.0,0.312/0.268,56.8; Ce=a*ct**2/1.55
rad,Sm,Q=radius(q,cd,ct); k=v[:,8]; yp=y*Re; y0=q['y0']
r=np.interp(y,y0,rad); eps=np.abs(b[:,7]); P=b[:,2]
sk=np.sqrt(k); nt=np.interp(y,y0,a*rad*np.sqrt(q['k0'])*(1-np.exp(-np.sqrt(q['k0'])*q['d0']*Re/A)))
q2=dict(q); q2['yv']=y; tau=spread(q,rad,a*rad*np.sqrt(q['k0'])*(1-np.exp(-np.sqrt(q['k0'])*q['d0']*Re/A))*Sm,y)
Sw=m[:,3]  # dU+/dy+
Pm=tau*Sw; em=Ce*k**1.5/(np.maximum(r,1e-12)*Re)+2*k/np.maximum(yp,1e-9)**2
dk=np.gradient(k,yp); dm=np.gradient((1+nt*Re)*dk,yp)
print(' y+   P_model/P_data  eps_model/eps_data  diff_model vs transport_data(+visc)')
for t in [3,6,10,15,20,30,50,100,200,500,800]:
    i=np.argmin(abs(yp-t)); print(f'{yp[i]:6.1f}  {Pm[i]/P[i]:.2f}   {em[i]/eps[i]:.2f}   {dm[i]:+.4f} vs {b[i,3]+b[i,4]+b[i,6]:+.4f}   eps_data {eps[i]:.4f}')

f=1-np.exp(-sk*y/(1/Re)/A) if False else 1-np.exp(-sk*np.minimum(y,2-y)*Re/A)
em2=Ce*k**1.5/(np.maximum(r,1e-12)*Re)*f+2*k/np.maximum(yp,1e-9)**2
print('repaired eps: ', ' '.join(f"{yp[np.argmin(abs(yp-t))]:.0f}:{(em2/eps)[np.argmin(abs(yp-t))]:.2f}" for t in [3,6,10,15,20,30,50,100,200,500,800]))
