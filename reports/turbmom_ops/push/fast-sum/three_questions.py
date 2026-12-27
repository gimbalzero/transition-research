"""Ada's three questions on a physical steady state of form 1c with its cap (made-up fixed mean flow, stirring that only gives; small channel; nothing but errors and rates is printed).
usage: three_questions.py <checkout> settle <state in> <state out> <first age> <ratio, 1 = even> [plain rounds]   |  kink <state> <age> <ratio>  |  own <state> <age> <ratio> <h>  |  plain <state> <age> <ratio> <together | exact | polish | held> [dt]  |  real <state> <age step> <push> <time> [nocap]"""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys; args = sys.argv[1:]; sys.argv = ["x", args[0], "5", "together", "cap", "1e-6", "0"]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stirred.py")).read().split("with guard.solve")[0]); guard.close(); from turbmom.v2_bench import empty, expm, forced, herm
CAP = "nocap" not in args; what, state = args[1], np.load(args[2]); Z, Q = state; m = Memory1c(cap=CAP, border=1e-6); flow = ch.mult; T0 = time.time()
def ages(a, r): return np.arange(int(round(1.4 / a)) + 1) * a if r == 1 else B.ages(a, r, 1.2)
def full(X, s): ev = evaluate(X, m) if s is None else ev_on(X, s); z = L @ X; return ev, z + herm(z) + B.exchange(ev, X) + Q
def ev_on(X, s): info = {}; G = m(ch, Um, X, s, info); FS = [ch.partners(g @ X, g, drift(t)) for g, t in zip(G, s)]; return dict(G=G, F=np.array([a for a, _ in FS]), S=np.array([b for _, b in FS]), w=B.weights(s), ages=s, info=info)
rate = lambda A: (flow * abs(np.linalg.eigvalsh(A)).sum((0, -1))).sum(); size = lambda A: (flow * np.sqrt((abs(A)**2).sum((0, -1, -2)))).sum(); far = lambda X: 100 * size(X - Z) / size(Z); g3 = lambda v: [float("%.3g" % a) for a in v]
def root(X): e, V = np.linalg.eigh(X); return V * np.sqrt(np.maximum(e, 0))[..., None, :]
def push(seed):
    r = np.random.default_rng(seed); A = root(Z); H = r.normal(size=Z.shape) + 1j * r.normal(size=Z.shape); H = (H + herm(H)) / 2; H = H / np.maximum(abs(np.linalg.eigvalsh(H)).max(-1), 1e-300)[..., None, None]; d = A @ H @ herm(A)
    for b in (0, 1):                                                      # the symmetries of a plain channel on the lines kx = 0 and kz = 0
        f = ch.flip[b]
        for w in range(ch.nw):
            if ch.kz[w] == 0: d[b, w] = (d[b, w] + f[:, None] * d[b, w] * f) / 2
            if ch.kx[w] == 0: d[b, w] = (d[b, w] + np.conj(f[:, None] * d[b, w] * f)) / 2
    d[:, 0] = 0; return d
if what == "settle":
    s = ages(float(args[4]), float(args[5])); X, xs, ds, left = Z.copy(), [], [], []; plain = int(args[6]) if len(args) > 6 else 0
    for it in range(40):
        ev, res = full(X, s); left.append(100 * rate(res) / rate(Q))
        if left[-1] < 1e-6 or time.time() - T0 > 540: break
        Y, _ = renew_together(ch, ev, Um, X, Q, drift, threads=1); FS = [ch.partners(g @ Y, g, drift(t)) for g, t in zip(ev["G"], s)]; Y = P.inside(Y, B.solve_waves(L, dict(ev, F=np.array([a for a, _ in FS]), S=np.array([b for _, b in FS])), Y, 1e12, Q, threads=1)[0] - Y)
        if it >= plain:
            xs.append(Y); e, V = np.linalg.eigh(X); W = V / np.sqrt(np.maximum(e, 1e-4 * np.maximum(e[..., -1:], 1e-300)))[..., None, :]; ds.append(Y - X); xs, ds = xs[-8:], ds[-8:]; view = [((herm(W) @ d @ W) * np.sqrt(flow * np.sqrt((abs(X)**2).sum((0, -1, -2))))[None, :, None, None])[:, 1:].ravel() for d in ds]
            if len(xs) > 1: M = np.array([[np.vdot(a, b).real for b in view] for a in view]); c = np.linalg.solve(M + 1e-10 * np.trace(M) * np.eye(len(M)), np.ones(len(M))); c /= c.sum(); Y = P.inside(X, sum(a * b for a, b in zip(c, xs)) - X)
        X = Y
        if left[-1] == min(left): np.save(args[3], np.array([X, Q]))
    print("settle on", len(s), "ages: left of the balance, %:", g3(left), "moved from the first state by %.2f%%; maps %d; lowest eigenvalue of R over each wave's largest %.0e" % (far(X), ev["info"].get("maps", 0), (np.linalg.eigvalsh(X)[:, 1:, 0] / np.linalg.eigvalsh(X)[:, 1:, -1]).min()))
