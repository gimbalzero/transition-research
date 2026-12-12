"""D52 check script: algebra and exact limits of the I16 closure (no solver is run on any prediction case).
  1. E1: the identity l_m = sqrt(tau)/S = L_a eps/P for eps = tau^(3/2)/L_a, P = tau S (sympy);
  2. E2: the stress-energy link tau/k = a sqrt(P/eps) from the local-equilibrium uv budget with Rotta + IP
     (sympy), a^2 = (1 - C2)(vv/k)/C1;
  3. E3: the parallel-flow reduction S = (P/eps) sqrt(tau)/L_a and P/eps = (tau/(a k))^2 (sympy);
  4. E4: log-layer limit (P = eps, tau = tau_w, k = tau_w/a): l_m = L_a = kappa_a y, so kappa_a = kappa (sympy);
  5. E5: channel centre: with tau = tau_w (1 - eta), L_a = kappa_a h eta (1 - eta), k finite: S -> 0 like
     (1 - eta)^(3/2) (sympy limit);
  6. E6: Couette: tau constant, so the k equation is d/dy(nu_t/sigma_k dk/dy) = (tau^1.5/L_a)(1 - tau^2/(a k)^2):
     energy is imported (P < eps) exactly where k > tau/a (sympy sign check)."""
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
