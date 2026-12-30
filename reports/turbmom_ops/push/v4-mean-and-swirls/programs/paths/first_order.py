"""Version 2.2's equations (push/next-form/page.md, (2) to (7)) without shear, settled, energies R_q = E_q P_q given, loss n_k: exchange of a trio to the first order beyond pairs,
in closed form (Solvor; written without opening version 9's paths_* files). And the same equations solved in time on a six-wave net, to check it.
  T = int_0^oo G_k x G_p x G_q sigma dtau = sum_legs [1 + M_leg] T0,   T0 = sigma/D,  D = n_k + n_p + n_q,  M_k = int_0^oo e^(-lam tau) (rate of (3), first order) dtau, lam = n_p + n_q."""
import numpy as np, sys, time
I3 = np.eye(3)
def P(k): k = np.asarray(k, float); s = k @ k; return I3 - np.outer(k, k)/s if s > 0 else 0*I3
def parts(k, lam, Q, E, n):
    """The three pieces of M_k: pressure loss h, scattered piece S, nudged partners Z; sums over all q in Q (both signs)."""
    k = np.asarray(k, float); K = n(k); D = lam + K; Pk = P(k); H = 0*I3; S = 0*I3; Z = 0*I3
    for q, e in zip(Q, E):
        m = k + q; mm = m @ m
        if mm < 1e-12: continue
        a, b = n(q), n(m); Pq, Pm = P(q), P(m); v = Pq @ k; s = k @ v; w = Pk @ q; B = lam + b; A = lam + a
        H -= 2*e*s*np.outer(w, w)/mm/(D*(D+a))                                                                      # (5): c_q(t,t) has (1 - e^(-a tau))/a
        S -= e*(b - K)*(1/(D+a) + 1/(B+a))/(B*D) * Pk @ Pm @ (s*I3 + np.outer(v, q)) @ Pk                             # (6)
        Z += e*(a - K)/(D*A) * (np.outer(Pk @ v, w)/(D+a) + Pk @ (np.outer(v, Pm @ q) + np.outer(Pq @ Pm @ q, q)) @ Pk/(A+b))  # (7); its first term as judged, - c q^T: falls out of the sum over +q, -q
    return H, S, Z
def source(k, E):
    """sigma for legs k[0..2], sum zero: < (rate of u_k) u_p u_q > + ..., Gaussian, without the factor -i."""
    s = np.zeros((3, 3, 3)); R = [E[a]*P(k[a]) for a in range(3)]; ax = "abc"
    for a in range(3):
        b, c = (a+1) % 3, (a+2) % 3; Pa = P(k[a]); kb, kc = k[a] @ R[b], k[a] @ R[c]
        s += np.einsum("%s,%s%s->abc" % (ax[b], ax[a], ax[c]), kb, Pa @ R[c]) + np.einsum("%s,%s%s->abc" % (ax[c], ax[a], ax[b]), kc, Pa @ R[b])
    return s
def transfer(k, T):
    """Energy handed to each leg by the trio (up to one common factor): contraction of T with that leg's own coupling."""
    o = []
    for a in range(3):
        U = np.moveaxis(T, a, 0); b, c = [x for x in range(3) if x != a]                                               # du_a = -i P_a [(k_a.u_-b) u_-c + (k_a.u_-c) u_-b]
        o.append(np.einsum("abb,a->", np.moveaxis(U, 1, 1).transpose(0, 2, 1)*0, k[a]) + np.einsum("aba,b->", U, k[a]) + np.einsum("aac,c->", U, k[a]))
    return np.array(o)
def legs(T0, M): return [np.einsum("ax,xbc->abc", M[0], T0), np.einsum("bx,axc->abc", M[1], T0), np.einsum("cx,abx->abc", M[2], T0)]
def order1(k, Ek, Q, E, n):
    N = [n(x) for x in k]; D = sum(N); T0 = source(k, Ek)/D; pc = [parts(k[a], D - N[a], Q, E, n) for a in range(3)]
    return T0, [sum(legs(T0, [pc[a][j] for a in range(3)])) for j in range(3)]