if what == "kink":
    s = ages(float(args[3]), float(args[4])); b0 = full(Z, s)[1]; print("balance at Z: %.1e %%" % (100 * rate(b0) / rate(Q)))
    for seed in (1, 2):
        d = push(seed)
        for e in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
            a, c = (full(Z + e * d, s)[1] - b0) / e, (b0 - full(Z - e * d, s)[1]) / e; ref = a if e == 1e-1 else ref; print(f"seed {seed}, e {e:.0e}: change per e {rate(a) / rate(Q):.4f} (+), {rate(c) / rate(Q):.4f} (-); the two signs differ by {100 * rate(a - c) / rate(a):.1f}%", flush=True)
if what == "own":
    s, h, X, out = ages(float(args[3]), float(args[4])), float(args[5]), P.inside(Z, .1 * push(3) * 1.), []; t = 0; every = max(1, int(round(.25 / h)))
    n = 0
    while time.time() - T0 < 500 and t < 3:
        if n % every == 0: out.append((round(t, 2), float("%.3g" % far(X))))
        ev, b = full(X, s); z = L @ X; M_, I_ = forced(L, b - z - herm(z), h); X = M_ @ X @ herm(M_) + I_; X = (X + herm(X)) / 2; t += h; n += 1            # linear part exact, exchange explicit
    print(f"search's own time, step {h}: distance % at time:", out)
hold = P.inside; added = []
def watched(R, d): Y = R + d if "nohold" in args else hold(R, d); added.append(ch.total(Y - R - d) / ch.total(R)); return Y
P.inside = watched
if what == "safe":                                                        # from the made-up start of a given energy: settle without the cap, then with it
    s, X, left = ages(.01, 1.45), R * float(args[3]) / en, []; m = Memory1c(cap=False); stage = 0; first = 0; worst = []
    while len(left) < 45 and time.time() - T0 < 540:
        ev, b = full(X, s); left.append(100 * rate(b) / rate(Q))
        if stage == 0 and left[-1] < 1: m = Memory1c(cap=True, border=1e-6); stage, first = 1, len(left); left.append(float("nan")); continue
        if stage == 1 and left[-1] < 1e-3: break
        X, _ = renew_together(ch, ev, Um, X, Q, drift, threads=1, tol=.01, most=30); low = np.linalg.eigvalsh(X)[:, 1:]; worst.append((low[..., 0] / abs(low).max(-1)).min())
        if not np.isfinite(worst[-1]) or (low[..., -1] <= 0).any(): print("a wave turned impossible altogether"); break
        FS = [ch.partners(g @ X, g, drift(t)) for g, t in zip(ev["G"], s)]; X = P.inside(X, B.solve_waves(L, dict(ev, F=np.array([a for a, _ in FS]), S=np.array([b for _, b in FS])), X, 1e12, Q, threads=1)[0] - X)
    print(f"safe start, energy {args[3]}: cap on after {first} evaluations; left of the balance, %: {g3(left)}; distance from Z {far(X):.2g}%\n   {'no hold' if 'nohold' in args else 'hold on'}; energy it added, share of the energy, twice a round: {[float('%.1e' % a) for a in added]}\n   lowest eigenvalue over the wave's largest after each fast step: {[float('%.1e' % a) for a in worst]}")
