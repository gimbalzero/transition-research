# Independent check of Q2 (factor of two) and the LOOPD1 numbers (subagent report, stored verbatim)

Subagent: general-purpose, model opus, effort medium, launched by the line D session on 2026-12-13 (resumed session).
Prompt: check the derivation in `Q2_factor_of_two.md` step by step before reading the scripts, recompute `Ihat`, `I`
at `K_o = 1.72` and `K_o(c)` with independent code and two resolutions, rerun `fpD1_lra_factor.py`, report overclaims.
Its scratch code stayed in the session scratchpad (not committed). Report follows verbatim.

---

INDEPENDENT CHECK OF Q2_factor_of_two.md AND LOOPD1 (line D, screen-grade). Checker, 2026-12-13.
I read the derivation before the scripts and did every step on paper. My own code is in
/tmp/claude-0/s/221915713870/scratchpad/checkD1/ (chk.py, flux.py). It shares no functions with fpD1. Nothing was written to the repo.

STEP-BY-STEP
(1-3) Lagrangian correlation, the second time derivative at t=s, and the pressure: AGREE.
  - At t=s, -grad(dp/dt) is a gradient in the label x, so P_x removes it. The first derivative vanishes for the same reason.
  - No stationarity shortcut applies: the label time s breaks time-translation symmetry, so taking the second derivative directly is the right route.
  - My Fourier sign check: (d_m d_i p)^(p) = +p_m p_i (p_a p_c/p^2)(u_a u_c)^. After pairing (m,a), u_m(q) k_m gives k.Q(q).k (since q_m Q_ma(q) = 0, p_a can be replaced by k_a). This reproduces the step-4 integrand -[k.Q(q).k] P_ib(k) p_b p_c/p^2 Q_cj(k) exactly.
(4a) Gaussian pairing count: AGREE.
  - Of the three pairings, (m,j)(a,c) contains <u_a u_c> at a single point. That is a constant, so its gradient is zero.
  - The pairings (m,a)(c,j) and (m,c)(a,j) are equal because u_a u_c is symmetric. The factor is 2.
