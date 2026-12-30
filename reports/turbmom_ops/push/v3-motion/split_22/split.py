"""Reads measure.py's files, puts them into exchange.cpp and gives the words of ../split_22.md.
python split.py test STAGE WORK      known answers, from the form's own run (WORK holds exchange, round_dump, exam_start.py)
python split.py read STAGE WORK S1V0 S2V0 [S1V1 S2V1]   (measure.py's files; stage 1: no carriers, stage 2: V = 1 less V = 0)"""
import os
import subprocess
import sys

import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator

DK, N, NU, DR, HUMP = 0.05, 280, 0.03, 0.02, (0.126, 0.386)
K = np.arange(1, N + 1) * DK
SHELL = 4 * np.pi * K**2 * DK


def edges(q):                                        # borders of the reading bins: one step q wide to 4, then wider; never through a ring
    e = np.r_[np.arange(0.5, 4, q), np.arange(4, 10, 2 * q), np.arange(10, 14.2, 4 * q)]
    return np.sqrt((np.floor((e / q) ** 2) + 0.5)) * q


def smooth(k, y, log):                               # through the bins' values, on the nodes K
    f = PchipInterpolator(np.log(k), np.log(np.maximum(y, 1e-300)) if log else y, extrapolate=True)
    o = f(np.log(np.clip(K, k[0], None)))
    return np.exp(o) if log else o


def table(z, t, form, V):
    """U(k,r), Gc(k;t,r) on nodes and times r = 0, DR, .., t.  z: E(step, ring), t, r, C, E0, q, dt, count(ring)"""
    q, cnt = float(z["q"]), z["count"]
    k2 = np.arange(len(cnt)) * q * q
    b = edges(q)
    lab = np.digitize(np.sqrt(k2), b)
    use = [i for i in range(1, len(b)) if cnt[lab == i].sum() > 0]
    low = (k2 > 0) & (k2 < 0.25 * 1.0001)
    kb = np.array([np.sqrt((cnt * k2)[lab == i].sum() / cnt[lab == i].sum()) for i in use])
    start = np.exp(-2 * kb**2 / 9) * kb**2
    rs = np.arange(0, t + 1e-9, DR)
    U, G = np.zeros((N, len(rs))), np.ones((N, len(rs)))
    got = {round(float(b_), 3): i for i, (a, b_) in enumerate(zip(z["t"], z["r"])) if abs(a - t) < 1e-9}
    nodes = sorted(got) + [t]
    n = z["E"].shape[1]
    shape = np.where((K > HUMP[0]) & (K < HUMP[1]), np.sin(np.pi * (K - HUMP[0]) / (HUMP[1] - HUMP[0])) ** 2, 0)
    for j, r in enumerate(rs):
        at = round(r / float(z["dt"]))
        assert abs(at * float(z["dt"]) - r) < 1e-9, "no energies at this very time"
        e = z["E"][at]
        d = np.array([e[lab[:n] == i].sum() / cnt[lab == i].sum() for i in use]) / q**3 / 1.0          # energy a unit of wave space, U = E/(4 pi k^2) with E in all three
        ratio = np.array([d[i] / start[i] for i in range(len(use))])
        U[:, j] = smooth(kb, ratio, True) * np.exp(-2 * K**2 / 9) * K**2                               # smooth beside the start's shape
        if V:
            c = e[low[:n]].sum() - (U[:, j] * SHELL)[K < 0.5].sum()
            U[:, j] += c * shape / (shape.sum() * DK) / (4 * np.pi * K**2)
    m = z["C"].shape[1]
    g = np.ones((N, len(nodes)))
    for a, r in enumerate(nodes[:-1]):
        C, E0 = z["C"][got[r]], z["E0"][got[r]]
        ok = [i for i in use if (lab[:m] == i).any() and kb[use.index(i)] < 0.9 * q * np.sqrt(m)]
        v = np.array([C[lab[:m] == i].sum() / E0[lab[:m] == i].sum() for i in ok])
        kk = kb[: len(ok)]
        g[:, a] = smooth(kk, v, False)
        far = K > kk[-1]
        g[far, a] = v[-1] * np.exp(-NU * (K[far] ** 2 - kk[-1] ** 2) * (t - r))                        # beyond the last bin: viscosity only
        if V:
            g[K < 0.5, a] = C[low[:m]].sum() / E0[low[:m]].sum()
    for i in range(N):
        G[i] = CubicSpline(nodes, g[i])(rs)
    form_r = np.stack([CubicSpline(np.linspace(0, t, form.shape[1]), form[i, :, 1])(rs) for i in range(N)])
    return U, G, form_r


