import numpy as np
def load(f):
    return np.array([[float(x) for x in l.split()] for l in open(f) if l.strip() and not l.lstrip().startswith(('%','#'))])
cases={'ch1000':('wall_budget_dns/channel_lee_moser/LM_Channel_1000_%s.dat',('vel_fluc_prof','RSTE_k_prof','mean_prof')),
       'ch5200':('wall_budget_dns/channel_lee_moser/LM_Channel_5200_%s.dat',('vel_fluc_prof','RSTE_k_prof','mean_prof')),
       'cou500':('couette_dns_lee_moser2018/LM_Couette_R0500_100PI_%s.txt',('vel_fluc_prof','RSTE_k_prof','mean_prof'))}
print("case  y/d   Sk/eps  P/eps  N/k   -uv/k  N/-uv  (uu-ww)/k  (ww-vv)/k")
for c,(pat,fs) in cases.items():
    f=load(pat%fs[0]); b=load(pat%fs[1]); m=load(pat%fs[2])
    for p in (0.2,0.3,0.5,0.7,0.9):
        i=np.argmin(abs(f[:,0]-p)); j=np.argmin(abs(b[:,0]-p)); q=np.argmin(abs(m[:,0]-p))
        uu,vv,ww,uv,k=f[i,2],f[i,3],f[i,4],f[i,5],f[i,8]
        eps=-b[j,7]; P=b[j,2]; S=m[q,3]
        print("%s %.2f  %6.2f  %5.2f  %5.3f  %5.3f  %5.2f  %6.3f  %6.3f"%(c,f[i,0],S*k/eps,P/eps,(uu-vv)/k,-uv/k,(uu-vv)/-uv,(uu-ww)/k,(ww-vv)/k))
