"""S5: wider ranges. Same recipe (same spacing of waves in asinh k), more points; made-up averages of s3.py with their cut-offs moved along."""
import s3, sys, time
from s3 import *
km, n, r = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); kw = eval('dict(%s)' % (sys.argv[4] if len(sys.argv) > 4 else '')); s3.KMAX = km; t0 = time.time(); ax = Axis(n, km, r, **kw); tb = time.time() - t0; k = ax.k
I, J = np.meshgrid(range(n), range(n), indexing="ij"); m = np.hypot(k[I], k[J]); ok = (m > 0) & (m < km / 2); at = np.c_[I[ok], J[ok]]; at = at[np.random.default_rng(3).permutation(len(at))[:60]]; ks = k[at]; band = thirds(np.hypot(*ks.T), .3, km / 2); S = lambda j: (LW[:, None] * j).sum(0); out = {}
for name, R in averages(km).items():
    ref, half = direct(R, ks, 130, 150), direct(R, ks, 100, 116); out[name] = [misses(S(f), S(ref), band).max() for f in (fast(PairSum(ax), R, at), half, fast(PairSum(ax, dtype=np.float32), R, at))]
print(f"range to {km:g}, waves {n}, points {r} {kw or ""}: worst {max(v[0] for v in out.values()):.2f}% double, {max(v[2] for v in out.values()):.2f}% single | double: " + ", ".join(f"{a} {b[0]:.2f}" for a, b in out.items()) + f" | reference itself {max(v[1] for v in out.values()):.3f} | built in {tb:.0f} s")
