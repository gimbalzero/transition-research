"""Which class of trios makes the flow differ from its sign-scrambled twin? Lines: ../../where_lines.md.
build.py, mw.py (Alberada, Amalswind) and ex.c are unchanged copies from push/many-waves. Here: signs on one class only.
python where.py checks | run DIR | one DIR NAME SIZE ARM DRAW HALF | list"""
import sys, os, subprocess, time, json, fcntl, ctypes, signal; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import mw, numpy as np
from math import sqrt
H = .02; CAP = 8*3600.; ARMS = ("all", "streak", "others", "hub", "random", "far", "near")
FULL = {20: 5000, 40: 6000}; TWIN = {20: 2000, 40: 1500}                                 # time per seed; two seeds each
def jobs():
    J = [(n, 20, "flow", 0, h) for n in "US" for h in (1, 2)]
    J += [(n, 20, a, d, h) for d in range(1, 9) for n in "US" for a in (ARMS if n == "U" else ARMS[:4]) for h in (1, 2)]
    return J + [("U", 40, "flow", 0, h) for h in (1, 2)] + [("U", 40, a, d, h) for d in range(1, 7) for a in ("streak", "hub") for h in (1, 2)]
def batches(size, arm): return 8 if size == 20 else (FULL if arm == "flow" else TWIN)[size]//500
def dies_with_parent(): ctypes.CDLL("libc.so.6").prctl(1, signal.SIGKILL)               # no solver outlives its caller, however that ends
def key(j): return "%s_%d_%s_%d_%d" % j
def weights(T, R):                                                                      # a trio's part of <|push|^2> if its waves were strangers
    K = T.K; full = np.concatenate([R, R.conj()]); w = np.zeros(len(T.trios))
    for e, t in enumerate(T.trios):
        for l, m, nn, f in T.legs(t):
            A = T.A.get((t[l], T.neg(t[m]), T.neg(t[nn])))
            if A is not None: w[e] += f*np.einsum("abc,bd,ce,ade->", A, full[T.neg(t[m])], full[T.neg(t[nn])], A.conj()).real
    return w
def classes(T, w, arm, draw):                                                           # True where the sign is drawn
    K = T.K; hv = T.n.hv; tr = T.trios; g = np.random.default_rng([7, draw, ARMS.index(arm)]); st = np.array([any(hv[x % K][0] == 0 for x in t) for t in tr]); goal = w[st].sum()
    if arm in ("all", "streak", "others"): return {"all": st | True, "streak": st, "others": ~st}[arm]
    if arm == "hub":                                                                    # all trios of a few other waves, as strong together as the streak trios
        c = np.zeros(len(tr), bool)
        for v in g.permutation([i for i, a in enumerate(hv) if a[0] != 0]):
            new = c | np.array([any(x % K == v for x in t) for t in tr])
            if w[new].sum() < goal: c = new; continue
            return new if w[new].sum() - goal < goal - w[c].sum() else c
    k = lambda x: hv[x % K][0]**2 + hv[x % K][1]**2; r = np.array([max(map(k, t))/min(map(k, t)) for t in tr]).round(9)
    o = np.lexsort((g.random(len(tr)), {"random": 0*r, "far": -r, "near": r}[arm])); n = np.searchsorted(np.cumsum(w[o]), goal); c = np.zeros(len(tr), bool); c[o[:n+1]] = True; return c
def scramble(T, c, draw):                                                               # one draw of signs for all trios; used only on class c. the same draw in every arm
    s = np.where(c, np.random.default_rng([11, draw]).choice([-1., 1.], len(c)), 1.); at = {t: i for i, t in enumerate(T.trios)}
    for e, (i, p, q) in enumerate(T.n.P): T.n.C[e] = T.n.C[e]*s[at[T.canon((T.neg(int(i)), int(p), int(q)))]]
    return s
def moments(f, K): z = np.fromfile(f).reshape(-1, 39*K); m = z[:, :36*K].reshape(-1, K, 3, 3, 2, 2); return m[..., 0, 0] + 1j*m[..., 0, 1]
def one(d, name, size, arm, draw, half, maxb=99):
    lock = open(os.path.join(d, key((name, size, arm, draw, half)) + ".lock"), "w"); fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)   # one writer a run
    n, c = mw.cell(name, size); T = mw.Tri(n); trios = T.trios; p = os.path.join(d, key((name, size, arm, draw, half)))
    if arm != "flow":
        R = sum(moments(os.path.join(d, key((name, size, "flow", 0, h)) + ".out"), T.K).mean(0) for h in (1, 2))/2; w = weights(T, R); g = draw + 100*(name == "S"); cl = classes(T, w, arm, g); scramble(T, cl, g)
        json.dump(dict(trios=int(cl.sum()), share=float(w[cl].sum()/w.sum())), open(p + ".class", "w"))
    T.trios = []; mw.build.write(n, p + ".in"); np.array([0], "i4").tofile(open(p + ".in", "ab"))   # no third moments
    t = (FULL if arm == "flow" else TWIN)[size]; nb = batches(size, arm)
    seed = 10**6*("SU".index(name) + 1) + 10**4*size + 100*((("flow",) + ARMS).index(arm)*10 + draw) + half
    subprocess.run([os.path.join(d, "ex"), p + ".in", str(H), "100", str(t), str(nb), str(seed), "25", p + ".out", str(.3/sqrt(size)), str(maxb)], check=True, stdout=subprocess.DEVNULL, preexec_fn=dies_with_parent, pass_fds=(lock.fileno(),))
    if maxb < 99: return
    R = moments(p + ".out", T.K); assert len(R) == nb, "wrong number of batches"; np.savez(p + ".tmp.npz", uv=[mw.uv_of(n, r) for r in R], E=[mw.E_of(r).sum() for r in R], bal=balance(n, c, R.mean(0))); os.replace(p + ".tmp.npz", p + ".npz"); os.remove(p + ".in")
