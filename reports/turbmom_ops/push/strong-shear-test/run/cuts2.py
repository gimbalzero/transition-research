"""Continues cuts.py from the saved answers: cut 11 and 12 (each against the one before), and 80 against 48 ages at cut 10. Prints only the change. args: 11 | 12 | ages"""
from verdict import *
t0=1.1261; W=waves(6); e=strength((1,0,1),W); ages=np.arange(17)/8*t0; pk=st(load('MAIN')[0].real.mean((0,1))).max(); a=sys.argv[1]
w,J,ref=(10,80,10) if a=="ages" else (int(a),48,int(a)-1)
for n,c in MAIN.items():        # one average at a time, for memory
    s='given' if 'given' in n else 'GR'; x=forms((1,0,1),W,8/t0,2*t0,e,ages,{n:c},J=J,Wn=w)[n]; np.save(HERE+'/logs/cut_W%d%s_%s.npy'%(w,'_80ages' if J==80 else '',s),x); d=st(x-np.load(HERE+'/logs/cut_W%d_%s.npy'%(ref,s)))/pk
    print("W %d, %d ages, against W %d, 48 ages  %-21s change by age"%(w,J,ref,n),r3(d),"largest %.4f"%d.max(),flush=True)
