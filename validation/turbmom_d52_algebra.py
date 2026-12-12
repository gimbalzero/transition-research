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
     m = sqrt(2 mu) (linear only); the exact first integral; the one-wall departure ratio (y_w+/Re_tau)^m for sigma_k in ledger #1's range;
  8. E5 corrected: nu_t = tau/S diverges like (1 - eta)^(-1/2) at the channel centre (sympy);
  9. the committed Couette budgets: P/eps in the core at Re_tau 500 (Lee & Moser 2018) and 1975 (Hoyas & Oberlack 2024),
     and the sigma_k needed for a wall-layer departure delta_w (linear, one-wall and two-wall nonlinear; not bounds);
  10. monotonicity: in a symmetric core the departure never grows toward the centre (exact); P/eps-implied delta(y) profiles;
  11. the assumptions read one at a time on the DNS: measured k+ and u = a k/tau_w (lemma shape), the link A3 as
      (tau/k)/sqrt(P/eps), and A1 as eps kappa y+ (both constant if the assumption holds).""" 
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
# exact first integral: p = u^2 u_s, p dp/du = mu (u^2 - 1); the one-wall separatrix (p = 0 at u = 1)
uu_ = sp.Symbol("u", positive=True)
pp = -sp.sqrt(2 * mu / 3) * (uu_ - 1) * sp.sqrt(uu_ + 2)
print("   first integral: p dp/du - mu (u^2 - 1) for p = -sqrt(2 mu/3)(u - 1) sqrt(u + 2):",
      sp.simplify(pp * sp.diff(pp, uu_) - mu * (uu_**2 - 1)))
print("   nonlinear/linear integrand ratio sqrt(3) u^2/sqrt(u + 2) - 1 >= 0 for u >= 1: value at u = 1:",
      sp.simplify(sp.sqrt(3) * 1 / sp.sqrt(3) - 1), "; derivative positive:", sp.simplify(sp.diff(sp.sqrt(3) * uu_**2 / sp.sqrt(uu_ + 2), uu_)).subs(uu_, 1) > 0)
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
from scipy.integrate import quad
from scipy.optimize import brentq
ROOT = Path(__file__).resolve().parents[1] / "data"
def rows(p):
    return np.array([[float(v) for v in l.split()] for l in open(p) if l.strip() and l.lstrip()[0] not in "%#*"
                     and all(c in "0123456789.+-eE " for c in l.strip())])
pe = {}
for box in ("100PI", "020PI"):
    A_ = rows(ROOT / "couette_dns_lee_moser2018" / f"LM_Couette_R0500_{box}_RSTE_k_prof.txt")
    pe["LM " + box] = (A_[:, 0], A_[:, 2] / np.abs(A_[:, 7]))
P2 = E2 = None
for c in ("uu", "vv", "ww"):
    B_ = rows(ROOT / "couette_budget_hoyas2024" / f"Cou2000.16pi6pi.{c}.txt")
    P2 = 0.5 * B_[:, 3] if P2 is None else P2 + 0.5 * B_[:, 3]
    E2 = 0.5 * np.abs(B_[:, 2]) if E2 is None else E2 + 0.5 * np.abs(B_[:, 2])
yb = B_[:, 0]
half = yb <= 1.0 + 1e-9
pe["HO budget P"] = (yb[half], P2[half] / E2[half])
M_ = rows(ROOT / "couette_dns" / "Cou2000.16pi.avg.txt")          # y/h, y+, U+, u', v', w', uv+, dU/dy+
Pm = -M_[:, 6] * M_[:, 7]
pe["HO mean-file P"] = (yb[half], np.interp(yb[half], M_[:, 0], Pm) / E2[half])
print("9. committed Couette budgets, P/eps (budget eps; production from the budget, or for HO also -uv dU/dy from the mean file):")
for q in (0.5, 0.8, 0.9, 0.95, 1.0):
    print(f"   y/h {q}: " + "; ".join(f"{k_} {np.interp(q, *v):.3f}" for k_, v in pe.items()))
# size: centre departure delta_c = (P/eps)^(-1/2) - 1 (E3), reached from a wall-layer departure delta_w at y_w+
F = lambda x: x**3 / 3 - x
def mu_one_wall(dc, dw, L):          # separatrix u^2 u_s = -sqrt(2 mu/3)(u - 1) sqrt(u + 2), from 1 + dw to 1 + dc over L = ln(Re_tau/y_w+)
    I = quad(lambda x: x * x / ((x - 1) * np.sqrt(x + 2)), 1 + dc, 1 + dw)[0]
    return 1.5 * (I / L) ** 2
def mu_two_wall(dc, dw, L):          # symmetric solution, u_s = 0 at the centre u_c: p^2 = 2 mu (F(u) - F(u_c)); distance wall edge -> centre = L
    uc = 1 + dc
    # substitution u = uc + t^2 removes the inverse-square-root endpoint singularity
    I = quad(lambda t: 2 * t * (uc + t * t) ** 2 / np.sqrt(max(F(uc + t * t) - F(uc), 1e-300)), 0, np.sqrt(dw - dc))[0]
    return 0.5 * (I / L) ** 2
def mu_linear(dc, dw, L):
    return 0.5 * (np.log(dw / dc) / L) ** 2
# check of the two-wall quadrature against a shooting solution of the full ODE (one case)
from scipy.integrate import solve_ivp
def shoot(mu_, dc, L):
    f = lambda s_, z: [z[1] / z[0] ** 2, mu_ * (1 - z[0] ** -2)]   # z = (u, p), p = u^2 u_s
    return solve_ivp(f, [0, L], [1 + dc, 0.0], rtol=1e-10, atol=1e-12).y[0, -1] - 1
mu_t = mu_two_wall(0.259, 1.0, math.log(500 / 40))
print(f"   two-wall quadrature check: shooting from the centre with mu {mu_t:.4f} over ln(500/40) gives delta_w = {shoot(mu_t, 0.259, math.log(500 / 40)):.4f} (target 1)")
print("   sigma_k needed = mu kappa^2/a (kappa 0.41; what is fixed is a sigma_k = mu kappa^2; a 0.25 shown, a 0.298 scales by 0.84):")
cases = (("Re_tau 500, LM 100pi", 500.0, np.interp(1.0, *pe["LM 100PI"])), ("Re_tau 500, LM 20pi", 500.0, np.interp(1.0, *pe["LM 020PI"])),
         ("Re_tau 1975, HO budget P", 1975.0, np.interp(1.0, *pe["HO budget P"])), ("Re_tau 1975, HO mean-file P", 1975.0, np.interp(1.0, *pe["HO mean-file P"])))
for lab, ret, pe_c in cases:
    dc = pe_c ** -0.5 - 1
    for dw in (0.5, 1.0, 2.0):
        if dw <= dc:
            print(f"   {lab}: centre P/eps {pe_c:.3f}, delta_c {dc:.3f}, delta_w {dw}: delta_w <= delta_c, no solution"); continue
        out = []
        for name, fn in (("linear", mu_linear), ("one wall", mu_one_wall), ("two walls", mu_two_wall)):
            v = [fn(dc, dw, math.log(ret / yw)) * 0.41**2 / 0.25 for yw in (30, 50)]
            out.append(f"{name} {min(v):.3f}-{max(v):.3f}")
        print(f"   {lab}: centre P/eps {pe_c:.3f}, delta_c {dc:.3f}, delta_w {dw}, y_w+ 30-50: " + "; ".join(out))

# ---------- 10 ----------
# Monotonicity (exact, nonlinear): any core solution with u_s = 0 at the centre u_c > 1 satisfies
# p^2 = 2 mu (F(u) - F(u_c)), F = u^3/3 - u, F' = u^2 - 1 > 0 for u > 1, hence F(u) >= F(u_c) forces u >= u_c on the
# whole core: the departure never grows toward the centre, delta(y) >= delta_c for y_w <= y <= h, for every sigma_k > 0.
print("10. F'(u) for F = u^3/3 - u:", sp.diff(uu_**3 / 3 - uu_, uu_), "(> 0 for u > 1, so delta(y) >= delta_c across the core)")
print("    first integral of the symmetric core solution: d/ds[(u^2 u_s)^2/2 - mu F(u)] along solutions =",
      sp.simplify(sp.diff((u(ss) ** 2 * sp.diff(u(ss), ss)) ** 2 / 2 - mu * (u(ss) ** 3 / 3 - u(ss)), ss)
                  .subs(sp.Derivative(u(ss), (ss, 2)), sp.solve(sp.Eq(lhs_auto, mu * (1 - u(ss) ** -2)), sp.Derivative(u(ss), (ss, 2)))[0])))
print("    measured departure delta = (P/eps)^(-1/2) - 1 (E3 read on the DNS), from the wall layer to the centre:")
yp_list = (30, 50, 100)
yh_list = (0.2, 0.3, 0.5, 0.8, 1.0)
for lab, key, ret in (("LM 100pi, Re_tau 500", "LM 100PI", 500.0), ("LM 20pi, Re_tau 500", "LM 020PI", 500.0),
                      ("HO mean-file P, Re_tau 1975", "HO mean-file P", 1975.0), ("HO budget P, Re_tau 1975", "HO budget P", 1975.0)):
    yh, r = pe[key]
    d = lambda q: np.interp(q, yh, r) ** -0.5 - 1
    print(f"    {lab}: " + "; ".join(f"y+ {p_}: {d(p_ / ret):+.3f}" for p_ in yp_list) + "; "
          + "; ".join(f"y/h {q}: {d(q):+.3f}" for q in yh_list))

# ---------- 11 ----------
print("11. assumptions one at a time on the DNS (k+ measured; link A3: (tau/k)/sqrt(P/eps), constant = a if A3 holds;"
      " A1 with L_a = kappa y, tau = tau_w: eps kappa y+, = 1 if A1 holds):")
V_ = rows(ROOT / "couette_dns_lee_moser2018" / "LM_Couette_R0500_100PI_vel_fluc_prof.txt")   # y/delta, y+, uu, vv, ww, uv, uw, vw, k
A_ = rows(ROOT / "couette_dns_lee_moser2018" / "LM_Couette_R0500_100PI_RSTE_k_prof.txt")
for q in (0.2, 0.3, 0.5, 0.8, 0.9, 1.0):
    kq, tq = np.interp(q, V_[:, 0], V_[:, 8]), -np.interp(q, V_[:, 0], V_[:, 5])
    peq = np.interp(q, A_[:, 0], A_[:, 2] / np.abs(A_[:, 7])); eq = np.interp(q, A_[:, 0], np.abs(A_[:, 7])); ypq = np.interp(q, A_[:, 0], A_[:, 1])
    kh = np.interp(q, M_[:, 0], 0.5 * (M_[:, 3] ** 2 + M_[:, 4] ** 2 + M_[:, 5] ** 2)); th = -np.interp(q, M_[:, 0], M_[:, 6])
    pe_h = np.interp(q, *pe["HO mean-file P"]); eh = np.interp(q, yb, E2); yph = q * np.interp(q, M_[:, 0], M_[:, 1]) / q
    print(f"    y/h {q}: LM 100pi k+ {kq:.2f}, tau/k {tq / kq:.3f}, A3 {tq / kq / np.sqrt(peq):.3f}, A1 {eq * 0.41 * ypq:.2f} | "
          f"HO mean-file k+ {kh:.2f}, tau/k {th / kh:.3f}, A3 {th / kh / np.sqrt(pe_h):.3f}, A1 {eh * 0.41 * yph:.2f}")
