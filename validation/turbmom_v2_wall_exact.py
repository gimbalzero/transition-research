"""Paper checks for piece 3, the smooth wall (reports/turbmom_ops/pieces/wall/page.md, section 6; marks fixed there before this was written).
Exact statements only: no turbulent flow is solved, nothing is read from data, nothing is fitted.
C1 wall series; C2 energy limits; C3 order of the vorticity source at the wall; C4 the ceiling on friction."""
import numpy as np
import sympy as sp
from numpy.polynomial import legendre as G
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar

def say(t, ok): print(f"{t:100s} {'holds' if ok else 'FAILS'}")

# ---- C1: put unknown wall series into the full equations and solve order by order
x, y, z, t, nu, G0, S0 = sp.symbols("x y z t nu G0 S0")
f = lambda n: sp.Function(n)(x, z, t)
N = 4
us, vs, ws, ps = [[f(f"{c}{n}") for n in range(N + 1)] for c in "uvwp"]
ser = lambda s: sum(s[n] * y**n for n in range(N + 1))
zero = {us[0]: 0, vs[0]: 0, ws[0]: 0}
u, v, w, p = [ser(s).subs(zero) for s in (us, vs, ws, ps)]
# steady mean flow: nu U'' = -G0 + d<uv>/dy, and <uv> starts at y^3, so U = S0 y - G0 y^2/(2 nu) + O(y^4)
U = S0 * y - G0 * y**2 / (2 * nu)
lap = lambda q: sum(sp.diff(q, s, 2) for s in (x, y, z))
adv = lambda q: u * sp.diff(q, x) + v * sp.diff(q, y) + w * sp.diff(q, z) + U * sp.diff(q, x)
co = lambda e, n: sp.expand(e).coeff(y, n)
div = sp.diff(u, x) + sp.diff(v, y) + sp.diff(w, z)
a, c, P0 = us[1], ws[1], ps[0]
sol = {vs[1]: co(div, 0) * 0}
sol[vs[2]] = -(sp.diff(a, x) + sp.diff(c, z)) / 2
sol[us[2]] = sp.diff(P0, x) / (2 * nu)          # from the momentum equation at the wall, order 0
sol[ws[2]] = sp.diff(P0, z) / (2 * nu)
sol[vs[3]] = -(sp.diff(P0, x, 2) + sp.diff(P0, z, 2)) / (6 * nu)
put = lambda e: sp.expand(e.subs(sol).doit())
mom = lambda q, d: sp.diff(q, t) + adv(q) + sp.diff(p, d) - nu * lap(q)
ok = [put(co(mom(u, x), 0)) == 0, put(co(mom(w, z), 0)) == 0, put(co(div, 0)) == 0, put(co(div, 1)) == 0, put(co(div, 2)) == 0]
say("C1 W1: coefficients of y^1 to y^3 satisfy continuity and momentum along the wall", all(ok))
nl = [u * sp.diff(q, x) + v * sp.diff(q, y) + w * sp.diff(q, z) for q in (u, w)]
mf = U * sp.diff(u, x) + v * sp.diff(U, y)
low = [put(co(e, n)) for e in nl + [mf] for n in (0, 1)]
say("C1 W2: main-flow and swirl-swirl terms along the wall vanish at order y^0 and y^1", all(e == 0 for e in low))
say("C1 W2: and don't at order y^2", all(put(co(e, 2)) != 0 for e in nl + [mf]))
uv = put(co(-u * v, 3))
say("C1 W3: -uv at y^3 is a(a_x + c_z)/2, and a a_x is an x-derivative", sp.simplify(uv - a * (sp.diff(a, x) + sp.diff(c, z)) / 2) == 0
    and all(put(co(u * v, n)) == 0 for n in (0, 1, 2)))
src = sp.diff(nl[0], z) - sp.diff(nl[1], x)
say("C1 W6: swirl-swirl source of wall-normal vorticity starts at y^2", all(put(co(src, n)) == 0 for n in (0, 1)) and put(co(src, 2)) != 0)

# ---- basis: polynomials on [-1, 1]; v with v = v' = 0, vorticity with value 0 at the walls
def basis(n, ny=None):
    Y, W = G.leggauss(ny or 3 * n + 12)
    out = []
    for m in (2, 1):
        rows = []
        for j in range(n):
            c0 = G.legmul(G.poly2leg([1, 0, -1]) if m == 1 else G.poly2leg([1, 0, -2, 0, 1]), np.eye(n)[j])
            rows.append([G.legval(Y, c0), G.legval(Y, G.legder(c0)), G.legval(Y, G.legder(c0, 2))])
        out.append(np.transpose(rows, (1, 2, 0)))       # [derivative, point, function]
    return Y, W, out[0], out[1]