def balance(n, c, r):
    lin = 2*np.real(np.einsum("kab,kba->", n.L, r)); st = float(n.q.sum()); return (lin + st)/(st + max(lin + 2*c["nu"]*np.sum(n.K2*np.real(np.einsum("kaa->ka", r))), 0))
def build_ex(d): subprocess.run(["gcc", "-Ofast", "-march=native", "-mprefer-vector-width=512", "-funroll-loops", "-o", os.path.join(d, "ex"), os.path.join(D, "ex.c"), "-lmvec", "-lm"], check=True)
def run(d, jobs=jobs, cap=CAP):                                                         # four at a time; time used is kept in a file, so the cap holds over restarts
    os.makedirs(d, exist_ok=True); lock = open(os.path.join(d, "launcher.lock"), "w"); fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB); build_ex(d)
    u = os.path.join(d, "used"); used = float(open(u).read()) if os.path.exists(u) else 0.; there = lambda j: os.path.exists(os.path.join(d, key(j) + ".npz")); todo = [j for j in jobs() if not there(j)]; live = {}; bad = []; last = time.time()
    flows = {n: [j for j in jobs() if j[:2] == n and j[2] == "flow"] for n in {j[:2] for j in jobs()}}
    while todo or live:
        now = time.time(); used += len(live)*(now - last); last = now; open(u + ".tmp", "w").write(str(used)); os.replace(u + ".tmp", u)
        for j, p in list(live.items()):
            if p.poll() is not None: del live[j]; bad += [j]*(p.returncode != 0); print("%s %s, %.2f core hours" % (key(j), "done" if p.returncode == 0 else "FAILED", used/3600), flush=True)
        if used > cap:
            for p in live.values(): p.kill()
            for p in live.values(): p.wait()
            print("WHERE STOPPED AT THE CAP, %d left" % (len(todo) + len(live)), flush=True); return
        for j in list(todo):                                                            # an arm starts only when both flows of its cell are there
            if len(live) == 4: break
            if j[2] == "flow" or all(map(there, flows[j[:2]])): todo.remove(j); live[j] = subprocess.Popen([sys.executable, os.path.abspath(sys.argv[0]), "one", d] + [str(x) for x in j], preexec_fn=dies_with_parent)
        if todo and not live: print("WHERE STOPPED: a flow failed, %d left" % len(todo), flush=True); return
        time.sleep(.5)
    print("WHERE DONE: %.2f core hours, %d failed" % (used/3600, len(bad)), flush=True)
def checks():
    for size in (20, 40):
        n, _ = mw.cell("U", size); T = mw.Tri(n); g = np.random.default_rng(3); x = g.normal(size=(T.K, 3)) + 1j*g.normal(size=(T.K, 3)); X = np.concatenate([x, x.conj()])
        w = weights(T, np.einsum("ka,kb->kab", x, x.conj())*0 + np.eye(3)); base = n.C.copy()
        for arm in ARMS:
            n.C = base.copy(); c = classes(T, w, arm, 1); s = scramble(T, c, 1); o = np.zeros((T.K, 3), complex)
            for (i, p, q), C in zip(n.P, n.C): o[i] += np.einsum("abc,b,c->a", C, X[p], X[q])
            touched = np.array([not np.array_equal(a, b) for a, b in zip(n.C, base)]); inc = np.array([c[T.trios.index(T.canon((T.neg(int(i)), int(p), int(q))))] for i, p, q in n.P])
            print("size %d %-7s %4d of %d trios, share of strength (equal energies) %.3f; energy paid %.0e of its size; signs outside the class changed: %d; minus signs in class %.2f" % (size, arm, c.sum(), len(c), w[c].sum()/w.sum(), abs((o*x.conj()).real.sum())/abs(o*x.conj()).sum(), (touched & ~inc).sum(), (s[c] < 0).mean()))
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "checks": checks()
    elif a[0] == "list": J = jobs(); print(len(J), "runs"); print("\n".join(map(key, J)))
    elif a[0] == "run": run(a[1])
    elif a[0] == "one": one(a[1], a[2], int(a[3]), a[4], int(a[5]), int(a[6]))
