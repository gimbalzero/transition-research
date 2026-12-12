import numpy as np, re, sys, csv
# Mehta r=0.5, last stations: a1 and Ruv at the uv peak
t=open('/home/user/transition-research/data/mixing_layer_mehta1991/SHL02_C01.dat').read()
blocks=re.split(r"LEGEND = '([^']*)'",t)
for k in range(1,len(blocks),2):
    lab=blocks[k]; rows=[l.split() for l in blocks[k+1].splitlines() if re.match(r'\s+-?\d',l)]
    a=np.array([[float(v) for v in r[:9]] for r in rows if len(r)>=9])
    if a.size==0: continue
    i=np.argmax(np.abs(a[:,5]))
    uu,vv,uv=a[i,3],a[i,4],a[i,5]
    print('Mehta r=0.5',lab,' -uv/dU2 %.4f  a1(0.75(uu+vv)) %.2f  Ruv %.2f  uu/vv %.2f'%(abs(uv),abs(uv)/(0.75*(uu+vv)),abs(uv)/np.sqrt(uu*vv),uu/vv))
