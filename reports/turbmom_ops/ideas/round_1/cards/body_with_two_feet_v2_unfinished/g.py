exec(open('t1.py').read().split("for mode in")[0])
for Re in (550,2000):
    for kw in (dict(),dict(d0=0.15,g=1.04,dmax=None)):
        if kw: kw['dmax']=hj(Re)['Ret']/80
        d,P,G=chan_inputs(Re,'ball',**kw); Pi,R,psi,it,err=apriori(P,G,7.436,C['ball']); n=len(P.yf)//2
        print(Re,P.n,[round(float(np.interp(v,P.yf[:n+1],Pi[:n+1])),4) for v in (5,15,100,0.2*d['Ret'],0.5*d['Ret'])])
