"""Exact balance of the momentum carried, term by term, along a run (carry_lines.md).  python carry.py --N 32 --seed 3 --T 2000 --out F [--xmean]
S = -2 <u_x u_y cos y>.  dS/dt = Q(u, du/dt),  Q(u, g) = -2 <(u_x g_y + u_y g_x) cos y>.
u = b(y,t) + r(y,z,t) + w: plane mean, rest of the mean over x, waves. Each pair of parts gives 'handed on' -(p.grad)q - (q.grad)p and the pressure that answers it."""
import argparse, time, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from copies import Box, PAIRS, IDX
TERMS = ["production", "carried by b", "p on b", "rr on", "rr p", "rw on", "rw p", "ww>x-mean on", "ww>x-mean p", "ww>w on", "ww>w p", "viscosity"]       # "on" summed over waves is carrying across y, nothing about sizes
EXTRA = "of ww>w p: redistribution, -2 <p cos y (d_y u_x + d_x u_y)>"           # 13th row of the tables, description only, not a term of the sum

def cosy(s, a):                                              # (cos y a), waves of the box only
    K = (s.N - 1)//3; up = np.roll(a, 1, -2); up[..., K+1, :] = 0; dn = np.roll(a, -1, -2); dn[..., K, :] = 0
    return (up + dn)/2
def terms(s, u):                                             # per wave: contribution of each term to dS/dt
    kx, ky, kz = s.k; b = u*((kx == 0) & (kz == 0)); r = u*(kx == 0) - b; w = u - b - r
    h = cosy(s, u); q = lambda g: -2*s.w*(h[0].conj()*g[1] + h[1].conj()*g[0]).real
    B, R, W, db = s.phys(np.stack([b, r, w, 1j*ky*b]))
    def pair(p, v, same=False):
        t = s.spec(np.stack([p[i]*v[j] + (0 if same else v[i]*p[j]) for i, j in PAIRS]))
        on = -np.stack([sum(1j*s.k[j]*t[IDX[i, j]] for j in range(3)) for i in range(3)])*s.mask
        return on, s.proj(on) - on
    V = R + W; g = np.zeros_like(u); g[0] = -s.spec(V[1]*db[0])*s.mask; prod = q(g)
    on, p = pair(B, V); out = [prod, q(on) - prod, q(p)]
    for x in (pair(R, R, True), pair(R, W)): out += [q(x[0]), q(x[1])]
    on, p = pair(W, W, True); m = kx == 0
    out += [q(on)*m, q(p)*m, q(on)*~m, q(p)*~m, q(-s.nu*s.k2*u)]
    P = -1j*(s.k*on).sum(0)*s.ik2; out.append(-2*s.w*(cosy(s, 1j*ky*u[0] + 1j*kx*u[1]).conj()*P).real*~m)
    return np.array(out), float(-2*(s.w*(h[0].conj()*u[1]).real).sum())
def tables(s, u):
    f, S = terms(s, u); K = (s.N - 1)//3; kx = abs(s.k[0]).astype(int); kh = np.rint(np.hypot(s.k[0], s.k[2])).astype(int)
    tab = lambda c, n: np.array([np.bincount(c.ravel(), x.ravel(), n) for x in f])
    m = np.sqrt(2)*abs(u[:, 0, 1:K+1, 0])
    return tab(kx, K+1), tab(kh, 2*K), S, -2*u[0][0, 1, 0].imag, s.dot(u, u)/2

def main():
    p = argparse.ArgumentParser(); a = p.add_argument
    a("--N", type=int, default=32); a("--nu", type=float, default=.053333); a("--seed", type=int, default=3); a("--T", type=float, default=1000); a("--xmean", action="store_true"); a("--out", required=True)
    o = p.parse_args(); s = Box(o.N, o.nu, xmean=o.xmean); rng = np.random.default_rng(o.seed); dt = .04
    X = s.random(rng, 1, 1.); X[0] += s.F*2/abs(s.F).max()*.5; n = n0 = 0; acc = [[], [], []]; ck = o.out + ".npz"; t0 = time.time()
    if os.path.exists(ck): z = np.load(ck); X, n0, acc = z["X"], int(z["n"]), [list(z[k]) for k in ("kx", "kh", "row")]
    log = open(o.out + ".log.txt", "a"); print(vars(o), "from step", n0, file=log, flush=True)
    for n in range(n0, int(round(o.T/dt))):
        X = s.advance(X, dt)
        if (n+1) % 25 == 0:
            x, h, S, A, E = tables(s, X[0]); acc[0].append(x); acc[1].append(h); acc[2].append([(n+1)*dt, S, A, E])
            if not np.isfinite(E): raise SystemExit("BLEW UP")
        if (n+1) % 1250 == 0:
            np.savez(ck, X=X, n=n+1, kx=acc[0], kh=acc[1], row=acc[2]); print("t %.0f, %.0f s" % ((n+1)*dt, time.time()-t0), file=log, flush=True)
    np.savez(ck, X=X, n=max(n+1, n0) if n0 < int(round(o.T/dt)) else n0, kx=acc[0], kh=acc[1], row=acc[2]); print("done", file=log)
if __name__ == "__main__": main()
