# Notes: derivations behind page.md
**lam.** Perturb (5) at held pressure: (nu+K) dS + t = 0, so dS = -(nu+K)^-1 t and dU_b = int(1-y)dS = -int lam t with (nu+K^T)lam = 1-y.
**Far field.** Without nu and sizes, T(cS) = c^2 T gives int K(y,y') S(y') dy' = 2T(y); with T = 1, S = 1/(kappa y'): K = 2 kappa k(ln y/y'), int k(s) ds = 1. Then int K(y,y') dy/(2 kappa y) = int k(ln y/y') dy/y = 1.
**Scaling with a2.** Exchange times a (in u): u = v/a turns swirl equation into the original; T_a[S] = T_1[S]/a2. U_b(G, nu_mean, nu_swirl, a2): time units give U_b = sqrt(G) f(nu/sqrt G), so dlnU_b/dlnG = (1+n)/2 = int lam (1-y) / U_b. A factor on the exchange: t = -a2-derivative = -T, so dlnU_b/dln a2 = int lam T / U_b = int lam (1-y - nu S)/U_b = (1+n)(1-w)/2.
**Constant B.** With U_b+ = ln Re/kappa + B: dB/dln a2 = B/2 + 1/(2 kappa) - c_w.
**Brakes, kicks, stirring.** C' = al C maps (al, be, Q) to (1, be/al, al Q); hence T(al,be,Q) = T(1,be/al,al Q)/al, so E_al + E_be - E_Q = -1.
**Adjoint.** <Th_C,dC> with dC ∋ G Sig_x C + h.c. + G Phi_x G^H: tr(Th_C G Sig_x C) = tr(C Th_C G Sig_x); <Th_G, G Sig_x G> = tr(G Th_G G Sig_x). Hence B, P.
**Loop count.** Lowest vertex term of Sig: two inner waves (N^2 per wave, N^3 in all), two inner ages per age (M^3 in all), four three-legged corners joined by five lines; contracting one corner at a time costs d^5. Same order for D.
**Toys** (made-up numbers only): toy1.py (far-field lam; factor on exchange), toy2.py (one trio, whole memory), toy3.py (finite domain, non-local K), each with its .txt. earlier/ is a first start (direct against adjoint, random non-local stress: lam min -21).
