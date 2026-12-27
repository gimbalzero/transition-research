"""One core: the full vector load (27 forward, products, 54 back) for one pair of heights at one age. All timed, nothing counted."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../src"))
from turbmom.pair_sum import Axis, PairSum, vector_sum, products
g = np.random.default_rng(0)
def best(f, k=5): f(); out = []; [out.append(-time.perf_counter() + (f(), time.perf_counter())[1]) for _ in range(k)]; return min(out)
def thorvald(n, r, P=2048):
    """his own timing loop (t3speed.py.txt)"""
    A = g.normal(size=(P, n, n)) + 1j * g.normal(size=(P, n, n)); T = g.normal(size=(r, n))
    def one():
        X = (T @ A.transpose(1, 0, 2).reshape(n, -1).view(float)).view(complex).reshape(r, P, n); return (X.transpose(1, 0, 2).copy().reshape(-1, n).real @ T.T) + 1j * (X.transpose(1, 0, 2).copy().reshape(-1, n).imag @ T.T)
    t = best(one, 2) / P; Z = one().reshape(P, r, r); Z2 = Z.copy(); out = Z.copy()
    def two(): np.multiply(Z, Z2, out=out); np.add(out, Z, out=out)
    return t * 1e6, best(two, 3) / P * 1e6
class Dummy: pass
def sizes(n, r, dt):
    """a transform of any size, random matrices: time doesn't depend on the numbers"""
    a = Dummy(); a.n, a.r, a.strain = n, r, 0; a.F = {(k, p): g.normal(size=(r, n)) for k in "CG" for p in "eo"}; a.W = {(k, p): g.normal(size=(n, r)) for k in "CG" for p in "eo"}; return PairSum(a, dtype=dt)
if __name__ == "__main__":
    t, p = thorvald(24, 100, 512); old = 81 * t + 54 * p
    print(f"Thorvald's loop, 24 and 100: {t:.0f} us a transform, {p:.0f} us a product; 81 transforms and 54 products {old / 1e3:.1f} ms per pair and age")
    for n, r in ((24, 100), (14, 36), (14, 28)):
        for dt in (np.float64, np.float32):
            ps = sizes(n, r, dt); M = 256 if r < 50 else 64; z = lambda k: (g.normal(size=(k, n, M, n)) + 1j * g.normal(size=(k, n, M, n))).astype(np.result_type(dt, np.complex64)); C, G = z(9), z(18); txt = []
            for ch in (4, 8, 16, 32): txt.append((best(lambda: vector_sum(ps, C, G, ch), 5 if r < 50 else 2) / M * 1e3, ch))
            tm, ch = min(txt); plain = best(lambda: vector_sum(ps, C, G, ch, True), 2) / M * 1e3; ops = 81 * 4 * (n * n * r + n * r * r)
            print(f"waves {n} points {r} {dt.__name__}: {tm:.3f} ms per pair and age (chunk {ch}; {[round(x, 3) for x, _ in txt]}), products in numpy {plain:.3f}; transforms {ops:.1e} operations, all at {ops / tm / 1e6:.0f}e9/s; faster than the old way {old / 1e3 / tm:.0f} times", flush=True)
