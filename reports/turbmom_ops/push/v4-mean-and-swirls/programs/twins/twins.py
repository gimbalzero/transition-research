"""Do twins under one large wave and its mirror keep their push alike? Lines: ../../twins_lines.md. net.py, net2.py: Irmlind's, unchanged copies (push/free-swirls).
truth: the full equations. Followed: the wave A (one plane wave with its mirror in z, all heights), taken from truth at every stage of the step.
twin: rest starts as truth's, under -A.   copy: rest of another state, under +A.   push: what swirl on swirl of the rest alone does to A.
python twins.py all DIR | run Re K wave seed T OUT step | time Re K | check"""
import sys, os, time, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from net2 import Net
WAVES = {"streak": (0, 1), "oblique": (1, 1)}; H = .1; WARM = 300.          # step; time before the split; pushes are saved every .5
def mask(s, wave):
    a, b = WAVES[wave]; m = np.zeros(s.mask.shape, bool); m[:, [i for i, x in enumerate(s.ix) if abs(x) == a], b] = True; return m & s.mask
class Three:
    def __init__(o, s, m, truth, other): o.s, o.m = s, m; o.t = truth.copy(); o.sg = (-1., 1.); o.c = [truth*~m - truth*m, other*~m + truth*m]
    def stage(o, t, c): return [np.where(o.m, g*t, x) for g, x in zip(o.sg, c)]          # the followed wave always truth's own
    def step(o, h):
        s, f = o.s, o.s.rhs; t0, c0 = o.t, o.c; K = []
        for w in (0, h/2, h/2, h):
            k = K[-1] if K else (0*t0, [0*x for x in c0]); t = t0 + w*k[0]; c = o.stage(t, [x + w*q for x, q in zip(c0, k[1])]); K.append((f(t), [f(x) for x in c]))
        S = lambda g: h/6*(g(K[0]) + 2*g(K[1]) + 2*g(K[2]) + g(K[3])); o.t = t0 + S(lambda k: k[0]); o.c = o.stage(o.t, [x + S(lambda k, i=i: k[1][i]) for i, x in enumerate(c0)])
    def push(o, a):                                                                      # weighted so that a dot product is a volume mean
        r = a*~o.m; P = o.s.phys(r); return (o.s.back(o.s.cross(P, P))*np.sqrt(o.s.wt))[:, o.m]
    def save(o): A = (o.t*np.sqrt(o.s.wt))[:, o.m]; return np.stack([A, o.push(o.t), o.push(o.c[0]), o.push(o.c[1])])
def warm(s, seed, T=WARM):
    a = s.lam()*.5 + .3*s.rand(np.random.default_rng(seed))
    for i in range(int(T/H)): a = s.step(a, H)
    return a
def swirl(s, a): return float(s.norm2(a*((s.kx != 0) | (s.kz != 0))))
def run(Re, K, wave, seed, T, out, h=H):
    global H; H = h; every = int(round(.5/h))
    s = Net(Re, K); m = mask(s, wave); o = Three(s, m, warm(s, seed), warm(s, seed + 500)); X = []; E = []; n = int(round(T/H)); r = o.t
    if min(swirl(s, o.t), swirl(s, o.c[1])) < 1e-3: print("DIED IN THE WARM-UP"); return
    for i in range(n + 1):
        if i % every == 0: X.append(o.save()); E.append([swirl(s, x) for x in (o.t, *o.c)])
        o.step(H)
        if i % 2000 == 0 or i == n: np.savez(out + ".tmp.npz", X=np.array(X), E=np.array(E), dt=.5, done=i == n); os.replace(out + ".tmp.npz", out)
CELLS = [(400, 16, "streak", .1), (400, 16, "oblique", .1), (600, 20, "streak", .1), (600, 20, "oblique", .1), (400, 16, "streak", .05)]
def name(c, seed): return "%d_%d_%s_%s_%d.npz" % (*c, seed)
def every_run(d):                                                 # four at a time; finished runs are kept, so it can be called again
    import subprocess; os.makedirs(d, exist_ok=True); todo = [(c, k) for k in range(1, 5) for c in CELLS]; live = []; t0 = time.time(); used = 0.
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
    while todo or live:
        for x in list(live):
            if x[0].poll() is not None: live.remove(x); print(name(*x[1]), "done" if x[0].returncode == 0 else "FAILED", "%.0f s" % (time.time() - x[2]), flush=True); used += time.time() - x[2]
        if used > 4*3600: [x[0].kill() for x in live]; print("STOPPED AT THE CAP"); return
        while todo and len(live) < 4:
            c, k = todo.pop(0); f = os.path.join(d, name(c, k))
            if os.path.exists(f) and bool(np.load(f)["done"]): continue
            live.append((subprocess.Popen([sys.executable, os.path.abspath(__file__), "run", str(c[0]), str(c[1]), c[2], str(k), "2000", f, str(c[3])], env=env), (c, k), time.time()))
        time.sleep(1)
    print("TWINS DONE, %.2f core hours" % (used/3600))
def check():
    s = Net(400, 10); g = np.random.default_rng(1); a, b = s.rand(g), s.rand(g)
    for wave in WAVES:
        m = mask(s, wave); o = Three(s, m, a, a); t = a.copy(); z = np.exp(1j*np.pi*(s.kz/s.ga))   # shift by half a box in z turns every wave with odd kz
        for i in range(20): o.step(H); t = s.step(t, H)
        print("%s: %d stored heights and directions followed; truth against plain step %.1e; copy started as truth stays truth %.1e" % (wave, m.sum(), abs(o.t - t).max(), abs(o.c[1] - t).max()))
        q = Three(s, m, a*z, a*z); q.c[0] = np.where(m, -a*z, a*z)
        for i in range(20): q.step(H)
        print("   whole set shifted by half a box: truth %.1e, twin %.1e (equations and mirror agree)" % (abs(q.t - o.t*z).max(), abs(q.c[0] - o.c[0]*z).max()))
        r = Three(s, m, a, b); f = r.c[1].copy(); r.c[1] = np.where(m, f, 0); print("   push of a state with only the followed wave left: %.1e" % abs(r.push(r.c[1])).max())
if __name__ == "__main__":
    v = sys.argv
    if v[1] == "check": check()
    if v[1] == "time":
        s = Net(float(v[2]), float(v[3])); a = s.rand(np.random.default_rng(1)); o = Three(s, mask(s, "streak"), a, a); t = time.time(); [o.step(H) for _ in range(20)]; d = (time.time() - t)/20; print("Re %s K %s: %d real numbers, %.4f s a step for truth and two; 1000 time units %.2f core hours" % (v[2], v[3], s.ndof, d, d*1000/H/3600))
    if v[1] == "run": run(float(v[2]), float(v[3]), v[4], int(v[5]), float(v[6]), v[7], float(v[8]))
    if v[1] == "all": every_run(v[2])
