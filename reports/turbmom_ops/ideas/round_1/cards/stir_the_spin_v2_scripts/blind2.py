import numpy as np
from scipy.integrate import solve_ivp
exec(open('rot_f.py').read())
ts=[2,4,6,8,10,14]
for cG in [0,0.5]:
    for R in [0,-0.5,-1,-1.5,0.5]:
        z=[2/3,2/3,2/3,0,1/18]
        s=solve_ivp(rhs,[0,14],z,t_eval=ts,args=(8.147,-0.267,cG,R),method='LSODA',rtol=1e-9,atol=1e-13)
        K=s.y[:3].sum(0)/2; b=[s.y[0][3]/2/K[3]-1/3,s.y[1][3]/2/K[3]-1/3,s.y[2][3]/2/K[3]-1/3,s.y[3][3]/2/K[3]]
        print('F4 g',cG,'R',R,'K',K.round(2),'b at St8',np.round(b,3))
# second code for the ball-with-a-life: RK4
CEPS=0.312/1.55
def f(z,x,R):
    xx,yy,zz,xy=z;K=(xx+yy+zz)/2;e=CEPS*K;T=x
    return np.array([-2*(1+R)*xy-(xx-2*K/3)/T-2/3*e, 2*R*xy-(yy-2*K/3)/T-2/3*e, -(zz-2*K/3)/T-2/3*e, R*xx-(1+R)*yy-xy/T])
for R in [0,-0.5,0.5]:
    z=np.array([2/3,2/3,2/3,0.]);h=0.002
    for i in range(int(14/h)):
        k1=f(z,0.6073,R);k2=f(z+h/2*k1,0.5483,R);k3=f(z+h/2*k2,0.5483,R);k4=f(z+h*k3,0.5483,R);z=z+h/6*(k1+2*k2+2*k3+k4)
    print('RK4 R',R,'K(14)',round(z[:3].sum()/2,3))
