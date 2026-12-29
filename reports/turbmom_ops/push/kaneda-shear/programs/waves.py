import sys,numpy as np; sys.argv_=sys.argv; T0=float(sys.argv[1]); src=open(sys.argv[2]).read().replace("\nmain()\n","\n"); exec(src)
for f,d in zip(sys.argv[3::2],sys.argv[4::2]):
    S=form(f,T0); a=np.fromfile(d); D=a[2:].reshape(-1,21); fo={}
    for t,b in S:
        for x in b: fo[key(x[:3])]=fo.get(key(x[:3]),0)+x[3:].reshape(3,3)/len(S)
    dr={key(x[:3]):(x[3:12].reshape(3,3),x[12:].reshape(3,3)) for x in D}; Ed=sum(np.trace(v[0]) for v in dr.values()); print(f)
    g={}
    for k,(R,e) in dr.items():
        c='streaks n1=0' if k[0]==0 else 'n1>0'; g.setdefault(c,[0,0,0,0]); g[c][0]+=np.trace(fo[k]); g[c][1]+=np.trace(R); g[c][2]+=2*fo[k][0,1]; g[c][3]+=2*R[0,1]
    for c,v in g.items(): print(f"  {c:13s} energy {v[0]:.3f}/{v[1]:.3f} = {v[0]/v[1]:.3f}   u1u2 {v[2]:.4f}/{v[3]:.4f} = {v[2]/v[3]:.3f}")
    for k in sorted(dr,key=lambda k:-np.trace(dr[k][0]))[:4]: print("  wave",k,"form 11 22 33 12",np.round([fo[k][0,0],fo[k][1,1],fo[k][2,2],fo[k][0,1]],4),"draws",np.round([dr[k][0][0,0],dr[k][0][1,1],dr[k][0][2,2],dr[k][0][0,1]],4),"err",np.round(dr[k][1][0,0],4))
