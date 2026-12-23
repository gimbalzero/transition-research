import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
CEPS=0.312/1.55          # eps = CEPS*K*S : the carried ball's own dissipation in plain shear
def rhs(t,z,x,R):
    S=1.0; T=x/S
    R_=np.array([[z[0],z[3],0],[z[3],z[1],0],[0,0,z[2]]]); K=np.trace(R_)/2
    M=np.array([[0,-(1+R),0],[R,0,0],[0,0,0]])*S
    eps=CEPS*K*S
    d=M@R_+R_@M.T-(R_-2*K/3*np.eye(3))/T-2/3*eps*np.eye(3)
    return [d[0,0],d[1,1],d[2,2],d[0,1]]
def run(x,R,ts):
    s=solve_ivp(rhs,[0,max(ts)],[2/3,2/3,2/3,0],t_eval=ts,args=(x,R),rtol=1e-10,atol=1e-13)
    Rxx,Ryy,Rzz,Rxy=s.y; K=(Rxx+Ryy+Rzz)/2
    return K, np.array([Rxx/(2*K)-1/3,Ryy/(2*K)-1/3,Rzz/(2*K)-1/3,Rxy/(2*K)])
x=brentq(lambda x: run(x,0,[200])[1][3,0]+0.156,0.2,3)
print('x fitted to plain shear b12:',round(x,4),'late b11,b22,b33,b12',run(x,0,[200])[1][:,0].round(3))
ts=[2,4,6,8,10,14]
for R in [0,-0.5,-1,-1.5,0.5]:
    for xf in [1/1.5,1,1.5]:
        K,b=run(x*xf,R,ts); print(f'R={R:5} x*{xf:.2f} K/K0 at St {ts}:',K.round(2),' b11,b22,b33,b12 at St8:',b[:,3].round(3),' late b:',run(x*xf,R,[60])[1][:,0].round(3),flush=True)
