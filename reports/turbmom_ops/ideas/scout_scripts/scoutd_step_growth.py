import numpy as np, csv
R='/home/user/transition-research/'
for f,lab in (('profiles_alpha0.csv','a0'),('profiles_alpha6.csv','a6')):
    rows=[r for r in csv.DictReader(l for l in open(R+'data/backstep_driver1985_profiles/'+f) if not l.startswith('#'))]
    keys=rows[0].keys()
    xs=sorted(set(float(r['x_H']) for r in rows))
    print(lab, list(keys)[:12])
    for s in xs:
        if s<0.9 or s>10: continue
        a=np.array([[float(r['y_H']),float(r['U']),float(r['uv']),float(r['uu']),float(r['vv'])] for r in rows if float(r['x_H'])==s])
        a=a[np.argsort(a[:,0])]; y,U,uv,uu,vv=a.T
        m=y<3.0; y,U,uv,uu,vv=y[m],U[m],uv[m],uu[m],vv[m]
        dU=np.gradient(U,y); dUs=np.convolve(dU,[.25,.5,.25],'same')
        kmin=np.argmin(U); sel=np.arange(len(y))>kmin
        ks=np.where(sel)[0][np.argmax(dUs[sel])]
        Uhi=U.max(); Ulo=U.min(); dw=(Uhi-Ulo)/dUs[ks]
        k=np.argmax(-uv); nut=-uv[k]/dUs[k]
        kk=0.75*(uu[k]+vv[k])
        print(f" x/H {s:5.1f} Uhi {Uhi:.3f} Ulo {Ulo:+.3f} lam {(Uhi-Ulo)/(Uhi+Ulo):.2f} dw {dw:.3f} nut {nut*1e3:.2f}e-3 ratio {nut/((Uhi-Ulo)*dw):.4f} -uv/k {-uv[k]/kk:.2f}")
