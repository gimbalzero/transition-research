import numpy as np,csv
D='/home/user/transition-research/data/hump_greenblatt2006/'
# SA
sa={}; cur=None
for line in open(D+'sa_cfl3d/nasahump_cfl3d_uv_noplenum_sa.dat'):
    if line.startswith('ZONE'): cur=float(line.split('=')[2].strip().strip('"')); sa[cur]=[]
    elif cur is not None and line.strip() and not line.startswith(('#','V')):
        sa[cur].append([float(v) for v in line.split()])
vel={}; cur=None
for line in open(D+'sa_cfl3d/nasahump_cfl3d_vel_noplenum_sa.dat'):
    if line.startswith('VARIABLES'): print(line.strip())
    if line.startswith('ZONE'): cur=float(line.split('=')[2].strip().strip('"')); vel[cur]=[]
    elif cur is not None and line.strip() and not line.startswith(('#','V')):
        vel[cur].append([float(v) for v in line.split()])
ex={}
for r in csv.DictReader(l for l in open(D+'profiles_piv.csv') if not l.startswith('#')):
    ex.setdefault(float(r['station']),[]).append([float(r[k]) for k in ('y_c','U','uu','vv','uv')])
for st in sorted(ex):
    e=np.array(ex[st]); 
    key=min(sa,key=lambda s:abs(s-st)); s=np.array(sa[key]); v=np.array(vel[min(vel,key=lambda q:abs(q-st))])
    ie=np.argmax(-e[:,4]); isa=np.argmax(-s[:,2])
    # SA U at the exp peak height
    print(f'x/c {st:4.2f} (SA zone {key}): exp -uv_pk {-e[ie,4]*1e3:6.2f} at y {e[ie,0]:.4f}; SA -uv_pk {-s[isa,2]*1e3:6.2f} at y {s[isa,1]:.4f}; ratio exp/SA {e[ie,4]/s[isa,2]:.2f}; exp Umin {e[:,1].min():+.3f}; SA Umin {v[:,2].min():+.3f}')
