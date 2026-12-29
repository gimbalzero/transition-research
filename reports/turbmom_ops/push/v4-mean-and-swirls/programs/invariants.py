"""How many quadratic forms does the flow's own exchange keep? python invariants.py
Euler's quadratic term B(u,u) = -P (u.grad)u cut to a finite set of waves. A form Phi is kept if u.Phi B(u,u) = 0 for every u.
Random states u give one linear equation each for Phi; the forms kept are what is left (singular values at rounding level)."""
import itertools, numpy as np
def basis(cut, box):
    ks = [k for k in itertools.product(range(-3, 4), repeat=3) if any(k) and cut(k)]; half = [k for k in ks if k > (0, 0, 0)]; e = []
    for k in half:
        q = np.array(k)*box; a = np.cross(q, [.3, .5, .8]); a /= np.linalg.norm(a); b = np.cross(q, a)/np.linalg.norm(q)
        e += [(k, a*1.0), (k, a*1j), (k, b*1.0), (k, b*1j)]
    return ks, e
def run(name, cut, box=(1, 1, 1), seed=0):
    box = np.array(box, float); ks, e = basis(cut, box); n = len(e); ix = {k: i for i, k in enumerate(ks)}; K = np.array(ks)*box
    E = np.zeros((n, len(ks), 3), complex)                                          # orthonormal real basis, field at every wave
    for i, (k, v) in enumerate(e): E[i, ix[k]] = v/np.sqrt(2); E[i, ix[tuple(-x for x in k)]] = np.conj(v)/np.sqrt(2)
    tr = [(ix[p], ix[q], ix[s]) for p in ks for q in ks if (s := tuple(a+b for a, b in zip(p, q))) in ix]; p, q, s = np.array(tr).T
    iu = np.triu_indices(n); m = len(iu[0]); M = m + 60; rng = np.random.default_rng(seed); A = np.empty((M, m)); inv = []
    for j in range(M):
        x = rng.normal(size=n); u = np.tensordot(x, E, 1); f = np.zeros_like(u); np.add.at(f, s, -1j*(u[p]*K[q]).sum(1)[:, None]*u[q])
        f -= K*((f*K).sum(1)/(K**2).sum(1))[:, None]; b = np.einsum("ikc,kc->i", E.conj(), f).real
        S = np.outer(x, b); A[j] = (S + S.T)[iu]/(np.linalg.norm(x)*np.linalg.norm(b))
    sv = np.linalg.svd(A, compute_uv=False); kept = int((sv < 1e-10*sv[0]).sum())
    H = np.einsum("ikc,jkc->ij", E.conj(), 1j*np.cross(K[None], E)).real             # helicity form
    res = [np.abs(A @ (Q*np.where(np.eye(n) > 0, 1, 2)/2)[iu]).max() for Q in (np.eye(n), (H + H.T)/2)]
    print("%-34s waves %3d, numbers in a state %3d, forms %5d, kept %d; last kept/first lost singular value %.0e / %.0e; energy, helicity kept to %.0e, %.0e"
          % (name, len(ks), n, m, kept, sv[-kept]/sv[0], sv[-kept-1]/sv[0], *res))
if __name__ == "__main__":
    c1 = lambda k: max(map(abs, k)) <= 1; s4 = lambda k: sum(x*x for x in k) <= 4; s5 = lambda k: sum(x*x for x in k) <= 5
    run("cube |k_i| <= 1, equal sides", c1); run("same, sides 1, 1.37, .61", c1, (1, 1.37, .61)); run("ball k^2 <= 4", s4); run("ball k^2 <= 4, unequal sides", s4, (1, 1.37, .61))
    run("ball k^2 <= 5, unequal sides", s5, (1, 1.37, .61))
