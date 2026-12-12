import numpy as np, re, csv
def zones(f):
    out={}; cur=None
    for l in open(f):
        if l.startswith('ZONE'): cur=l.split('"')[1]; out[cur]=[]
        elif cur and re.match(r'\s*-?\d',l): out[cur].append([float(v) for v in l.split()])
    return {k:np.array(v) for k,v in out.items()}
H='/home/user/transition-research/data/hump_greenblatt2006/'
v=zones(H+'sa_cfl3d/nasahump_cfl3d_vel_noplenum_sa.dat'); u=zones(H+'sa_cfl3d/nasahump_cfl3d_uv_noplenum_sa.dat')
rows=list(csv.DictReader([l for l in open(H+'profiles_piv.csv') if not l.startswith('#')]))
print(rows[0].keys())
for st in ('0.65','0.66','0.8'):
    pr=[r for r in rows if abs(float(r[list(r.keys())[0]])-float(st))<1e-3]
    if pr:
        k=list(pr[0].keys()); y=np.array([float(r['y_c']) if 'y_c' in r else float(r[k[1]]) for r in pr])
        print('PIV',st,'n',len(pr),'keys',k)
        uv=np.array([float(r['uv']) for r in pr]); U=np.array([float(r['U']) for r in pr])
        i=np.argmin(uv); print('  PIV peak -uv %.4f at y %.4f ; ymin %.4f U(ymin) %.3f'%(-uv[i],y[i],y.min(),U[np.argmin(y)]))
    z='x/c='+st
    if z in u:
        b=u[z]; m=b[:,1]<0.2; b=b[m]; i=np.argmin(b[:,2]); print('SA',st,'peak -uv %.4f at y %.4f'%(-b[i,2],b[i,1]))
        a=v[z]; 
        for yy in (0.118,0.12,0.125,0.13,0.14): print('   SA y %.3f U %.3f uv %.4f'%(yy,np.interp(yy,a[:,1],a[:,2]),np.interp(yy,b[:,1],b[:,2])))
        if pr:
            for yy in (0.118,0.12,0.125,0.13,0.14): print('   PIV y %.3f U %.3f uv %.4f'%(yy,np.interp(yy,y[np.argsort(y)],U[np.argsort(y)]),np.interp(yy,y[np.argsort(y)],uv[np.argsort(y)])))
