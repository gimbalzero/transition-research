from f9 import *
import sys, time
sys.path.insert(0,'/home/user/transition-research/tools')
from b1d_row_guard import RowGuard
CF={'ball':7.436,'local':16.46}
g=RowGuard('anouk2 carried struts')
def up(yp): return 2.44*np.log(1+yp*0.41)+5.2*(1-np.exp(-yp/11)-(yp/11)*np.exp(-yp/3))
def cp_inputs(H,t2,U2):
    return dict(Re_d=float(abs(U2)*2*H), G=float((1+t2)/U2**2))
def estimate(H,t2):
    h1=2*H/(1+t2); h2=2*H-h1; u2=np.sqrt(t2)
    return up(h1)-u2*up(h2*u2)
for a in sys.argv[1:]:
    mode,H,t2,d0,gr,om,itm=a.split(':'); H=float(H); t2=float(t2)
    ftot=lambda y: 1-(1+t2)*y/(2*H)
    U2=estimate(H,t2)
    with g.solve('couette_poiseuille',**cp_inputs(H,t2,U2)) as s:
        r=channel_solve(H,mode,CF[mode],C[mode],ftot,float(d0),float(gr),H/(40 if float(gr)>1.06 else 60),om=float(om),itmax=int(itm))
        yf=r['yf'];S=r['S']; U=np.concatenate([[0],np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(yf))])
        Ub=np.trapezoid(U,yf)/(2*H)
        s.result(**cp_inputs(H,t2,U[-1]),Re_q=float(Ub*2*H))
    y0=2*H/(1+t2)
    im=np.argmax(U); 
    k=np.nonzero((S[:-1]>0)&(S[1:]<=0)&(yf[:-1]>0.3*H)&(yf[:-1]<1.8*H))[0]
    ym=[float(yf[i]-S[i]*(yf[i+1]-yf[i])/(S[i+1]-S[i])) for i in k]
    Pi=r['Pi']; kp=np.nonzero(np.diff(np.sign(Pi[1:-1]))!=0)[0]+1
    yP=[float(yf[i]-Pi[i]*(yf[i+1]-yf[i])/(Pi[i+1]-Pi[i])) for i in kp if 0.3*H<yf[i]<1.8*H]
    print('RES',mode,H,t2,'n',r['P'].n,'it',r['it'],'err %.1e'%r['err'],'U2est %.2f U2 %.2f'%(U2,U[-1]),'total zero/H',round(y0/H,4),
          'Pi zero/H',[round(v/H,4) for v in yP],'U max/H',[round(v/H,4) for v in ym],'offset (zero-max)/H',[round((y0-v)/H,4) for v in ym])
    np.savez(f'cp_{mode}_{int(H)}_{t2}_{gr}.npz',yf=yf,U=U,S=S,Pi=Pi)
g.close()
