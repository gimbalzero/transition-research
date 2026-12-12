import numpy as np,csv
D='/home/user/transition-research/data/'
sa={}; cur=None
for line in open(D+'tmr_backstep/backstep_cfl3d_uv_sa.dat'):
    if line.startswith('ZONE'):
        t=line.split('=')[2].strip().strip('"').replace('approx','').strip(); cur=float(t); sa[cur]=[]
    elif cur is not None and line.strip() and not line.startswith(('#','V')):
        sa[cur].append([float(v) for v in line.split()])
rows=[r for r in csv.DictReader(l for l in open(D+'backstep_driver1985_profiles/profiles_alpha0.csv') if not l.startswith('#'))]
print(rows[0].keys())
ex={}
for r in rows: ex.setdefault(float(r['x_H']),[]).append(r)
for st in sorted(sa):
    s=np.array(sa[st]); isa=np.argmax(-s[:,2])
    k=min(ex,key=lambda q:abs(q-st)); e=ex[k]
    uv=np.array([float(r['uv']) for r in e]); y=np.array([float(r['y_H']) for r in e])
    ie=np.argmax(-uv)
    print(f'x/H {st:5.1f} (exp {k}): exp -uv_pk {-uv[ie]*1e3:6.2f} at y {y[ie]:.3f}; SA {-s[isa,2]*1e3:6.2f} at y {s[isa,1]:.3f}; exp/SA {uv[ie]/s[isa,2]:.2f}')
