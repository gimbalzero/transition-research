"""Checks P1 to P5 (growth part) of the program behind 'does it stay alive' (reports/turbmom_ops/pieces/wall/alive_test.md; marks fixed there first).  Screen-grade."""
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import expm
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "validation")]
from turbmom.v2_alive import Box, Kept, Noise, Off, chain, dag, exact_chain, net, proj, step
from turbmom_v2_lra_box import J

def say(t, ok): print(f"{t:92s} {'holds' if ok else 'FAILS'}")
rng = np.random.default_rng(5)
def random_state(b, k):
    a = rng.normal(size=(b.W, 3, 3)) + 1j * rng.normal(size=(b.W, 3, 3))
    R = proj(k) @ a @ dag(a) @ proj(k)
    return R + R[b.mirror].conj()

k, tri, m = net(2.0)
b = Box(k, tri, 0.02)
R = random_state(b, k) * 1e-3
print(f"net |k| <= 2: {b.W} waves, {len(tri)} triads")
for name, f in (("seventh", Noise(np.r_[0, np.geomspace(.1, 60, 20)])), ("eighth", Kept(8))):
    f.begin(b, .1)
    if name == "eighth":
        for _ in range(3): f.advance(R, k, k, .1)
    N = f.exchange(R, k)
    e = np.trace(N, axis1=1, axis2=2).real
    print(f"   {name}: sum of energy received over sum of its size {abs(e.sum()) / abs(e).sum():.1e}")
    say(f"P1 energy of the exchange is zero, {name}", abs(e.sum()) < 1e-12 * abs(e).sum())

# P2: one wave in shear.  Exact without viscosity: u_y k^2 is constant; k_x = 0: u falls as S t v
kk = np.array([[.5, 1, 1], [0, 1, 1.]]); kk = np.r_[kk, -kk]
b2 = Box(kk, np.zeros((0, 3), int), 0.0, 1.0); off = Off(); off.begin(b2, .1)
u0 = np.array([[1, -1.5, 1.], [0, 1, -1]]); u0 = np.r_[u0, u0]
Q = np.einsum("wi,wj->wij", u0, u0).astype(complex)
for i in range(40): Q, _ = step(b2, off, Q, i * .1, .1)
k1 = b2.at(4.0)
vv = (u0[0, 1] * (kk[0] @ kk[0]) / (k1[0] @ k1[0]))**2
print(f"   S t = 4: <vv> {Q[0,1,1].real:.6f} exact {vv:.6f};  k_x = 0: <uu> {Q[1,0,0].real:.4f} exact 16")
say("P2 shear motion of single waves, 1e-3", abs(Q[0, 1, 1].real / vv - 1) < 1e-3 and abs(Q[1, 0, 0].real / 16 - 1) < 1e-3)

# P3: energy gained by waves from a streak, short time, against the exact linear equation averaged over phases
def streak_box(kx, ky, g, nu):
    k, tri, w = chain(kx, ky, g)
    b = Box(k, tri, nu)
    Rs = np.zeros((b.W, 3, 3), complex); Rs[:2, 0, 0] = .25
    return b, k, w, Rs
good = []
for c in ((.4, 0, 0), (.8, .5, .5)):
    b, k, w, Rs = streak_box(*c, 0.0)
    R0 = random_state(b, k); R0[:2] = 0
    M, n = exact_chain(*c, 0.0), 9
    D = np.zeros((3 * n, 3 * n), complex)
    for i in range(n): D[3*i:3*i+3, 3*i:3*i+3] = R0[2 + i]
    H = M + M.conj().T
    second = np.trace(H @ M @ D + D @ M.conj().T @ H).real                    # second time derivative of sum |u|^2, phases random
    f = Kept(4); f.begin(b, .002); R = Rs + 1e-9 * R0
    e = [];
    for i in range(6):
        R, _ = step(b, f, R, 0, .002); R[:2] = Rs[:2]; e.append(np.trace(R[2:11], axis1=1, axis2=2).real.sum() * 1e9)
    got8 = 2 * (e[2] - np.trace(D).real) / .006**2
    f = Noise([0, 1e-6]); f.begin(b, 0)
    got7 = np.trace(f.density(Rs + 1e-9 * R0, k)[0][2:11], axis1=1, axis2=2).real.sum() * 1e9
    print(f"   waves {c}: exact {second:.5f}, eighth {got8:.5f}, seventh per unit of lag at lag zero {got7:.5f}")
    good += [abs(got8 / second - 1) < .02, abs(got7 / second - 1) < .02]
say("P3 energy gained from the streak at short time, 2%", all(good))

# P4: fading in round turbulence: stirrers on shells of random directions against k p J(p/k) E(p)
ok = []
for r in (.3, 1.7):
    n = 6000; d = rng.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
    p = r * d; kv = np.array([0, 0, 1.0])
    S = proj(p) / n                                                          # <a.a> = 2 E, E = 1 in all
    q2 = ((p + kv)**2).sum(1)
    fake = Box.__new__(Box); allk = np.r_[kv[None], p]; fake.iq2 = np.zeros((n + 1, n + 1)); fake.iq2[0, 1:] = 1 / q2
    F = fake.fading(allk, np.r_[np.zeros((1, 3, 3)), S].astype(complex))[0]
    got, want = (F[0, 0] + F[1, 1]) / 2, r * J(np.array([r]))[0]
    print(f"   stirrer size ratio {r}: {got:.4f} against {want:.4f}"); ok.append(abs(got / want - 1) < .02)
say("P4 fading rate against the sixth form's, 2%", all(ok))

# net put back: the stored correlations land on the right triads
k, tri, m = net(2.5)
lab = {tuple(np.round(x, 9)): i for i, x in enumerate(k)}
z = rng.normal(size=(len(k), 3)); z = z + z[[lab[tuple(np.round(-x, 9))] for x in k]]
val = lambda t, zz: np.einsum("ta,tb,tc->tabc", zz[t[:, 0]], zz[t[:, 1]], zz[t[:, 2]])
f = Kept(1); f.T = val(tri, z)[None].astype(complex); f.remap(m)
znew = np.where(m["wave"][:, None] >= 0, z[m["wave"]], 0)
say("   putting the net back moves every correlation to its own triad", np.allclose(f.T[0][m["ok"]], val(tri, znew)[m["ok"]]) and np.all(f.T[0][~m["ok"]] == 0))
