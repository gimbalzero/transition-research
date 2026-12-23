"""Algebra of reports/turbmom_ops/ideas/v2_p2_frame.md: first-order response of a transported energy k and scale variable z about the log
layer.  Paper only: no solver, no flow data.  Wall units, u_tau = nu = 1; a = sqrt(C_mu) = uv/k of the log layer.
  nu_t = C_mu k^2/eps,  (nu_t S = stress),  z ~ k^j eps^n,
  0 = P - eps + (nu_t/sig_k k')',  0 = (z/k)(C1 P - C2 eps) + (nu_t/sig_z z')'   and in a pipe the ring term -nu_t q'/(R - y).
k = (1 + th)/a, eps = (1 + e)/(kappa y); l/(kappa y) = sqrt(uv)/(kappa y S)."""
import math

import sympy as sp

y, K, a, sk, C1, C2, R = sp.symbols("y kappa a sigma_k C1 C2 R", positive=True)
n, j, m, T, E, h, s = sp.symbols("n j m Theta E h s")
D = C2 - C1


def linear(expr):
    return sp.simplify(sp.diff(expr, h).subs(h, 0))


def balances(th, e, stress=0, visc=0, ring=0, nn=1, jj=0):
    """the two equations to first order in h, times (kappa y) and (kappa y)^2 a-free factors; th, e, stress are O(h)."""
    k, eps = (1 + h * th) / a, (1 + h * e) / (K * y)
    nut = a**2 * k**2 / eps
    tau = 1 - h * stress
    S = tau / (nut + h * visc)
    P = S * (tau - h * visc * S)
    F = nut * sp.diff(k, y) / sk
    zk = k**jj * eps**nn
    # log-layer constraint for z = k^j eps^n: a (C2 - C1)/K^2 = nn^2/sigma_z
    sz = nn**2 * K**2 / (a * D)
    G = (nut / sz + h * visc) * sp.diff(zk, y)
    ke = P - eps + sp.diff(F + h * visc * sp.diff(k, y), y) - h * ring * F.subs(h, 0)
    ze = zk / k * (C1 * P - C2 * eps) + sp.diff(G, y) - h * ring * G.subs(h, 0)
    base = sp.simplify(ze.subs(h, 0))
    return linear(ke * K * y), linear(ze * (K * y) ** 2 / (a * (K * y) ** (-nn) * a ** (-jj))), base


print("log layer satisfies both equations at zeroth order:", balances(0, 0)[2] == 0)

print("\n1. free modes, z = eps")
ke, ze, _ = balances(T * y**m, E * y**m)
mk = [q for q in sp.solve(sp.simplify(ke / y**m / T), m)]
print("   energy mode exponents:", [sp.simplify(q) for q in mk])
ratio = sp.simplify(sp.solve(ze, E)[0] / T)
print("   e/theta in it:", sp.factor(ratio))
print("   pure eps mode (theta = 0) exponents:", sp.solve(sp.simplify(sp.expand(ze.subs(T, 0) / y**m / E)), m))

print("\n2. pipe ring term, equal stress: forced part linear in y/R")
for name, nn, jj in (("eps", 1, 0), ("omega = eps/k", 1, -1), ("length k^1.5/eps", -1, sp.Rational(3, 2)), ("k L = k^2.5/eps", -1, sp.Rational(5, 2)),
                     ("time k/eps", -1, 1), ("omega^2", 2, -2)):
    ke, ze, _ = balances(T * y, E * y, ring=1 / R, nn=nn, jj=jj)
    sol = sp.solve([ke, ze], [T, E], dict=True)[0]
    print(f"   z = {name:18s} theta = {sp.simplify(sol[T])}, l_pipe/l_channel - 1 = {sp.simplify((2 * sol[T] - sol[E]) * R)} y/R")
ke, ze, _ = balances(T * y, E * y, ring=1 / R, nn=n, jj=j)
sol = sp.solve([ke, ze], [T, E], dict=True)[0]
print("   general n:", sp.factor(sp.simplify((2 * sol[T] - sol[E]) * R)), "y/R")

print("\n3. falling stress 1 - y/h (channel; s = y/h), z = eps")
ke, ze, _ = balances(T * y, E * y, stress=s * y)
sol = sp.solve([ke, ze], [T, E], dict=True)[0]
fall = sp.simplify((2 * sol[T] - sol[E]) / s + sp.Rational(1, 2))
print("   theta =", sp.factor(sol[T] / s), "y/h;  l/(kappa y) - 1 =", sp.factor(fall), "y/h")

print("\n4. viscosity, z = eps: forced part 1/(kappa y) and its resonance")
B, L0 = sp.symbols("B L0")
ke, ze, _ = balances(T / y, (E + B * sp.log(y)) / y, visc=1)
solT = sp.solve(ke, T)[0]
solB = sp.solve(sp.simplify(sp.expand(ze.subs(T, solT) * y)), B)[0]
print("   theta =", sp.factor(solT * K), "/(kappa y);  e has", sp.factor(solB * K), "ln(y)/(kappa y)")

for c1 in (1.44, 1.53):
    num = {K: 0.41, a: 0.3, sk: 1.0, C1: c1, C2: 1.83}
    mv = -math.sqrt(2 * 0.3) / 0.41
    r = float(ratio.subs(m, mv).subs(num))
    tv, bv = float((solT * K).subs(num)), float((solB * K).subs(num))
    print(f"\n5. numbers with C1 {c1} ({'published' if c1 == 1.44 else 'the frame of the page'}); kappa 0.41, a 0.3, sig_k 1, C2 1.83, not fitted")
    print(f"   energy mode y^({mv:.2f}), e/theta {r:.2f}, so l excess = {2 - r:.2f} theta")
    print(f"   stress slope: l/(kappa y) - 1 = {float(fall.subs(num)):.2f} y/h (forced part only)")
    print(f"   viscous part of theta {tv:.2f}/(kappa y), of e {bv:.2f} ln(y/y0)/(kappa y)")
    kp = 5.0
    free = (0.3 * kp - 1 - tv / (0.41 * 15)) * 15 ** (-mv)
    for y0 in (5, 15):
        out = [100 * ((2 - r) * free * q**mv + (2 * tv + 0.5 - bv * math.log(q / y0)) / (0.41 * q)) for q in (60, 80, 100)]
        print(f"   k+ {kp:.0f} at y+ 15 (from memory), y0 {y0}: l/(kappa y) - 1 at y+ 60, 80, 100: " + ", ".join(f"{v:+.1f}%" for v in out))
print("\nSo the sign of condition 15 is open on paper: it changes with C1.")
