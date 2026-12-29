# TOY. u stirred by smooth time-dependent cross-stream flow (alternating sine shears, random phase), mean gradient G=1.
# Is the heat kappa<|grad u|^2> independent of kappa? (2pi periodic box, amplitude 1, switch every T=1)
import numpy as np
def run(kap,N,nper=150,seed=1):
    rng=np.random.default_rng(seed); x=2*np.pi*np.arange(N)/N
    k=np.fft.fftfreq(N,1/N); kx,ky=np.meshgrid(k,k,indexing='ij')
    u=np.zeros((N,N)); eps=[]; ns=4; dt=2.0/16; ns=16
    damp=np.exp(-kap*(kx**2+ky**2)*dt)
    for n in range(nper):
        p1,p2=rng.uniform(0,2*np.pi,2)
        for half in (0,1):
            for s in range(ns):
                if half==0:   # v = (sin(y+p1), 0)
                    a=np.sin(x+p1)
                    u=np.real(np.fft.ifft(np.fft.fft(u,axis=0)*np.exp(-1j*np.outer(k,a)*dt),axis=0))
                    u-= dt*a[None,:]      # source -v_x * G (gradient along x)
                else:         # v = (0, sin(x+p2))
                    a=np.sin(x+p2)
                    u=np.real(np.fft.ifft(np.fft.fft(u,axis=1)*np.exp(-1j*np.outer(a,k)*dt),axis=1))
                uh=np.fft.fft2(u)*damp; u=np.real(np.fft.ifft2(uh))
        if n>=30:
            uh=np.fft.fft2(u)/N**2; g=np.sum((kx**2+ky**2)*np.abs(uh)**2); eps.append((kap*g,g,np.sum(np.abs(uh)**2)))
    e=np.array(eps).mean(0); return e
for kap,N in ((0.02,64),(0.01,128),(0.005,128),(0.0025,192),(0.00125,384)):
    e=run(kap,N); print(f"kappa={kap:.5f} N={N}: heat={e[0]:.3f} grad_var={e[1]:.1f} variance={e[2]:.2f}")
