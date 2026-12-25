"""Test 1 of 'does it stay alive': one fixed streak and its weak waves, seventh and eighth form against the exact linear equation.
Marks S1 to S3, fixed first: reports/turbmom_ops/pieces/wall/alive_test.md.  Screen-grade; no flow solved.
Second program.  The first marched all averages in time: unstable for the seventh form (P5 failed), and its exact matrix kept a motion along k, so that S3
had no case to test.  With the streak fixed the seventh form is an eigenvalue problem and the eighth a linear equation with memory for 36 numbers."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.v2_alive import Box, Kept, Noise, across, chain, exact_chain
CASES = [(kx, ky, g) for g in (0, .5) for ky in (0, .5) for kx in (.2, .4, .6, .8, 1.2, 1.5)]
PAIR = [np.array([[1, 0], [0, 0]]), np.array([[0, 0], [0, 1]]), np.array([[0, 1], [1, 0]]) / 2**.5, np.array([[0, 1j], [-1j, 0]]) / 2**.5]
T_END = 240.0

def growth(job):
    """growth rate, change of it over the end of the run, lowest eigenvalue of any average over the size of all, total energy turned negative"""
    name, c, nu, dt, age, lags = job
    if name == "exact": return 2 * np.linalg.eigvals(exact_chain(*c, nu, solenoidal=True)).real.max(), 0.0, 0.0, False
    k, tri, _ = chain(*c)
    b, n = Box(k, tri, nu), (len(k) - 2) // 2
    Rs = np.zeros((b.W, 3, 3), complex); Rs[:2, 0, 0] = .25
    base = []                                                                # Hermitian averages of the n waves, orthonormal
    for m in range(n):
        E = across(k[2 + m])
        for q in PAIR:
            X = np.zeros((b.W, 3, 3), complex); X[2 + m] = E @ q @ E.T; X[2 + n + m] = X[2 + m].conj(); base.append(X)
    base = np.array(base); d = len(base); B = base[:, 2:2+n]
    numbers = lambda N: np.einsum("jwab,iwab->ij", N[:, 2:2+n], B.conj(), optimize=True).real         # [number, lag]
    lowest = lambda r: np.linalg.eigvalsh(np.einsum("i,iwab->wab", r, B)).min() / np.linalg.norm(r)
    visc = np.array([-2 * nu * (k[2 + i // 4] @ k[2 + i // 4]) for i in range(d)])
    energy = np.tile([1.0, 1, 0, 0], n)
    if name == "seventh":
        s = np.r_[0, np.geomspace(.02, 30 / nu, lags)]
        f = Noise(s, hold=True); f.begin(b, 0); f.A = b.curve(Rs, k, s)[0]
        w = np.r_[np.diff(s) / 2, 0] + np.r_[0, np.diff(s) / 2]
        # exchange is linear in the waves beside the streak: R = streak + X, the X X part doesn't exist in this set of triads
        M = np.stack([numbers(f.density(Rs + X, k)) @ w for X in base], 1) + np.diag(visc)
        e, V = np.linalg.eig(M); i = e.real.argmax(); r = V[:, i].real
        r = r * np.sign(r @ energy)
        return e[i].real, 0.0, min(0.0, lowest(r)), False
    J = int(round(age / dt)); f = Kept(J, hold=True); f.begin(b, dt)
    f.response(Rs, k)                                                        # memory from the bare streak, kept from here on
    K = np.stack([numbers(f.response(Rs + X, k)) for X in base], 2).transpose(0, 2, 1)                 # [out, in, age]
    steps = int(round(T_END / dt)); H = np.zeros((d, steps + 1)); H[:, 0] = energy / np.linalg.norm(energy)
    logs, scale, low, neg, D = np.zeros(steps + 1), 0.0, 0.0, False, np.exp(visc * dt)
    def memory(i):                                                           # trapezoid over the lags, the oldest one half
        m = min(i, J)
        if m == 0: return np.zeros(d)
        q = np.full(m + 1, dt); q[[0, -1]] = dt / 2
        return K[:, :, :m + 1].reshape(d, -1) @ (H[:, i - m:i + 1][:, ::-1] * q).reshape(-1) if m == J else np.einsum("abj,bj->a", K[:, :, :m + 1], H[:, i - m:i + 1][:, ::-1] * q)
    for i in range(steps):
        N = memory(i)
        H[:, i + 1] = D * (H[:, i] + dt * N)
        H[:, i + 1] = D * (H[:, i] + dt / 2 * N) + dt / 2 * memory(i + 1)
        size = np.linalg.norm(H[:, i + 1])
        logs[i + 1] = scale + np.log(size)
        neg = neg or H[:, i + 1] @ energy < 0
        if i % 10 == 9: low = min(low, lowest(H[:, i + 1]))
        if not 1e-3 < size < 1e3: H[:, :i + 2] /= size; scale += np.log(size)
    t = dt * np.arange(steps + 1); fit = lambda a, z: np.polyfit(t[(t >= a) & (t <= z)], logs[(t >= a) & (t <= z)], 1)[0]
    g = fit(T_END / 2, T_END)
    return g, abs(fit(T_END * .75, T_END) - fit(T_END / 2, T_END * .75)), low, neg

if __name__ == "__main__":
    F = [("exact", 0, 0, 0), ("seventh", 0, 0, 90), ("eighth", .2, 60, 0), ("seventh", 0, 0, 150), ("eighth", .1, 60, 0), ("eighth", .2, 120, 0)]
    with ProcessPoolExecutor(4) as pool:
        for nu, forms in ((.02, F), (.005, F[:3])):
            r = list(pool.map(growth, [(f[0], c, nu, *f[1:]) for f in forms for c in CASES], chunksize=1)); n = len(CASES)
            r = [r[i * n:(i + 1) * n] for i in range(len(forms))]
            g = [np.array([x[0] for x in q]) for q in r]; ex = g[0]; top = ex.max(); on, no = ex > .1 * top, ex <= 0
            print(f"\nviscosity 1/{1/nu:.0f}: growth rate of the waves' energy, streak sin z   (- : total energy of the waves turns negative on the way)")
            print("  kx   ky  gam    exact   seventh    eighth")
            for i, c in enumerate(CASES): print(f"  {c[0]:.1f}  {c[1]:.1f}  {c[2]:.1f}  {ex[i]:7.4f}  {g[1][i]:8.4f}  {g[2][i]:8.4f}{' -' if r[2][i][3] else ''}")
            print(f"  lowest eigenvalue over the size of all averages: seventh {min(x[2] for x in r[1]):.1e}, eighth {min(x[2] for x in r[2]):.1e}, eighth where the exact waves grow fast {min(x[2] for x, q in zip(r[2], on) if q):.1e}")
            for m, q in zip(("seventh", "eighth"), g[1:3]):
                print(f"  {m}: S1 {'holds' if np.all(q[on] > 0) else 'FAILS'} ({(q[on] > 0).sum()} of {on.sum()});  "
                      f"S2 {'holds' if .5 <= q.max() / top <= 2 else 'FAILS'} (largest growth {q.max() / top:.2f} of the exact one);  "
                      f"S3 {'holds' if q[no].max() < .25 * top else 'FAILS'} ({no.sum()} cases without exact growth, largest there {q[no].max() / top:.2f} of the largest exact)")
            if len(g) > 3:
                for a, c, t in ((1, 3, "seventh, 150 lags for 90"), (2, 4, "eighth, half step"), (2, 5, "eighth, memory to 120 instead of 60")):
                    e = abs(g[a] - g[c]) / top
                    print(f"  P5 {t}: largest change {e.max():.3f} of the largest exact growth: {'holds' if e.max() < .05 else 'FAILS'};  over the cases with exact growth {e[~no].max():.3f}")
