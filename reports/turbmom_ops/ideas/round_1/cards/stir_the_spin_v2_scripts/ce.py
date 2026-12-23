import numpy as np
from load import rows,R
b=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_RSTE_k_prof.dat')
y,yp,Pr,eps=b[:,0],b[:,1],b[:,2],b[:,7]
v=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_vel_fluc_prof.dat'); k=v[:,8]
m=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat'); S=m[:,3]
Re=1000.5
S2=np.gradient(S*Re,y)
d=y*(2-y)/2
for dd,nm in [(d,'harm')]:
    sk=np.sqrt(k); l=1/np.sqrt(1/(0.216*dd+1e-30)**2+np.abs(S2)/(0.346**2*np.maximum(sk,1e-9)))
    Ce=(np.abs(eps))*l/np.maximum(sk**3,1e-12)/Re   # eps+ in wall units -> per h: eps+*Re
    Ce=np.abs(eps)*Re*l/np.maximum(sk**3,1e-12)
    for t in [5,30,50,100,200,300,500,700,900,990]:
        i=np.argmin(abs(yp-t)); print(t,'Ce=%.3f'%Ce[i],'k+=%.2f eps+=%.4g P/eps=%.2f'%(k[i],eps[i],Pr[i]/abs(eps[i])))