def exchange(work, U, Gc, Ga):
    p = os.path.join(work, "x.txt")
    np.savetxt(p, np.stack([U, Gc, Ga], -1).reshape(-1, 3), fmt="%.12e")
    o = subprocess.run([os.path.join(work, "exchange"), str(DK), str(N), str(U.shape[1] - 1), str(DR), p], capture_output=True, text=True, check=True).stdout
    return np.array([x.split()[1] for x in o.splitlines()], float)


def flux(X, k0):                                     # energy a unit of time carried up through k0
    w = np.where(K < k0 - 1e-9, 1, np.where(abs(K - k0) < 1e-9, 0.5, 0))
    return -(X * SHELL * w).sum()


def form(work, t, V):
    a = [sys.executable, "exam_start.py", str(DK), str(N), f"s{V}.txt"] + (["1", *map(str, HUMP)] if V else [])
    subprocess.run(a, cwd=work, check=True, capture_output=True)
    env = dict(os.environ, DUMP=f"f{V}_{t}.bin")
    subprocess.run(["./round_dump", "form", str(NU), str(DK), str(N), str(DR), str(t), f"s{V}.txt", "1.5:10"], cwd=work, env=env, check=True, capture_output=True)
    return np.fromfile(os.path.join(work, f"f{V}_{t}.bin")).reshape(N, -1, 3)


def truth(z, t, k0):                                 # from the run's own energies: - d/dt E(<k0) - viscous loss of it
    k2 = np.arange(z["E"].shape[1]) * float(z["q"]) ** 2
    w = np.where(k2 < k0 * k0 - 1e-6, 1, np.where(abs(k2 - k0 * k0) < 1e-6, 0.5, 0))
    e, d, dt = z["E"] @ w, z["E"] @ (w * k2) * 2 * NU, float(z["dt"])
    i = round(t / dt)
    s = slice(i - 4, i + 1) if i + 2 >= len(e) else slice(i - 2, i + 3)
    x = np.arange(len(e))[s] * dt - t
    return -np.polyder(np.poly1d(np.polyfit(x, e[s], 3)))(0) - d[i]


DONE = {}


def four(work, z, t, k0, V):
    key = (id(z), t, V)
    if key not in DONE:
        f = form(work, t, V)
        U, G, g = table(z, t, f, V)
        if t == 1.2 and not V:
            print("   beside, no word: memory from r = 0 to 1.2 (average = answer exactly, Gaussian start), measured | form's own run:", "  ".join(f"k {k:g}: {G[round(k / DK) - 1, 0]:.3f} | {g[round(k / DK) - 1, 0]:.3f}" for k in (1.5, 2.5, 4, 6)))
        DONE[key] = dict(A=f[:, 0, 2], B=exchange(work, U, g, g), C=exchange(work, U, G, G), D=exchange(work, U, G, g))
    return {x: flux(y, k0) for x, y in DONE[key].items()} | {"T": truth(z, t, k0)}


def count(q, top):
    m = int(np.sqrt(top)) + 1
    a = np.arange(-m, m + 1) ** 2
    n = np.bincount((a[:, None, None] + a[None, :, None] + a[None, None]).ravel())[:top]
    return np.r_[n, np.zeros(max(0, top - len(n)))]


def made(work, V, q):                                # what a perfect run of the FORM would leave in measure.py's file
    n, m = int((14.2 / q) ** 2) + 1, int((10.6 / q) ** 2)
    cnt, k = count(q, n), np.sqrt(np.arange(n)) * q
    f = {t: form(work, t, V) for t in (0.2, 0.8, 1.2)}
    on = lambda y, lg: np.exp(CubicSpline(np.r_[0.0, K], np.r_[np.log(y[0]), np.log(y)])(k)) if lg else CubicSpline(np.r_[0.0, K], np.r_[1.0, y])(k)
    h = f[1.2]
    E = []
    for j in range(h.shape[1]):
        base = h[:, j, 0] * np.exp(2 * K**2 / 9) / K**2
        far = K > 0.5 if V else K > 0
        u = np.exp(CubicSpline(K[far], np.log(base[far]))(np.maximum(k, K[far][0]))) * np.exp(-2 * k**2 / 9) * k**2
        e = u * cnt * q**3
        if V:
            low = (k > 0) & (k < 0.5001)
            tot = (h[:, j, 0] * SHELL)[K < 0.5].sum()
            c = (k > q - 1e-6) & (k < 2 * q + 1e-6)
            e[c] += (tot - e[low].sum()) * cnt[c] / cnt[c].sum()
        E.append(e)
    z = dict(E=np.array(E), q=q, dt=DR, count=cnt, t=[], r=[], C=[], E0=[])
    for t, a in f.items():
        for r in np.arange(0, t - 1e-9, 0.1):
            j = round(r / DR)
            g = CubicSpline(np.r_[0.0, K], np.r_[1.0, a[:, j, 1]])(k[:m])
            z["t"].append(t), z["r"].append(r), z["E0"].append(E[j][:m]), z["C"].append(E[j][:m] * g)
    return {a: (np.array(b) if isinstance(b, list) else b) for a, b in z.items()}


