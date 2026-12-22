# POST HOC variant of S2 (declared after S2 was seen): equilibrium time scale from P=eps, s^2 = c*b - c^2*m
import numpy as np
exec(open('screen.py').read().split("print('S1')")[0])
c=0.4/1.8; g2=np.linspace(0.3,0.8,11)
import re
for Re in ['500','1140','2000']:
    def kk(N):
        a=np.loadtxt(D+f'rotating_pipe_dns/stats_inn_Retau{Re}_N{N}.dat',comments='#')
        d=pipe(Re,N); yc=a[:,1]; Ret=None
        r=yc.max()  # placeholder
        x=d['x']; k=.5*(a[:,5]**2+a[:,6]**2+a[:,7]**2)
        xa=(d['r'].size and x)
        order=np.argsort(-yc); k=k[order]
        return d,k
    d0,k0=kk('0'); s0=np.interp(g2,d0['x'],d0['uv']/k0)
    for N in ['0.25','0.5','1','2','4']:
        d,k=kk(N); f=lambda q:np.interp(g2,d['x'],q)
        s=f(d['uv']/k); b=f(d['v2']/k); q=f(d['V']/d['r']); Vp=f(np.gradient(d['V'],d['r'])); Up=f(d['Up'])
        m=1.4*q*(0.4*Vp+q)/0.16/Up**2
        sm=np.sqrt(np.maximum(c*b-c*c*m,0)); sm0=np.sqrt(c*np.interp(g2,d0['x'],d0['v2']/k0))
        print(Re,N,'s/s0 DNS %.2f model %.2f (median) ; m median %.1f'%(np.median(s/s0),np.median(sm/sm0),np.median(m)))