def forms(n, kx, kz, shear, B):
    """loss D and supply N = -Re<u* v> shear for one wave, as Hermitian matrices over (v, vorticity)"""
    Y, W, V, H = B
    k2 = kx * kx + kz * kz
    g = lambda A, C, q=1.0: (A * (W * q)[:, None]).T @ C
    D = np.zeros((2 * n, 2 * n), complex); M = D.copy()
    D[:n, :n] = (g(V[2], V[2]) + 2 * k2 * g(V[1], V[1]) + k2**2 * g(V[0], V[0])) / k2
    D[n:, n:] = (g(H[1], H[1]) + k2 * g(H[0], H[0])) / k2
    s = shear(Y)
    Uc = np.hstack([1j * kx * V[1], -1j * kz * H[0]]) / k2      # u from v and the vorticity
    Vc = np.hstack([V[0], 0 * H[0]]).astype(complex)
    X = -(Uc.conj() * (W * s)[:, None]).T @ Vc
    return D, (X + X.conj().T) / 2

def limit(shear, kxs, kzs, n):
    B = basis(n); best = (np.inf, 0, 0)
    for kx in kxs:
        for kz in kzs:
            D, M = forms(n, kx, kz, shear, B)
            r = 1 / eigh(M, D, eigvals_only=True)[-1]
            best = min(best, (r, kx, kz))
    k = best[1:]
    fine = minimize_scalar(lambda q: 1 / eigh(*forms(n, k[0], q, shear, B)[::-1], eigvals_only=True)[-1], bracket=(k[1] * .95, k[1] * 1.05), tol=1e-7)
    return fine.fun, k[0], fine.x

print()
for name, sh, want, ret in (("channel", lambda q: -2 * q, 49.60, lambda R: np.sqrt(2 * R)), ("Couette", lambda q: 1 + 0 * q, 20.66, np.sqrt)):
    r = [limit(sh, np.arange(0, 3.01, .25), np.arange(.5, 4.01, .25), n) for n in (16, 24)]
    print(f"   {name}: Re {r[0][0]:.4f}, {r[1][0]:.4f} (two resolutions) at kx {r[1][1]:.2f}, kz {r[1][2]:.3f};  Re_tau {ret(r[1][0]):.3f}")
    say(f"C2 {name}: energy limit {want} within 0.5%, resolutions agree", abs(r[1][0] / want - 1) < 5e-3 and abs(r[0][0] / r[1][0] - 1) < 1e-4)

# ---- C3: two random swirls between walls; vorticity source of their product, before and after the viscous memory on the receiving side
print()
rng = np.random.default_rng(3); n = 10
Y, W, V, H = basis(n)
def ev(cv, ch, k, at):
    kx, kz = k; k2 = kx * kx + kz * kz
    lv = sum(np.pad(c * G.legmul(G.poly2leg([1, 0, -2, 0, 1]), np.eye(n)[j]), (0, n + 6 - len(G.legmul(G.poly2leg([1, 0, -2, 0, 1]), np.eye(n)[j])))) for j, c in enumerate(cv))
    lh = sum(np.pad(c * G.legmul(G.poly2leg([1, 0, -1]), np.eye(n)[j]), (0, n + 6 - len(G.legmul(G.poly2leg([1, 0, -1]), np.eye(n)[j])))) for j, c in enumerate(ch))
    q = lambda l, d=0: G.legval(at, G.legder(l, d) if d else l)
    f3 = lambda d: (1j * (kx * q(lv, 1 + d) - kz * q(lh, d)) / k2, q(lv, d), 1j * (kz * q(lv, 1 + d) + kx * q(lh, d)) / k2)
    return f3(0), f3(1)
def source(A, B, at):
    """wall-normal vorticity of -(a.grad b + b.grad a) for waves ka + kb"""
    (ca, ka), (cb, kb) = A, B
    a0, a1 = ev(*ca, ka, at); b0, b1 = ev(*cb, kb, at)
    adv = lambda f, g0, g1, kg, i: f[0] * 1j * kg[0] * g0[i] + f[1] * g1[i] + f[2] * 1j * kg[1] * g0[i]
    Nx, Nz = [-(adv(a0, b0, b1, kb, i) + adv(b0, a0, a1, ka, i)) for i in (0, 2)]
    return 1j * (ka[1] + kb[1]) * Nx - 1j * (ka[0] + kb[0]) * Nz
