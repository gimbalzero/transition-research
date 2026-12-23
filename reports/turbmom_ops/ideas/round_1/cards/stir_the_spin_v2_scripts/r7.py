from s7 import *
g=RowGuard("freya-F5b")
for Re,Ns in [(750,(61,121,181)),(1500,(121,181))]:
    out=run({},Re,Ns,g,label='F5b')
    y,S,K,ub=out[-1]; U=np.concatenate([[0],np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(y))]); yp=y*Re
    print(' U+ at y+ 5,10,30,100:',np.interp([5,10,30,100],yp,U).round(2),' K+ 5,15,30,100:',np.interp([5,15,30,100],yp,K).round(2))
g.close()
