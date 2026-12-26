"""Count evaluations to a steady state of rounds.py for several methods, starts and speeds. Settled = residual under 1% of the largest term AND r within 1% of the converged state, both in every wave."""
from rounds import *
from multiprocessing import Pool
CAP = 100

def step(m, lr, dt=.3):
    g, b = m.parts(lr); r = np.exp(lr); u = np.sqrt(8 * np.pi / 3 * (m.wl * m.k**3 * r).sum()); visc = 2 * m.nu * m.k**2; e = (m.f + g - (b + visc) * r) / np.maximum.reduce([m.f, g, b * r, visc * r]); dt = dt / max(u, 1e-9)
    return np.log(np.maximum(r + dt * (m.f + g + np.maximum(-b, 0) * r), 1e-300) / (1 + dt * (np.maximum(b, 0) + visc))), e

def run(m, lr, how, done, cap=CAP):
    """returns ln r; done(lr, e) is asked at every evaluation of the state itself"""
    X, Fs = [], []; clip = lambda d: np.clip(d, -2, 2)
    if how in ("stepping", "repeating", "repeating 0.5"):
        while m.evals < cap:
            new, e = step(m, lr) if how == "stepping" else m.repeat(lr)
            if done(lr, e): break
            lr = lr + clip(new - lr) * (.5 if "0.5" in how else 1)
    elif how.startswith("together"):                                     # only the memory held; the exchange solved with gain and loss together
        many = 1 if "once" in how else 12
        while m.evals < cap:
            new, e = m.together(lr, inner=many)
            if done(lr, e): break
            lr = lr + clip(new - lr)
    elif how == "Anderson":
        while m.evals < cap:
            new, e = m.repeat(lr); F = clip(new - lr)
            if done(lr, e): break
            X.append(lr); Fs.append(F); X, Fs = X[-11:], Fs[-11:]
            if len(X) > 1:
                dF, dX = np.diff(np.array(Fs), axis=0).T, np.diff(np.array(X), axis=0).T; c = np.linalg.lstsq(dF, F, rcond=1e-6)[0]; lr = lr + clip(F - (dX + dF) @ c)
            else: lr = lr + F
    elif how == "Newton":
        new, e = m.repeat(lr); F = new - lr
        while m.evals < cap and not done(lr, e):
            Q, H, beta = [F / np.linalg.norm(F)], np.zeros((41, 40)), np.linalg.norm(F)
            for j in range(40):
                h = 1e-4; w = (m.repeat(lr + h * Q[j] * np.sqrt(m.n))[0] - lr - h * Q[j] * np.sqrt(m.n) - F) / (h * np.sqrt(m.n))
                for i, q in enumerate(Q): H[i, j] = q @ w; w = w - H[i, j] * q
                H[j + 1, j] = np.linalg.norm(w); Q.append(w / (H[j + 1, j] + 1e-300)); rhs = np.zeros(j + 2); rhs[0] = -beta; y, *_ = np.linalg.lstsq(H[:j + 2, :j + 1], rhs, rcond=None)
                if np.linalg.norm(H[:j + 2, :j + 1] @ y - rhs) < .1 * beta or m.evals >= cap: break
            d = clip(np.array(Q[:len(y)]).T @ y)
            for s in (1, .5, .25, .1):
                new, e2 = m.repeat(lr + s * d); G = new - lr - s * d
                if np.linalg.norm(G) < np.linalg.norm(F) or s == .1: break
            lr, F, e = lr + s * d, G, e2
    return lr

def start(m, name, truth):
    k = m.k; base = .15 * np.exp(-5 * k * m.nu**.75); g = np.random.default_rng(1); s = np.log(k)
    return {"slope 3": np.log(base / (.5 + k**2)**2.5), "slope 1": np.log(base / (.5 + k**2)**1.5), "10 percent off": truth + .1 * np.sin(1.3 * s + 1) + .05 * np.sin(3 * s), "energy x 10": np.log(10 * base / (.5 + k**2)**(11 / 6)), "energy / 10": np.log(.1 * base / (.5 + k**2)**(11 / 6))}[name]
STARTS = ["slope 3", "slope 1", "10 percent off", "energy x 10", "energy / 10"]; NUS = [1e-2, 2e-3, 4e-4]

def converged(m):
    s = {}
    def done(lr, e): s["e"] = abs(e).max(); return s["e"] < 1e-8
    m.evals = 0; lr = run(m, start(m, "slope 1", 0 * m.k), "together", done, 300); return lr, s["e"], m.evals

def count(job):
    nu, how, st, truth, first = job; m = Round(nu, 10); m.evals = 0; out = [None, None]
    def done(lr, e):
        a, b = abs(e).max() < .01, abs(np.exp(lr - truth) - 1).max() < .01
        if a and out[0] is None: out[0] = m.evals
        if a and b: out[1] = m.evals
        return a and b
    lr = start(m, st, truth) if first is None else first; run(m, lr, how, done); return nu, how, st, out

if __name__ == "__main__":
    T0 = time.time(); ms = [Round(nu, 10) for nu in NUS]
    with Pool(4) as pool:
        tr = pool.map(converged, ms); cs = pool.map(converged, [Round(nu, 5) for nu in NUS]); print("converged states: residual, evaluations", [("%.0e" % e, n) for _, e, n in tr], "| coarse nets", [("%.0e" % e, n) for _, e, n in cs])
        for m, (lr, _, _) in zip(ms, tr):
            r = np.exp(lr); E = 4 * np.pi * m.k**2 * r; print(f"nu {m.nu}: {m.n} waves, dissipation {2 * m.nu * (m.wl * m.k**3 * E).sum():.4f}; E k^(5/3) in the middle of the range {np.round((E * m.k**(5/3))[(m.k * m.nu**.75 > .015) & (m.k * m.nu**.75 < .05)], 2)}")
        up = [np.interp(np.log(m.k), np.log(Round(m.nu, 5).k), c[0]) for m, c in zip(ms, cs)]
        jobs = [(nu, how, st, tr[i][0], None) for how in ("together", "together once", "Anderson", "Newton", "repeating", "stepping") for i, nu in enumerate(NUS) for st in STARTS] + [(nu, how, "coarse net", tr[i][0], up[i]) for how in ("together", "together once", "Anderson", "Newton", "repeating") for i, nu in enumerate(NUS)]
        R = [q for q in pool.imap_unordered(count, jobs, chunksize=1)]
    print("evaluations until settled (in brackets: until the residual alone says so); >%d = not settled" % CAP)
    f = lambda o: (">%d" % CAP if o[1] is None else str(o[1])) + f" ({'-' if o[0] is None else o[0]})"
    for how in dict.fromkeys(j[1] for j in jobs):
        for st in STARTS + ["coarse net"]:
            row = [f(o) for nu, h, s, o in R if h == how and s == st]
            if row: print(f"{how:14s} {st:15s}", "  ".join(f"{x:>12s}" for x in row), flush=True)
    print("wall %.0f s" % (time.time() - T0))
