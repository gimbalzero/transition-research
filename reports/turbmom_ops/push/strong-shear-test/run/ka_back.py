"""'Carried back without history' at second order: only the wanted wave is solved (others linear), so that dying small waves can't spoil it. args kx ky kz S T"""
from ka_all import *
if __name__=="__main__":
    k=tuple(int(x) for x in sys.argv[1:4]); Sx,T=map(float,sys.argv[4:6]); W=waves(6); e=strength((1,0,1),W); hf=[i for i in range(len(W)) if tuple(W[i])>(0,0,0)]; nst=int(max(48,8*Sx*T))//4*4
    with Pool(4) as p: r=p.map(one,[(k,W,Sx,T,hf[j::8],12,nst) for j in range(8)])
    o=e*sum(x[0] for x in r); n=abs(o).max()
    for x in (1e-5,1e-7):
        r=[]
        for J in (40,80,160):
            f=Loose(k,W,shear(Sx),.02,T,J,e*x,held=True); L=f.GL[0,::J//4,:,0].reshape(-1,3,3); r.append([(f.run(ev=1,**c)[::J//4]-L)/x for c in (dict(sc=2),dict())])
        for i,nm in enumerate(("carried back","printed")): print("strength %.0e %-13s by age"%(x,nm),[["%.1e"%(abs(b[i]-o)[j].max()/n) for j in range(1,5)] for b in r],"extrapolated %.1e"%(abs((4*r[2][i]-r[1][i])/3-o).max()/n),flush=True)