if what == "plain":                                                       # one kind of renewal by itself, no mixing, from Z pushed by 1%
    s, kind, X, out = ages(float(args[3]), float(args[4])), args[5], P.inside(Z, .01 * push(3)), []
    while len(out) < 12 and time.time() - T0 < 300:
        out.append(far(X)); ev, _ = full(X, s)
        if kind == "held": X = B.solve_waves(L, ev, X, float(args[6]) if len(args) > 6 else 1e12, Q, threads=1)[0]
        else:
            X, _ = renew_together(ch, ev, Um, X, Q, drift, threads=1, tol=.01 if kind == "exact" else .1)
            if kind == "polish": FS = [ch.partners(g @ X, g, drift(t)) for g, t in zip(ev["G"], s)]; X = P.inside(X, B.solve_waves(L, dict(ev, F=np.array([a for a, _ in FS]), S=np.array([b for _, b in FS])), X, 1e12, Q, threads=1)[0] - X)
    print("plain renewals,", kind, args[6:], "distance %:", g3(out))
if what == "real":
    dt, amp, end = float(args[3]), float(args[4]), float(args[5]); J = int(round(1.4 / dt)); s = np.arange(J + 1) * dt; us = np.array([drift(t) for t in s]); info = {}
    capper = lambda R: K.Cap(R, 1e-6) if CAP else None
    G = list(m(ch, Um, Z, s, info))[1:]; old = [Z] * J; X = P.inside(Z, amp * push(3)); w = np.full(J + 1, dt); w[[0, -1]] /= 2; E0 = None; out, t = [], 0.
    def capped(c, G, births):                                              # survivors G R(t') G^H with R at birth, against the present R
        out = []
        for g, r0 in zip(G, births): c.R = r0; out.append(c(g))
        return out
    def exch(R, G, old):
        c = capper(R); G, old = [c.start(empty(ch)) if c else empty(ch)] + G, [R] + old; Y = 0
        for j, g in enumerate(G): F, S = ch.partners(g @ old[j], g, us[j]); Y = Y + w[j] * (F + S @ old[j]) @ herm(g)
        return Y + herm(Y)
    def fades(R):
        A, Jn, hs = empty(ch), np.zeros_like(R), []
        for _ in range(J): h = ch.fade(Jn + dt / 2 * (A @ R @ herm(A))); k = -(h + ch.visc) / 2; mid = expm(dt / 2 * k) @ A; Jn = Jn + dt * mid @ R @ herm(mid); A = expm(dt * k) @ A; hs.append(h)
        return hs
    def go(R, Y): M, I = forced(L, Y, dt); A = M @ R @ herm(M) + I; return (A + herm(A)) / 2
    if CAP: G = capped(capper(X), G, old)
    n = 0
    while time.time() - T0 < float(args[6] if len(args) > 6 and args[6] != "nocap" else 1700) and t < end - 1e-9:
        if n % max(1, int(round(.1 / dt))) == 0: out.append((round(t, 2), float("%.3g" % far(X)))); print(out[-1], end=" ", flush=True)
        Y = exch(X, G, old) + Q; hs = fades(X); G1, old1 = ([empty(ch)] + G)[:J], ([X] + old)[:J]; G1 = [expm(dt * (L - h)) @ g for h, g in zip(hs, G1)]; R1 = go(X, Y); Gc = G1
        if CAP: Gc = capped(capper(R1), G1, old1)
        X = go(X, (Y + exch(R1, Gc, old1) + Q) / 2)
        if CAP: G1 = capped(capper(X), G1, old1)
        G, old, t, n = G1, old1, t + dt, n + 1
    print(f"\nreal time, step {dt}, push {amp}, {'cap' if CAP else 'no cap'}: lowest eigenvalue of R over each wave's largest {(np.linalg.eigvalsh(X)[:, 1:, 0] / np.linalg.eigvalsh(X)[:, 1:, -1]).min():.0e}")
