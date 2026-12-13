import numpy as np
def load(f):
    return np.array([[float(x) for x in l.split()] for l in open(f) if l.strip() and not l.lstrip().startswith(('%','#'))])
cases={'ch1000':'wall_budget_dns/channel_lee_moser/LM_Channel_1000_%s.dat','ch5200':'wall_budget_dns/channel_lee_moser/LM_Channel_5200_%s.dat',
 'cou500_100':'couette_dns_lee_moser2018/LM_Couette_R0500_100PI_%s.txt','cou500_20':'couette_dns_lee_moser2018/LM_Couette_R0500_020PI_%s.txt'}
pts={}
for c,pat in cases.items():
    f=load(pat%'vel_fluc_prof'); b=load(pat%'RSTE_k_prof'); m=load(pat%'mean_prof')
    assert np.allclose(f[:,0],b[:,0]) and np.allclose(f[:,0],m[:,0])
    sel=(f[:,0]>=0.1)&(f[:,0]<=0.95)&(f[:,1]>=30)
    uu,vv,ww,uv,k=[f[sel,i] for i in (2,3,4,5,8)]
    eta=abs(m[sel,3]*k/b[sel,7]); pe=abs(b[sel,2]/b[sel,7])
    pts[c]=(f[sel,0],eta,pe,(uu-vv)/k,-uv/k,vv/k,uu/k,ww/k)
print("matched pairs channel vs Couette: |d eta|<5%, |d P/eps|<0.05")
for cc in ('ch1000','ch5200'):
  for cu in ('cou500_100','cou500_20'):
    A=pts[cc];B=pts[cu];best=[]
    for i in range(len(A[0])):
        for j in range(len(B[0])):
            if abs(A[1][i]/B[1][j]-1)<0.05 and abs(A[2][i]-B[2][j])<0.05:
                best.append((A[0][i],B[0][j],A[1][i],A[2][i],A[3][i],B[3][j],A[4][i],B[4][j],A[5][i],B[5][j]))
    if best:
        best=np.array(best)
        print(cc,cu,"n=%d"%len(best))
        print("  ych %.2f-%.2f ycou %.2f-%.2f eta %.2f-%.2f P/e %.2f-%.2f"%(best[:,0].min(),best[:,0].max(),best[:,1].min(),best[:,1].max(),best[:,2].min(),best[:,2].max(),best[:,3].min(),best[:,3].max()))
        r=best[:,5]/best[:,4]
        print("  N/k ch %.3f-%.3f cou %.3f-%.3f ratio cou/ch %.2f-%.2f median %.2f"%(best[:,4].min(),best[:,4].max(),best[:,5].min(),best[:,5].max(),r.min(),r.max(),np.median(r)))
        r2=best[:,7]/best[:,6]; r3=best[:,9]/best[:,8]
        print("  -uv/k ratio cou/ch %.2f-%.2f median %.2f ; vv/k ratio %.2f-%.2f median %.2f"%(r2.min(),r2.max(),np.median(r2),r3.min(),r3.max(),np.median(r3)))
