# where does r* get its push from? by band: gain, loss, viscosity, lift, push; and lowest eigenvalue of push
import sys,os
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path[:0]=[__file__.rsplit("/reports/",1)[0]+"/src",__file__.rsplit("/",1)[0]]
import numpy as np
from k7 import state
from turbmom.loglayer import *
from turbmom.loglayer_rounds import *
h=Heights(.03,20,.24,1.2); P=Pairs(h,3,dp=.14,far=.2,plow=h.yr[0])
X=Exchange(P,Ages(.03,.35,8),Ages(.05,.35,8/.03),.09,3,workers=1); 
np.set_printoptions(precision=2,suppress=True,linewidth=200)
for B,s in ((20,1.),(100,1.),(100,4.),(100,.25)):
    M=Memory(X,1/B,False,1e-6,2); r=state(h,P.tin,s); go=Rounds(X,M,htol=2e-2,hmost=5); ev=go.evaluate(r)
    f=go.change(r,ev)[0]; I=go.stress(r)
    visc=np.array([-(h.visc@a+a@h.visc)/B for a in r]); gain=ev[0]+herm(ev[0])
    loss=np.array([(lambda y:y+herm(y))(go.loss(ev[1],ev[2],r[t],t)) for t in range(3)])
    print('B',B,'s',s,'I',I,'energy',go.cells(r).sum(),'edges',BANDS[1:-1])
    for n,z in (('gain',gain),('loss',loss),('visc',visc),('net need of push',-f)): print(f'{n:18s}',go.cells(z).sum(0)/(2*I))
    print('push eig low/high by dir',[tuple(np.linalg.eigvalsh(-a)[[0,-1]]) for a in f],flush=True)
