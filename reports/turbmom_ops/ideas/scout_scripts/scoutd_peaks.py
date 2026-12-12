import numpy as np, csv
R0='/home/user/transition-research/'
rows=[r for r in csv.DictReader(l for l in open(R0+'data/backstep_driver1985_profiles/profiles_alpha0.csv') if not l.startswith('#'))]
for s in (0.0,1.0,2.0,3.0,4.0,6.0):
    a=np.array([[float(r['y_H']),float(r['uv']),float(r['uu']),float(r['vv'])] for r in rows if float(r['x_H'])==s])
    k=np.argmax(-a[:,1]); print(f"step data x/H {s}: -uv_pk {-a[k,1]*1e3:.2f}e-3 at y {a[k,0]:.2f}; k_pk~ {0.75*(a[k,2]+a[k,3])*1e3:.1f}e-3")
exec(open('sa_step.py').read().split('for s in')[0])
for s in ('-4','1','4','6'):
    key='approx -4' if s=='-4' else s
    u=UV[key]; m=u[:,1]<3; k=np.argmax(-u[m,2]); print(f"step SA x/H {s}: -uv_pk {-u[m,2][k]*1e3:.2f}e-3 at y {u[m,1][k]:.2f}")