# ---- the same equations solved in time, settled, functions of age
def solve(W, EW, n, eps, dt, Nt, its=8):
    """W: waves with energy (one of each +-), G as fields of age. Waves outside answer linearly (that changes only the next order)."""
    t = dt*np.arange(Nt+1); key = lambda k: tuple(np.round(k, 6)); G = {}; Q = [s*w for w in W for s in (1, -1)]; EQ = [eps*e for e in EW for s in (1, -1)]
    lin = lambda k: np.exp(-n(k)*t)[:, None, None]*P(k); ix = {}
    for w in W: ix[key(w)] = ix[key(-w)] = key(w); G[key(w)] = lin(w)
    get = lambda k: G[ix[key(k)]] if key(k) in ix else lin(k)
    cum = lambda f: np.concatenate([0*f[:1], np.cumsum((f[1:]+f[:-1])/2, 0)*dt])
    for it in range(its):
        new = {}
        for w in W:
            Pk = P(w); g = G[key(w)]; rate = np.zeros_like(g)
            for q, e in zip(Q, EQ):
                m = w + q
                if m @ m < 1e-12: continue
                Gq, Gm = get(q), get(m); Iq = cum(Gq) @ w; IqT = cum(np.swapaxes(Gq, 1, 2)) @ w; Jm = cum(np.swapaxes(Gm, 1, 2)) @ q; Bm, Bq = -(n(m) - n(w)), -(n(q) - n(w)); pq = Pk @ q
                rate -= np.einsum("t,ab,tbc->tac", 2*e*(Iq @ w)/(m @ m), np.outer(pq, pq), g)
                for i in range(1, Nt+1):
                    x = np.arange(i+1); y = i - x; wt = np.full(i+1, dt); wt[[0, -1]] /= 2; gx = g[:i+1]                  # x = r - s, y = t - r
                    c = Iq[x] + IqT[y]; ct = Iq[i] - Iq[y]
                    s1 = np.einsum("r,rab,rbc->ac", wt*(c @ w), Gm[y], gx) + np.einsum("r,rab,rb,rc->ac", wt, Gm[y], c, np.einsum("b,rbc->rc", q, gx))
                    qg = np.einsum("b,rbc->rc", q, gx); jg = np.einsum("rb,rbc->rc", Jm[y], gx)
                    z = -np.einsum("r,ra,rc->ac", wt, ct, qg) - np.einsum("r,rab,b,rc->ac", wt, Gq[y], w, jg) - np.einsum("r,rab,rb,rc->ac", wt, Gq[y], Jm[y], qg)
                    rate[i] += e*Pk @ (Bm*s1 + Bq*z)
            d = np.exp(n(w)*t)[:, None, None]; new[key(w)] = lin(w) + cum(d*rate)/d
        ch = max(abs(new[k] - G[k]).max() for k in G); G = new
        if ch < 1e-13: break
    return t, G, get
if __name__ == "__main__":
    c0 = time.process_time(); x, y, z = np.array([1., 0, 0]), np.array([0., 1, 1]), np.array([1., -1, 1]); W = [x, y, z, y-x, z-x, z-y]; EW = [1., .3, .7, .2, .5, .1]; n = lambda k: .5*(k @ k)
    k = [x, y-x, -y]; Ek = [EW[0], EW[3], EW[1]]; Q = [s*w for w in W for s in (1, -1)]; EQ = [e for e in EW for s in (1, -1)]
    T0, X = order1(k, Ek, Q, EQ, n); f = sum(X); nr = np.linalg.norm(f)
    print("six waves, trio (0, x, y): |T0| %.5f; first correction over T0's size: h %.4f, S %.4f, Z %.4f, all %.4f; transfers T0 %s (sum %.0e), correction %s (sum %.0e)" % (np.linalg.norm(T0), *[np.linalg.norm(u)/np.linalg.norm(T0) for u in X], nr/np.linalg.norm(T0), transfer(k, T0).round(5), transfer(k, T0).sum(), transfer(k, f).round(5), transfer(k, f).sum()))
    def T(eps, dt, Tm):
        t, G, get = solve(W, EW, n, eps, dt, int(round(Tm/dt))); w = np.full(len(t), dt); w[[0, -1]] /= 2; s = source(k, Ek); g = [get(a) for a in k]; l = [np.exp(-n(a)*t)[:, None, None]*P(a) for a in k]
        q = lambda h: np.einsum("t,tax,tby,tcz,xyz->abc", w, *h, s, optimize=True); return (q(g) - q(l))/eps
    for eps in (.02, .01, .005):
        a, b = T(eps, .1, 8.), T(eps, .05, 8.); r = b + (b - a)/3
        print("  coupling^2 %.3f: (T - T0)/coupling^2 against the formula, miss over the correction's size: step .1 %.5f, step .05 %.5f, both joined %.5f" % (eps, *[np.linalg.norm(u - f)/nr for u in (a, b, r)]), flush=True); globals().setdefault("R", []).append(r)
    print("  pairs of couplings joined to zero: miss %.6f, %.6f; core minutes %.1f" % (*[np.linalg.norm(2*R[i+1] - R[i] - f)/nr for i in (0, 1)], (time.process_time()-c0)/60))