STAGE = {1: [("V = 0", k0) for k0 in (2.5, 4.0, 6.0)], 2: [("V = 1 less V = 0", k0) for k0 in (1.5, 2.5, 4.0)]}
HEAD = {1: 4.0, 2: 1.5}


def show(work, runs, stage):                         # runs: list of (file V0, file V1)
    for nm, k0 in STAGE[stage]:
        for t in (0.2, 0.8, 1.2):
            R = []
            for z0, z1 in runs:
                a = four(work, z0, t, k0, 0)
                if stage == 2:
                    b = four(work, z1, t, k0, 1)
                    a = {x: b[x] - a[x] for x in a}
                R.append([a[x] for x in "ABCDT"])
            R = np.array(R)
            if len(R) == 1:                          # test: the form's own exchange is the known answer; sums over the box's few waves near the carriers aren't
                R[:, 4] = R[:, 0]
            m = R.mean(0)
            s = np.abs(R / R[:, 4:] - m / m[4])[:, 1:4].max(0) if len(R) > 1 else np.zeros(3)
            print(f"{nm}, through k = {k0}, t = {t}: flux {m[4]:.5f} | over it less 1, per cent: " + "  ".join(f"{x} {100 * (y / m[4] - 1):+.1f}" for x, y in zip("ABCD", m)) + (f" | half the two seeds' difference B C D {' '.join(f'{100 * x:.1f}' for x in s)}" if len(R) > 1 else ""))
            yield k0, t, m[:4] / m[4] - 1, s


def one(B, X):
    if abs(X) <= 0.05 and abs(B) <= 0.05:
        return "NO FAULT SEEN at this time"
    if abs(X) <= 0.05 and abs(B) > 0.10:
        return "THE FORM'S AVERAGES g U don't fit this flow, the measured ones do"
    if abs(X) > 0.10:
        return "WRONG EVEN WITH THE MEASURED AVERAGES" + (", hidden in the form by its own" if abs(B) <= 0.05 else "")
    return "NOT DECIDED"


def word(d, s):                                      # d: A B C D less 1; the lines of ../split_22.md, section 5
    B, C, D = d[1:]
    if max(s) > 0.05:
        return "NO WORD (the two seeds differ too much)"
    c, e = one(B, C), one(B, D)
    if c == e and (c[:5] != "WRONG" or C * D > 0):
        return c + " [g is that of the form's own run]"
    return f"NOT DECISIVE: with the form's answers: {e}; with answers = averages: {c} [g is that of the form's own run]"


if __name__ == "__main__":
    stage, work = int(sys.argv[2]), sys.argv[3]
    if sys.argv[1] == "test":
        runs = [(made(work, 0, 1 / 6), made(work, 1, 1 / 6) if stage == 2 else None)]
    else:
        L = [dict(np.load(x)) for x in sys.argv[4:]]
        for z in L:
            z["count"] = count(float(z["q"]), z["E"].shape[1])
        runs = [(L[0], L[2]), (L[1], L[3])] if stage == 2 else [(L[0], None), (L[1], None)]
    if sys.argv[1] == "read" and stage == 2:
        sys.exit("stage 2 has not been cleared")
    early, say = None, []
    for k0, t, d, s in show(work, runs, stage):
        if t == 0.2 and k0 == 4.0 and stage == 1:
            early = abs(d[1]) <= 0.05
        if t == 1.2 and sys.argv[1] == "read":
            say.append(f"{'HEADLINE' if k0 == HEAD[stage] else 'beside'}, through k = {k0}: {word(d, s)}")
    if stage == 1:
        print("early check, B within 5% at t = .2 through k = 4:", "passed" if early else "NOT PASSED: no word is given")
    print("\n".join(say) if early else "")
