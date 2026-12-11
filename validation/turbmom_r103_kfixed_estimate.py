"""Result 103: the discriminator's data-only k-fixed estimate (the B prediction), committed so it can be reproduced.
Written by the discriminator for reports/turbmom_ops/discriminator/R103_design.md; only the import paths changed.
It holds R1's nu_t and k fixed (nu_t/DNS ratios at 9 points and U_c+ from the R99 log) and scales nu_t with the
length; drag error from the integral of 1/(nu + nu_t)."""
import sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r98_couette_oracle as R98
from turbmom.klwidth import LW7
a=2*LW7
D=np.array([0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9])
r1ratio={'couette509':[0.842,0.940,0.992,0.980,0.922,0.839,0.757,0.695,0.675],
         'couette989':[0.929,1.032,1.043,1.000,0.920,0.828,0.742,0.681,0.659]}
velR1={'couette509':20.6309,'couette989':22.2831}
logged={'couette509':dict(DEF=-16.02,R1=-7.15,R2=-3.83,ORA=-3.88),'couette989':dict(DEF=-14.76,R1=-6.43,R2=-3.22,ORA=-2.91)}
C=R98.cases()
for tag in ('couette509','couette989'):
    c=C[tag]; rt=c['retau']; nu=1/rt
    y=np.linspace(0.05,1.0,20001)
    nd=np.interp(y,c['beta'],c['nut'])
    nR1=nd*np.interp(y,D,r1ratio[tag])
    w=np.clip((y-0.35)/0.10,0,1)
    ld=c['lam_dns'](y)
    ay=a*y; g=(1+(ay/2.0)**2)**-0.5
    m=(1-w)+w*ld/ay
    blend=lambda L:(L**-2+2.0**-2)**-0.5
    L={'R1':ay,'DEF':ay*g,'R2':ay*m,
       'Xb_mult':ay*g*m,'Xc_addinc':ay*g+w*(ld-ay),'Xd_blendR2':blend(ay*m),'Xa_fullDNS':(1-w)*ay*g+w*ld}
    est={}
    for k_,Lr in L.items():
        nt=nR1*Lr/ay
        dv=np.trapezoid(1/(nu+nt)-1/(nu+nR1),y)
        v=velR1[tag]+dv
        est[k_]=100*((c['target']/v)**2-1)
    print(tag,' '.join(f"{k}:{v:+.2f}" for k,v in est.items()), ' logged',logged[tag])
    e=est
    print('  fwd cap DEF->R1 %+.2f  fwd core R1->R2 %+.2f'%(e['R1']-e['DEF'],e['R2']-e['R1']))
    for X in ('Xb_mult','Xc_addinc','Xd_blendR2','Xa_fullDNS'):
        core=e[X]-e['DEF']; cap=e['R2']-e[X]
        print(f"  {X}: rev core DEF->X {core:+.2f}  rev cap X->R2 {cap:+.2f}  interaction I=(X-DEF)-(R2-R1) {core-(e['R2']-e['R1']):+.2f}")
    # pure algebraic interaction in rough analytic: share of core in dv
print('--- vel-space interaction (wall units) and shares by region')
for tag in ('couette509','couette989'):
    c=C[tag]; rt=c['retau']; nu=1/rt
    y=np.linspace(0.05,1.0,20001)
    nR1=np.interp(y,c['beta'],c['nut'])*np.interp(y,D,r1ratio[tag])
    w=np.clip((y-0.35)/0.10,0,1); ld=c['lam_dns'](y); ay=a*y; g=(1+(ay/2.0)**2)**-0.5; m=(1-w)+w*ld/ay
    V=lambda Lr: velR1[tag]+np.trapezoid(1/(nu+nR1*Lr/ay)-1/(nu+nR1),y)
    vD,v1,v2,vb=V(ay*g),V(ay),V(ay*m),V(ay*g*m)
    print(tag,'dvel cap fwd %.3f core fwd %.3f core rev(b) %.3f  I_vel %.3f'%(v1-vD,v2-v1,vb-vD,(vb-vD)-(v2-v1)))
    print('  g at 0.45/0.7/1.0:',np.round(np.interp([0.45,0.7,1.0],y,g),3),' m max',m.max().round(3))
