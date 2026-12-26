"""The net advised for the bench: 16 waves in kx on scale 0.5, 14 in kz on scale 1, 32 points. Both precisions, all averages of s3.py; then rounding alone inside the vector sum's fading net."""
from s3 import *
from turbmom.pair_sum_bench import RatioNet, FadeNet
net = RatioNet(kmax=50., n=16, r=32, scale=.5, n_z=14, scale_z=1.); x, z = net.sum.ax, net.sum.az; f = FadeNet(net).sum; print("strain: sum %.0f, %.0f; fading %.0f, %.0f" % (x.strain, z.strain, f.ax.strain, f.az.strain))
I, J = np.meshgrid(range(x.n), range(z.n), indexing="ij"); m = np.hypot(x.k[I], z.k[J]); ok = (m > 0) & (m < 25); at = np.c_[I[ok], J[ok]][np.random.default_rng(3).permutation(ok.sum())[:60]]; ks = np.c_[x.k[at[:, 0]], z.k[at[:, 1]]]; band = thirds(np.hypot(*ks.T), .3, 25); S = lambda j: (LW[:, None] * j).sum(0); w = []
for name, R in averages(KMAX).items():
    ref = direct(R, ks, 100, 120); w.append([misses(S(fast(PairSum(x, z, d), R, at)), S(ref), band).max() for d in (np.float64, np.float32)]); print(f"{name:13s} double {w[-1][0]:.2f}%, single {w[-1][1]:.2f}%")
print("worst: double %.2f%%, single %.2f%%" % tuple(np.max(w, 0)))
KX, KZ = np.meshgrid(f.ax.k, f.az.k, indexing="ij"); A = np.exp(-(KX**2 + KZ**2) / 60)[:, None] + 0j; G = (1 / (4 + KX**2 + KZ**2))[:, None] + 0j; a, b = (PairSum(f.ax, f.az, d) for d in (np.float64, np.float32)); q = [p.backward(p.forward(A, "C") * p.forward(G, "G"), "G") for p in (a, b)]; print("fading net, one product, single against double, largest relative to the largest value: %.1e; at each wave %.1e" % (abs(q[1] - q[0]).max() / abs(q[0]).max(), (abs(q[1] - q[0]) / abs(q[0])).max()))
