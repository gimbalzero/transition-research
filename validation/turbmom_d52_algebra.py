"""D52 check script: algebra and exact limits of the I16 closure (no solver is run on any prediction case).
  1. E1: the identity l_m = sqrt(tau)/S = L_a eps/P for eps = tau^(3/2)/L_a, P = tau S (sympy);
  2. E2: the stress-energy link tau/k = a sqrt(P/eps) from the local-equilibrium uv budget with Rotta + IP
     (sympy), a^2 = (1 - C2)(vv/k)/C1;
  3. E3: the parallel-flow reduction S = (P/eps) sqrt(tau)/L_a and P/eps = (tau/(a k))^2 (sympy);
  4. E4: log-layer limit (P = eps, tau = tau_w, k = tau_w/a): l_m = L_a = kappa_a y, so kappa_a = kappa (sympy);
  5. E5: channel centre: with tau = tau_w (1 - eta), L_a = kappa_a h eta (1 - eta), k finite: S -> 0 like
     (1 - eta)^(3/2) (sympy limit);
  6. E6: Couette: tau constant, so the k equation is d/dy(nu_t/sigma_k dk/dy) = (tau^1.5/L_a)(1 - tau^2/(a k)^2):
     energy is imported (P < eps) exactly where k > tau/a (sympy sign check);
  7. revision 1 (the negative): with k = (tau/a) u, L_a = kappa y, s = ln y the Couette k equation is exactly
     d/ds(u^2 du/ds) = mu (1 - u^-2), mu = sigma_k a/kappa^2 (sympy); u = 1 is a saddle with exponent
     m = sqrt(2 mu); the centre/wall departure ratio (y_w+/Re_tau)^m for sigma_k in ledger #1's range;
  8. E5 corrected: nu_t = tau/S diverges like (1 - eta)^(-1/2) at the channel centre (sympy);
  9. the committed Couette budgets: P/eps in the core at Re_tau 500 (Lee & Moser 2018) and 1975 (Hoyas & Oberlack 2024),
     and the size bound on sigma_k that the centre departure implies.""" 
import sympy as sp

tau, S, La, k, a, C1, C2, vvk, eta, h, kap, y, tw, sig = sp.symbols("tau S L_a k a C1 C2 vvk eta h kappa_a y tau_w sigma_k", positive=True)
eps = tau ** sp.Rational(3, 2) / La; P = tau * S
print("1. E1: sqrt(tau)/S - L_a eps/P =", sp.simplify(sp.sqrt(tau) / S - La * eps / P))
# uv budget in local equilibrium: production of tau = vv S; Rotta slow -C1 (eps/k) tau; IP rapid -C2 (vv S)
vv = vvk * k
t_sol = sp.solve(sp.Eq(vv * S * (1 - C2) - C1 * (eps_ := sp.Symbol("e", positive=True)) / k * tau, 0), tau)[0]
# express with P/eps = tau S / e: tau^2 = A k^2 (P/eps)
A = (1 - C2) * vvk / C1
check = sp.simplify(t_sol**2 - A * k**2 * (t_sol * S / eps_))
print("2. E2: tau^2 - A k^2 (P/eps) on the equilibrium uv-budget solution =", check, "; a^2 = A =", A)
Pe = (tau / (a * k)) ** 2
S_par = sp.solve(sp.Eq(tau * S / eps, Pe), S)[0]
print("3. E3: S =", sp.simplify(S_par), "  [= (P/eps) sqrt(tau)/L_a:", sp.simplify(S_par - Pe * sp.sqrt(tau) / La) == 0, "]")
lm_log = sp.sqrt(tw) / S_par.subs({tau: tw, k: tw / a, La: kap * y})
print("4. E4: log layer (tau = tau_w, k = tau_w/a, L_a = kappa_a y): l_m =", sp.simplify(lm_log))
S_c = S_par.subs({tau: tw * (1 - eta), La: kap * h * eta * (1 - eta)})
print("5. E5: channel centre: S / (1 - eta)^(3/2) as eta -> 1:", sp.limit(S_c / (1 - eta) ** sp.Rational(3, 2), eta, 1),
      " (finite, so S -> 0)")
rhs = (tw ** sp.Rational(3, 2) / La) * (1 - tw**2 / (a * k) ** 2)
print("6. E6: sign of the Couette source (eps - P) at k = 1.2 tau/a:", sp.sign(rhs.subs(k, sp.Rational(6, 5) * tw / a).subs({La: 1, tw: 1, a: 1})),
      "; at k = 0.8 tau/a:", sp.sign(rhs.subs(k, sp.Rational(4, 5) * tw / a).subs({La: 1, tw: 1, a: 1})))
print("   numeric a from C1 = 1.8, C2 = 0.6, vv/k = 0.4 (textbook values):", float(sp.sqrt(A.subs({C1: 1.8, C2: 0.6, vvk: 0.4}))))

