import numpy as np
from scipy.optimize import least_squares
from v2 import *
from load import rows,R
b=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_RSTE_k_prof.dat')
v=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_vel_fluc_prof.dat')
m=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat')
Re=1000.5; y=m[:,0]; q=prep_ch(dict(Re=Re,y=y,dU=m[:,3],uv=-v[:,5],uu=v[:,2],vv=v[:,3],ww=v[:,4])); ball_tables(q)
a=0.268; ct=0.312/a; Ce=a*ct**2/1.55
rad,_,_=radius(q,1.0,ct); r=np.interp(y,q['y0'],rad); k=v[:,8]; yp=y*Re; eps=np.abs(b[:,7])
sel=np.unique([np.argmin(abs(yp-t)) for t in np.geomspace(3,600,30)])
def model(Ae): return Ce*k**1.5/np.maximum(r,1e-12)/Re*(1-np.exp(-np.sqrt(k)*np.minimum(y,2-y)*Re/Ae))+2*k/np.maximum(yp,1e-9)**2
s=least_squares(lambda p: np.log(model(p[0])/eps)[sel],[60],bounds=([1],[2000]))
Ae=s.x[0]; print('A_e',round(Ae,1),'rms ln',round(float(np.sqrt(np.mean(s.fun**2))),3),'ratio',[(int(t),round(float((model(Ae)/eps)[np.argmin(abs(yp-t))]),2)) for t in [3,6,10,15,20,30,50,100,200,500]])
