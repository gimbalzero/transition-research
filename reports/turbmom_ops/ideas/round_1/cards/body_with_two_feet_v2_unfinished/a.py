import numpy as np
txt=open('/home/user/transition-research/reports/turbmom_ops/ideas/round_1/datapack.txt').read()
for f,R,key in (('p9_ball_3327_1.08',3327.5,'R+ = 3327.5'),('p9_ball_3327_1.05',3327.5,'R+ = 3327.5'),('p9_ball_19778_1.08',19778,'R+ = 19778'),('p9_ball_127920_1.08',127920,'R+ = 1.2792e+05'),('p9_local_3327_1.08',3327.5,'R+ = 3327.5'),('p9_local_19778_1.08',19778,'R+ = 19778')):
    z=np.load(f+'.npz'); p=np.array([l.split() for l in txt.split('profile, '+key)[1].split('\n')[2:16]],float)
    e=np.interp(p[:,1],z['yf'],z['U'])-p[:,2]
    yf=z['yf'];S=z['S'];w=yf/R
    wig=[float(a) for a in (np.mean(np.abs(np.diff(S[(w>lo)&(w<hi)],2)))*R for lo,hi in ((0.05,0.3),(0.3,0.7),(0.7,0.98)))]
    print(f,'rms U+ %.3f'%np.sqrt(np.mean(e*e)),'max %.2f'%np.max(np.abs(e)),'wiggle (2nd diff of S*R) by band',np.round(wig,2))
