"""How many partner sums does one renewal with held memory need, when its matrix can't be built (as between walls) and is only applied?
GMRES to a tenth on the round field, guided by (a) loss and viscosity only, the bench's present guide; (b) the same plus an exact solve on half the waves. Then whole solves with such inexact renewals."""
from count_rounds import *
from scipy.interpolate import CubicSpline

def gmres(A, b, guide, tol, most=60):
    beta = np.linalg.norm(b); Q, Z, H = [b / beta], [], np.zeros((most + 1, most))
    for j in range(most):
        Z.append(guide(Q[j])); w = A @ Z[j]
        for i, q in enumerate(Q): H[i, j] = q @ w; w = w - H[i, j] * q
        H[j + 1, j] = np.linalg.norm(w); Q.append(w / (H[j + 1, j] + 1e-300)); rhs = np.zeros(j + 2); rhs[0] = beta; y = np.linalg.lstsq(H[:j + 2, :j + 1], rhs, rcond=None)[0]
        if np.linalg.norm(H[:j + 2, :j + 1] @ y - rhs) < tol * beta: break
    return np.array(Z).T @ y, j + 1

def solve(job):
    nu, st, kind, truth, tol = job; m = Round(nu, 10); m.evals = 0; lr = start(m, st, truth); v = 2 * nu * m.k**2; s = np.log(m.k); half = np.r_[np.arange(0, m.n - 1, 2), m.n - 1]; inner = []
    P = CubicSpline(s[half], np.eye(len(half)))(s)                                  # half the waves -> all
    while m.evals < 60:
        e, g, b = m.residual(lr); r = np.exp(lr)
        if abs(e).max() < .01 and abs(np.exp(lr - truth) - 1).max() < .01: break
        size = np.maximum.reduce([m.f, g, abs(b * r), v * r]); A = m.slope(r); A[np.diag_indices(m.n)] -= v * r; A /= size[:, None]; d = -(abs(b) + v) * r / size
        if kind == "both nets": Ac = np.linalg.inv((A @ P)[half])
        def guide(x):
            if kind != "both nets": return x / d
            y = P @ (Ac @ x[half]); return y + (x - A @ y) / d                       # the second A is one more sum, counted below
        step, n = gmres(A, -e, guide, tol); inner.append(n * (2 if kind == "both nets" else 1)); lr = lr + np.clip(step, -1, 1)
    return nu, st, kind, tol, m.evals if m.evals < 60 else None, inner

if __name__ == "__main__":
    T0 = time.time()
    with Pool(4) as pool:
        tr = dict(zip(NUS, [x[0] for x in pool.map(converged, [Round(nu, 10) for nu in NUS])]))
        for q in pool.imap(solve, [(nu, st, kind, tr[nu], tol) for kind in ("loss only", "both nets") for tol in (.1, .3) for nu in NUS for st in ("slope 1", "energy x 10", "10 percent off")]): print("nu %g, %-14s guide: %s, inner accuracy %g: evaluations %s, partner sums in each renewal %s" % q, "= %d in all" % sum(q[5]), flush=True)
    print("wall %.0f s" % (time.time() - T0))
