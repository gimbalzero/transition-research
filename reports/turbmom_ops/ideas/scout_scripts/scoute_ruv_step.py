import csv, numpy as np
R='/home/user/transition-research/data/backstep_driver1985_profiles/'
for a in (0,6):
  p=list(csv.DictReader([l for l in open(R+f'profiles_alpha{a}.csv') if not l.startswith('#')]))
  for x in sorted(set(float(r['x_H']) for r in p)):
    g=[r for r in p if float(r['x_H'])==x]
    uv=np.array([float(r['uv']) for r in g]); uu=np.array([float(r['uu']) for r in g]); vv=np.array([float(r['vv']) for r in g])
    i=np.argmin(uv); w=uv<0.5*uv[i]
    print('step a%d x/H %5.1f Ruv %.2f  a1(band) %.2f'%(a,x,-uv[i]/np.sqrt(uu[i]*vv[i]), -uv[w].sum()/(0.75*(uu[w]+vv[w])).sum()))
