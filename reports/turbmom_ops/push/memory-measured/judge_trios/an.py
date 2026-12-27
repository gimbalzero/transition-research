"""my own statistics from tab and npz: whole-chain jackknife, other cuts, pointwise f"""
import numpy as np,sys
W='/tmp/claude-0/s/114099247258/scratchpad/mirela_work';P='/tmp/claude-0/s/114099247258/scratchpad/mirela/reports/turbmom_ops/push/memory-measured'
from scipy.interpolate import PchipInterpolator as I
F=np.geomspace(.25,4,17)
for s in sys.argv[1:]:
    q=np.load(W+'/tab%s.npz'%s); t,tab=q['t'],q['tab']; z=np.load(P+'/set%s.npz'%s); d=z['dF'].astype(float); sd=z['seed']; base=tab[8]
    def lf(m,cut,neg=True):
        out=[]
        for i in range(4):
            b=base[i]/base[i][0]; low=np.nonzero(b<=cut)[0]; n=low[0]+1 if len(low) else len(t); w=np.full(n,t[1]); w[0]=w[-1]=t[1]/2
            c=m[:,i]/m[0,i]; c=c if neg else np.maximum(c,0); tb=(tab[:,i,:n]/tab[:,i,:1])@w; out.append(float(I(tb,np.log(F))(np.clip(c[:n]@w,tb[0],tb[-1]))))
        return np.array(out)
    print('set',s,'windows',len(sd))
    for cut in (.05,.1,.2,.5,.8):
        a=lf(d.mean(0),cut); ch=np.array([lf(d[sd==c].mean(0),cut) for c in np.unique(sd)]); D=ch[:,2]-ch[:,0]
        g=np.concatenate([np.array_split(np.nonzero(sd==c)[0],max(1,(sd==c).sum()//6)) for c in np.unique(sd)]) if 0 else [x for c in np.unique(sd) for x in np.array_split(np.nonzero(sd==c)[0],max(1,(sd==c).sum()//6))]
        J=np.array([lf(d[np.setdiff1d(np.arange(len(sd)),x)].mean(0),cut) for x in g]); m=len(g); se=lambda v: np.sqrt((m-1)/m*((v-v.mean(0))**2).sum(0))
        print(' cut %.2f f'%cut,np.exp(a).round(3),'se(blocks of 6-7)',se(J).round(3),'D_L %.3f +- %.3f'%(a[2]-a[0],se(J[:,2]-J[:,0])),'by chain',D.round(3),'f neg->0',np.exp(lf(d.mean(0),cut,False)).round(3))
    c=d.mean(0); 
    for i,n in enumerate('LMES'):
        r=[]
        for j in range(1,11):
            y=np.log(tab[:,i,j]/tab[:,i,0]); v=c[j,i]/c[0,i]; r.append(np.exp(np.interp(np.log(v),y,np.log(F))) if v>0 else np.nan)
        print('  pointwise f',n,np.round(r,3))