# ---------- 7 ----------
ss, sk, kap0, tw0 = sp.symbols("s sigma_k kappa tau_w", positive=True)
u = sp.Function("u")
yv = sp.exp(ss)
kk = tw0 / a * u(ss)
nut = a**2 * kk**2 * (kap0 * yv) / tw0 ** sp.Rational(3, 2)
dk_dy = sp.diff(kk, ss) / yv
flux = sp.diff(nut / sk * dk_dy, ss) / yv
source = tw0 ** sp.Rational(3, 2) / (kap0 * yv) * (1 - tw0**2 / (a * kk) ** 2)
mu = sk * a / kap0**2
lhs_auto = sp.diff(u(ss) ** 2 * sp.diff(u(ss), ss), ss)
resid = sp.simplify((flux - source) * yv * sk * a / (kap0 * tw0 ** sp.Rational(3, 2)) - (lhs_auto - mu * (1 - u(ss) ** -2)))
print("7. Couette k equation in s = ln y minus [d/ds(u^2 u_s) - mu (1 - u^-2)], mu = sigma_k a/kappa^2:", resid)
d_ = sp.Symbol("delta")
lin = sp.series((1 + d_) ** -2, d_, 0, 2).removeO()
print("   linearised source mu (1 - u^-2) at u = 1 + delta:", sp.expand(mu * (1 - lin)), " -> delta_ss = 2 mu delta, saddle, m = sqrt(2 mu)")
import math
for a_, sg in ((0.25, 0.65), (0.25, 1.0), (0.25, 2.8)):
    m_ = math.sqrt(2 * a_ * sg) / 0.41
    print(f"   a {a_}, sigma_k {sg}: m = {m_:.2f}; centre/wall departure ratio (y_w+/Re_tau)^m at Re_tau 500: "
          f"{(30 / 500) ** m_:.4f} (y_w+ 30) - {(50 / 500) ** m_:.4f} (y_w+ 50); at Re_tau 1975: {(30 / 1975) ** m_:.5f} - {(50 / 1975) ** m_:.5f}")

# ---------- 8 ----------
nut_c = (tau / S_par).subs({tau: tw * (1 - eta), La: kap * h * eta * (1 - eta)})
print("8. E5 corrected: nu_t (1 - eta)^(1/2) as eta -> 1:", sp.limit(nut_c * sp.sqrt(1 - eta), eta, 1), "(finite and nonzero, so nu_t diverges)")

# ---------- 9 ----------
import numpy as np
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / "data"
def rows(p):
    return np.array([[float(v) for v in l.split()] for l in open(p) if l.strip() and l.lstrip()[0] not in "%#*"
                     and all(c in "0123456789.+-eE " for c in l.strip())])
A_ = rows(ROOT / "couette_dns_lee_moser2018" / "LM_Couette_R0500_100PI_RSTE_k_prof.txt")
P5, E5_ = A_[:, 2], np.abs(A_[:, 7])
P2 = E2 = None
for c in ("uu", "vv", "ww"):
    B_ = rows(ROOT / "couette_budget_hoyas2024" / f"Cou2000.16pi6pi.{c}.txt")
    P2 = 0.5 * B_[:, 3] if P2 is None else P2 + 0.5 * B_[:, 3]
    E2 = 0.5 * np.abs(B_[:, 2]) if E2 is None else E2 + 0.5 * np.abs(B_[:, 2])
print("9. committed Couette budgets, P/eps:")
for q in (0.5, 0.8, 0.9, 0.95, 1.0):
    print(f"   y/h {q}: Re_tau 500 (Lee & Moser, 100 pi box) {np.interp(q, A_[:, 0], P5) / np.interp(q, A_[:, 0], E5_):.3f}; "
          f"Re_tau 1975 (Hoyas & Oberlack) {np.interp(q, B_[:, 0], P2) / np.interp(q, B_[:, 0], E2):.3f}")
# size bound: the centre departure the budgets require, delta_c = (P/eps)^(-1/2) - 1 (E3: P/eps = (tau/(a k))^2),
# reached from a wall-layer departure of at most order 1 (generous: in the channel P/eps ~ 1 at y+ 30-50) at y_w+ 30-50
for lab, ret, pe in (("Re_tau 500", 500.0, np.interp(1.0, A_[:, 0], P5) / np.interp(1.0, A_[:, 0], E5_)),
                     ("Re_tau 1975", 1975.0, np.interp(1.0, B_[:, 0], P2) / np.interp(1.0, B_[:, 0], E2))):
    dc = pe ** -0.5 - 1
    m1, m2 = math.log(dc) / math.log(30 / ret), math.log(dc) / math.log(50 / ret)
    print(f"   size bound, {lab}: centre P/eps {pe:.3f} -> delta_c {dc:.3f}; m needed (y_w+ 30-50) {m1:.2f}-{m2:.2f}; "
          f"sigma_k = (m kappa)^2/(2a) at a 0.25, kappa 0.41: {(m1 * 0.41) ** 2 / 0.5:.3f}-{(m2 * 0.41) ** 2 / 0.5:.3f}")
    # both walls: the centre-symmetric solution delta ~ cosh(m (s - s_c)) gives delta_c <= 2 delta_w (y_w/h)^m
    n1, n2 = math.log(dc / 2) / math.log(30 / ret), math.log(dc / 2) / math.log(50 / ret)
    print(f"   size bound, {lab}, both walls (delta_c <= 2 delta_w (y_w/h)^m, delta_w 1): m needed {n1:.2f}-{n2:.2f}; "
          f"sigma_k {(n1 * 0.41) ** 2 / 0.5:.3f}-{(n2 * 0.41) ** 2 / 0.5:.3f}")
