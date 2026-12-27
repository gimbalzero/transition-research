"""AFTER the main reading was seen; numerics only, no word. By the coordinator (04:54 UTC) only the change from the cut before is printed, nothing against the exact answer; logs/cuts_3to5.log is from before that. Does the form settle as more waves are solved (|n_i| <= W)?  48 ages, main setting. args: W..."""
from verdict import *
t0=1.1261; W=waves(6); e=strength((1,0,1),W); ages=np.arange(17)/8*t0; g,t=load('MAIN'); pk=st(g.real.mean((0,1))).max(); old={}
for w in map(int,sys.argv[1:]):
    G=forms((1,0,1),W,8/t0,2*t0,e,ages,MAIN,J=48,Wn=w)
    for n,x in G.items(): print("W %d %-21s stretch from .5"%(w,n),r3(st(x)[4:]),"\n     change from the last cut by age",(r3(st(x-old[n])/pk)+" largest %.4f"%(st(x-old[n]).max()/pk)) if n in old else "(first)",flush=True); old[n]=x; np.save(HERE+'/logs/cut_W%d_%s.npy'%(w,'given' if 'given' in n else 'GR'),x)
