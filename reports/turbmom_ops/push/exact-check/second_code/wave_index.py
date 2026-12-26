# which wave does the pressure kernel carry?  statistically homogeneous 1-D field a(x)=sum a_p e^{ipx}, real; operator h f = < a . G*(a f) >, G a convolution
import numpy as np
r=np.random.default_rng(0); n=16; x=2*np.pi*np.arange(n)/n
k=np.fft.fftfreq(n,1/n).astype(int); 
# two components a (at y) and b (at y'), correlated with complex R_p=<a_p conj b_p>; g even in q
R=np.zeros(n,complex); 
for p in (1,2): R[p]=(1+.7j)/p; R[-p]=np.conj(R[p])
g=1/(1+k**2.); kk=3; f=np.exp(1j*kk*x)
tot=0
# exact average over uniform shifts and phases: <a(x) b(x')> = sum_p R_p e^{ip(x-x')}
C=lambda d: sum(R[p]*np.exp(1j*p*d) for p in range(-2,3))
G=lambda d: sum(gg*np.exp(1j*q*d) for gg,q in zip(g,k))/n
h=np.array([sum(C(x[i]-x[j])*G(x[i]-x[j])*f[j] for j in range(n)) for i in range(n)])
print('operator  ',(h/f)[0]); 
G1=lambda q:1/(1+((q+n//2)%n-n//2)**2)
print('g at k-p  ',sum(R[p]*G1(kk-p) for p in range(-2,3))); print('g at k+p  ',sum(R[p]*G1(kk+p) for p in range(-2,3)),' with conj R',sum(np.conj(R[p])*G1(kk+p) for p in range(-2,3)))