r = lambda: rng.normal(size=n) + 1j * rng.normal(size=n)
pairs = [((r(), r()), tuple(rng.uniform(.5, 4, 2)), (r(), r()), tuple(rng.uniform(.5, 4, 2))) for _ in range(5)]
m = np.arange(1, 400); Yq, Wq = G.leggauss(900); sn = lambda q: np.sin(np.pi / 2 * np.outer(q + 1, m))
def powers(yy):
    pw = []
    for ca, ka, cb, kb in pairs:
        A, B = (ca, ka), (cb, kb); k2 = (ka[0] + kb[0])**2 + (ka[1] + kb[1])**2
        # viscous memory of the receiving vorticity, no slip: sine series, over a lag nu s = 0.001
        cf = (sn(Yq) * Wq[:, None]).T @ source(A, B, Yq) * np.exp(-1e-3 * ((np.pi / 2 * m)**2 + k2))
        pw.append([np.polyfit(np.log(yy), np.log(abs(f)), 1)[0] for f in (source(A, B, yy - 1), sn(yy - 1) @ cf)])
    return np.array(pw)
for lo, hi, why in ((1e-4, 1e-3, "as first run"), (1e-5, 1e-4, "ten times nearer the wall, added after the miss, to see its cause")):
    pw = powers(np.geomspace(lo, hi, 12))
    print(f"   heights {lo:g} to {hi:g} ({why}), powers before / after:", [f"{q[0]:.3f}/{q[1]:.3f}" for q in pw])
    say("C3 source of vorticity goes as y^2; with a memory on the receiving side as y^1", np.all(abs(pw - [2, 1]) < .05))

# ---- C4: the ceiling on friction
print()
Phi = sp.Symbol("Phi", positive=True); g = 2 * Phi - Phi**3 / 2
best = sp.solve(sp.diff(g, Phi), Phi)[0]; val = float(g.subs(Phi, best))
print(f"   best Phi^2 = {sp.nsimplify(best**2)}, U_b+ >= {val:.4f} - 2/Re_tau, that is C_f <= {2 / val**2:.2f} at high Re_tau")
def lowest(Re, m=40):
    """smallest eigenvalue of (nu loss + 2 <uv> phi') over loss, one wall, pieces joined at the edge of phi"""
    nu_, F = 1 / Re, float(best); d = 2 * nu_ / F; lo = np.inf
    # polynomials in the stretched height, y = d*(1+s)... : map [-1, 1] to y so that the layer is resolved
    Yq, Wq = G.leggauss(400); yq = np.concatenate([(Yq + 1) * d / 2, d + (Yq + 1) * (2 - d) / 2]); wq = np.concatenate([Wq * d / 2, Wq * (2 - d) / 2])
    b = 4 * d; sm = lambda q: 2 * np.log1p(q / b) / np.log1p(2 / b) - 1            # coordinate that crowds functions at the wall
    ds = 2 / np.log1p(2 / b) / (b + yq); dds = -ds / (b + yq); s = sm(yq)
    fun = []
    for q in (2, 1):
        rows = []
        for j in range(m):
            c0 = G.legmul(G.poly2leg([1, 0, -1] if q == 1 else [1, 0, -2, 0, 1]), np.eye(m)[j]); e = [G.legval(s, G.legder(c0, i) if i else c0) for i in range(3)]
            rows.append([e[0], e[1] * ds, e[2] * ds**2 + e[1] * dds])
        A = np.transpose(rows, (1, 2, 0)); fun.append(A / np.sqrt((A[2 if q == 2 else 1]**2 * wq[:, None]).sum(0)))
    B = (yq, wq, *fun); sh = lambda q: np.where(q < d, F / d, 0.)
    for kx in np.array([0, .1, .3, 1., 3.]) / d:
        for kz in np.array([.03, .1, .3, 1., 3.]) / d:
            D, M = forms(m, kx, kz, sh, B)
            sc = 1 / np.sqrt(np.diag(D).real); D, M = D * np.outer(sc, sc), M * np.outer(sc, sc)
            e, q = np.linalg.eigh(D); keep = e > 1e-11 * e[-1]; T = q[:, keep] / np.sqrt(e[keep])
            lo = min(lo, nu_ - 2 * np.linalg.eigvalsh(T.conj().T @ M @ T)[-1])
    return lo / nu_
q = {Re: (lowest(Re, 30), lowest(Re, 40)) for Re in (50, 100, 1000)}
print("   lowest value of [nu loss + 2<uv>phi'] over nu loss, two resolutions:", {k: (round(float(i), 4), round(float(j), 4)) for k, (i, j) in q.items()})
say("C4 bracket never negative; Phi^2 = 4/3 and 1.54 reproduced", min(min(i) for i in q.values()) >= 0 and abs(val - 1.54) < .005 and best**2 == sp.Rational(4, 3))
