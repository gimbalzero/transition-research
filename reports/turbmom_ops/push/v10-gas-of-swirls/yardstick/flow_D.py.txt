"""Flow D (plan_D.md): decaying round swirls (as flow C) with large slow ones added, no shear. Prints no value of the flow.
  python3 flowD.py SEED V OUT [N q dt end single paths ride]     box 2 pi/q, waves cut at q N/3; V: speed of the large swirls in one direction; ride: a uniform velocity along x added by hand"""
import sys, numpy as np, scipy.fft as sf
from scipy.ndimage import spline_filter, map_coordinates
NU, K0, KS, KB = .03, 3., 21., 1.5; PAIRS = ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)); AGES = (0., .4, .8)
class Flow:
    def __init__(s, N, q, single=True):
        s.N, s.q, s.R, s.C = N, q, *((np.float32, np.complex64) if single else (np.float64, np.complex128)); f = np.fft.fftfreq(N, 1/N); a = [f.reshape(-1, 1, 1), f.reshape(1, -1, 1), np.arange(N//2 + 1.).reshape(1, 1, -1)]
        s.k = [(x*q).astype(s.R) for x in (a[2], a[1], a[0])]; n2 = (a[0]**2 + a[1]**2 + a[2]**2).round().astype(np.int32); s.n2 = n2; s.k2 = np.maximum(n2*q*q, 1e-30).astype(s.R); s.m = (n2 > 0) & (n2 < (N/3)**2)
        s.nr = int((N/3)**2) + 1; s.ring = np.minimum(n2, s.nr); s.w = np.where((a[2] == 0) | (a[2] == N//2), 1., 2.)*np.ones(n2.shape); s.small = n2 > (KB/q)**2 - 1e-6
    def cross(s, u): d = sum(s.k[i]*u[i] for i in range(3))/s.k2; [np.subtract(u[i], s.k[i]*d, out=u[i]) for i in range(3)]; return u
    def phys(s, u): return [sf.irfftn(a, (s.N,)*3, norm="forward") for a in u]
    def rings(s, a): return np.bincount(s.ring.ravel(), (s.w*a).ravel(), s.nr + 1)[:s.nr]
    def put(s, n, seed, amp):                                 # independent Gaussian waves, whole numbers up to n, in a fixed order: the same on every grid
        g = np.arange(-n, n + 1); r = np.random.default_rng(seed); sh = (3, 2*n + 1, 2*n + 1, n + 1); a = r.normal(size=sh) + 1j*r.normal(size=sh); a[..., 0] = (a[..., 0] + np.conj(a[:, ::-1, ::-1, 0]))/2**.5
        x, y, z = np.meshgrid(g, g, np.arange(n + 1), indexing="ij"); a *= amp(x*x + y*y + z*z); u = np.zeros((3,) + s.n2.shape, s.C); h = s.N//2 - 1; c = slice(None) if n <= h else slice(n - h, n + h + 1); e = min(n, h)
        i, j = np.meshgrid(g[c], g[c], indexing="ij"); u[:, i, j, :e + 1] = a[:, c, c, :e + 1]; u[:, 0, 0, 0] = 0; return s.cross(u)
    def start(s, seed, V):
        n = int(KS/s.q); n -= n*s.q >= KS; q2 = s.q**2; f = lambda m: np.where((m > 0) & (m*q2 < KS**2), np.sqrt(m*q2)*np.exp(-m*q2/K0**2), 0); h = np.arange(-n, n + 1); tot = sum(4*(f(h[:, None]**2 + h[None]**2 + c*c)**2).sum() for c in h)
        u = s.put(n, seed, f)*s.R((3/tot)**.5)
        if V: b = s.put(2, 10**7 + seed, lambda m: ((m >= 1) & (m <= 4))*1.); u += b*s.R((3*V*V/(s.w*(np.abs(b)**2).sum(0)).sum())**.5)      # q <= |k| <= 2 q, exactly V in every draw
        return u*s.m
    def rhs(s, u, c):
        r = np.zeros_like(u); x = s.phys(u); x[0] += s.R(c)
        for i, j in PAIRS:
            a = -1j*sf.rfftn(x[i]*x[j], norm="forward"); r[i] += s.k[j]*a
            if i != j: r[j] += s.k[i]*a
        s.cross(r); r -= s.R(NU)*s.k2*u; r *= s.m; return r
    def go(s, u, dt, end, seed, paths, c=0.):
        n = int(round(end/dt)); keep = {}; E, B, X2 = [], [], []; h = 2*np.pi/s.q/s.N; spl = lambda v: [spline_filter(a, order=3, mode="grid-wrap", output=np.float32) for a in s.phys(v)]
        at = lambda f, X: np.stack([map_coordinates(a, X[::-1], order=3, mode="grid-wrap", prefilter=False) for a in f])
        ts = [int(round(a/dt)) for a in AGES]; W, WS, F, FS = [], [], [], []
        if paths: X = np.random.default_rng(10**6 + seed).random((3, paths))*s.N; X0 = X.copy(); C = spl(u); now = at(C, X); now[0] += c
        def rec(i):
            E.append(s.rings((np.abs(u)**2).sum(0)/2)); keep.update({i: u.copy()} if i in ts else {}); z = np.full((len(AGES), s.nr), np.nan)
            for j, a in enumerate(ts):
                if a in keep: z[j] = s.rings((np.conj(keep[a])*u).real.sum(0)/2)
            B.append(z)
            if paths: G = spl(u*s.small); W.append(now); WS.append(at(G, X)); FS.append(at(G, X0)); F.append(at(C, X0))
        rec(0)
        for i in range(n):
            a = s.rhs(u, c); y = u + s.R(dt/6)*a
            for g, w in ((dt/2, dt/3), (dt/2, dt/3), (dt, dt/6)): a = s.rhs(u + s.R(g)*a, c); y += s.R(w)*a
            u = y; del y, a
            if paths: C = spl(u); v = at(C, X + now*dt/h); v[0] += c; X = X + (now + v)*dt/2/h; now = at(C, X); now[0] += c
            rec(i + 1)
        o = dict(E=np.array(E), fixed_k=np.array(B), dt=dt, q=s.q, N=s.N)
        if paths: o.update({k: (np.array(v)*np.array(v)[-1]).mean((1, 2)) for k, v in (("path", W), ("path_small", WS), ("place", F), ("place_small", FS))}); o["path_mixed"] = (np.array(WS)*np.array(W)[-1]).mean((1, 2))      # small part earlier with whole velocity now
        e = o["E"].sum(1)
        if not c and not (np.isfinite(e).all() and (np.diff(e) < 0).all()): sys.exit("FAILED BY ITS NUMBERS: energy not finite, or it rose")
        return o
if __name__ == "__main__":
    a = sys.argv; d = ["256", "0.16666666666666666", ".01", "1.2", "1", "20000", "0"]; d[:len(a) - 4] = a[4:]; N, q, dt, end, single, paths, ride = int(d[0]), *map(float, d[1:4]), d[4] == "1", int(d[5]), float(d[6])
    f = Flow(N, q, single); o = f.go(f.start(int(a[1]), float(a[2])), dt, end, int(a[1]), paths, ride); np.savez(a[3], **o)