(4b/5) Requiring the lowest-order response equation to match the Gaussian short-time curvature: AGREE, as a standard property of lowest-order renormalised expansions (the same holds for DIA).
  - The second derivative of dQ/dt = -eta Q at t=s is -eta'(s) Q, which is c times the kernel. So c=2.
  - Checked against secondary sources only (the subagent's reading of Matsumoto et al. arXiv:2204.13435, which quotes Kaneda et al. 1999):
    - My short-time coefficient is g = 1 - 0.26420 (cK) xi^2. With c=2 that is 0.528 K; the quoted LRA value is 0.530 K.
  - Possible conventions that would make the printed c=1 correct:
    - Fourier normalisations ((2pi)^3 factors) would change the result by far more than 2, so they do not explain it.
    - A symmetric triad factor 1/2 cannot be the explanation, because the response kernel is not symmetrised in p,q.
    - The time integral runs over s to t, not over a symmetric interval, so that is not it either.
    - The only convention that could absorb the 2 is a Q_ij normalisation different from <u_i u_j> = ∫ d^3k Q_ij. Example: Q_ij = Q P_ij/2, which Gotoh & Kaneda 2023 use, combined with an equation written in the scalar Q.
  - CANNOT CHECK whether YIK 2003 uses such a convention. Attempts to download the open copies (MDPI, Tsukuba) were blocked in this session. I have not seen YIK's printed page or GK2023.
  - Two printed sources from the same group (YIK 2003 eq. 23, and GK1988 eq. 14 as read by the subagent) both correspond to c=1. That pattern fits either a copied slip or a convention not identified.
  - The convention-free facts (K_o, the g-curve, the GK2023 kernel expressed in E) all show that the equations Kaneda actually solved have c=2 in the E = 4pi k^2 Q convention. On the physics and the numbers, AGREE. On the claim "the printed YIK equation is short", CANNOT CHECK.
(6) Reduction: AGREE, rederived by hand. With the 1/2 trace, the angular factor is (1/2) q^2 (1-mu^2) times k^2 (1-mu^2).
  - eta = c pi ∫dq q^4 Q A(x) ∫g. The time integral gives eps^(-1/3) k^(-2/3) x^(-2/3) I(xi x^(2/3)), which yields h(xi) = c(K/4) ∫ x^(-1/3) A I dx.
  - Kernel check: J_3 = (c/4) x A follows from my reduction. The GK2023 kernel itself is only as quoted in fpD1b and by the subagent; I did not see it.
(c) Scaling and the K_o relation: AGREE.
  - g(xi) = ghat(lam xi) requires lam^2 = cK. Hence I = Ihat/(cK)^(1/2).
  - The transfer scales as K^2/lam. The constant-flux condition gives K^(3/2) = c^(1/2)/Fhat, so K_o(c) = c^(1/3) Fhat^(-2/3).
  - Two assumptions sit underneath, both stated in Q2:
    - The single-time transfer is the classical DIA/EDQNM form with theta = ∫ g g g.
    - The published 1.72 was computed from equations with that transfer.

INDEPENDENT NUMBERS (my own formulation)
- Method: h(xi) = (3/8) ∫ g(z) B(z/xi) dz with B(s) = ∫_s^inf A(y^1.5) dy, A from adaptive quadrature, uniform z grid, Picard iteration.
- The flux uses Lesieur's T form and the log-weight flux formula. I re-derived the formula from the conservation split plus scale invariance, then integrated it in different coordinates and panels from fpD1.
- Ihat = 2.202216 (nz=3001, zmax=40) and 2.202267 (nz=6001, zmax=60). fpD1 has 2.2023. Agrees within 3e-5.
- I at K_o=1.72, c=2: 1.18736 and 1.18738 (fpD1 has 1.1874). With c=1 it would be 1.6792 (matches LOOP9's 1.679).
- g at xi = 0.52 to 3.02 (c=2, K=1.72): 0.815 0.511 0.274 0.133 0.060 0.026. Identical to fpD1.
- Fhat = 0.625660 (g table nz=3001) and 0.625694 (nz=6001). Quadrature n=24 and n=40 agree to 6 digits. fpD1 has 0.62572. Difference 5e-5.
- K_o(c=2) = 1.7223 and K_o(c=1) = 1.3670 at both resolutions. Agrees with fpD1's 1.722 and 1.367.
- Detailed conservation of my S: 3e-16.
- EDQNM benchmark: flux number 0.190363, K = 2.7456 lam^(2/3), the same as fpD1.
  - The value 2.76 is from memory in both cases. As a further memory check, a1 = 0.36 then gives K about 1.39, close to Lesieur's quoted 1.4.
- fpD1_lra_factor.py rerun (13 s, python -I): output byte-identical to the committed .log.

FINDINGS / OVERCLAIMS
1. "Long-time decay rate g -> exp(-2.07 xi)" (Q2 Answer, fpD1 chat = 1.1182) is not the long-time limit.
   - fpD1 returns h at xi_hat = 30, and its "refined" check keeps xi_max = 30, so the refinement does not test this.
   - The true asymptote is h_inf = (3/8) Ihat B(0) = 1.1636. Measured: h(40) = 1.1295, h(60) = 1.1409. The approach is O(1/xi), since B(0) - B(s) ~ (16/15) s.
   - So for c=2, K=1.72 the asymptotic rate is 2.158, not 2.07, and g is not a pure exponential (it carries a power-law prefactor).
   - This is a minor numerical misstatement. It does not touch I or K_o.
2. The headline is stronger than the evidence. Q2 states in bold, unhedged, that "the printed equation is short". The Limits section itself concedes that a convention may carry the factor and that Kaneda 1981 was not read.
   - The evidence shows the physics and the numbers need c=2 in the E = 4pi k^2 Q convention. It does not show which of the following is true:
     - YIK 2003 is misprinted, or
     - YIK 2003 uses a Q normalisation that Q2 did not identify (GK2023's own convention, Q_ij = P_ij Q/2, shows the group uses such conventions).
   - The conventions attributed to YIK ("<u_i u_j> = ∫ d^3k Q_ij, E = 4pi k^2 Q") are not quoted with equation numbers. They are the load-bearing premise of the "printed equation is short" claim.
3. "Three independent confirmations" overstates the case.
   - Confirmation 3 (the figure) is not blind, as Q2 says, and it tests only the product cK, as K_o does.
   - Confirmation 2 is a reading of GK2023 that I could not verify.
   - Confirmation 1 rests on a transfer form written from memory, validated by conservation and a remembered EDQNM constant.
   - Fairer wording: one blind numerical test plus two supporting consistencies.
4. Unexplained 0.5% gap: GK2023 report K_3 = 1.73 against 1.722 here, said to be "from the same equations". Small, but unexplained.
5. Timeline: the freeze (6c345f9, 10:08:48) precedes the run commit (862bb24, 10:11:03) and is unchanged since. Two problems with this:
   - With a 135-s gap, "written and pushed before fpD1_lra_factor.py exists" is very unlikely to be literally true: the 180-line script was almost certainly drafted in parallel. Git cannot confirm the freeze statement.
   - The pass criterion itself was fixed in the freeze and is convention-free, so the risk to the verdict is low.

VERDICT: AGREE with the derivation (steps 1-6, the pairing count of 2, and the K_o and I scalings) and with the LOOPD1 numbers.
- Independently reproduced to 5e-5 relative or better at two resolutions: K_o(2) = 1.722, K_o(1) = 1.367, Ihat = 2.2022, I(K_o=1.72) = 1.187.
- Corrections needed in Q2:
  - The "long-time decay rate 2.07" is a finite-xi value; the asymptote is 2.16.
  - "The YIK printed equation is short" should be hedged to "is short in the convention <u_i u_j> = ∫ Q_ij d^3k" until YIK's definitions (or Kaneda 1981) are quoted.
  - "Three independent confirmations" should be softened.
- No error found that changes c = 2, K_o = 1.72 or I = 1.187.
