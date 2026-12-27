import numpy as np,time; from exact import *
r=np.random.default_rng(0)
for n in (12,16,18,24,32,36):
    z=r.normal(size=(n,n,n))+1j*r.normal(size=(n,n,n)); a,b=z.real.copy(),z.imag.copy(); t=time.time()
    for _ in range(20): X.test_fft(n,-1,dp(a),dp(b)); X.test_fft(n,1,dp(a),dp(b))
    t=(time.time()-t)/40; e=abs(a+1j*b-z).max(); X.test_fft(n,-1,dp(a),dp(b)); print(n,"back and forth %.0e  against numpy %.0e  ms %.3f"%(e,abs(a+1j*b-np.fft.fftn(z)/n**3).max(),t*1e3))
