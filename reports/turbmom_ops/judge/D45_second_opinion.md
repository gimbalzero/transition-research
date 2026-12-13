JUDGE REPORT  mode=DERIVATION  item=D45  commit=b0c43c6fbed90f8cd48f57a17fc86926f22b6b12

VERDICT: SOUND WITH LIMITS

D45 is the wildcard class C wake/jet comparison at this revision. The strict interval and scorecard exclusion stand.

FINDINGS (reports/turbmom_derivations.md)

1. Lines 4086–4089. Strict inequality for each member does not establish that the infimum over C exceeds 1/4. Neither a uniform gap nor the heuristic lower estimate follows from the argument. This does not affect the exclusion, which uses the opposite endpoint.
2. Line 4056. A non-Lipschitz shape need not violate H2. Take T=Np with N=1+√(ξ²+q−1/2). At ξ=0 this is not Lipschitz in q. Yet the composite inverse cξq/N is identically zero there, and at positive ξ its absolute q derivative is bounded by c(ξ+1/2) since ξ/√(ξ²+q−1/2)≤1. This continuous positive shape is covered by H2. The formal class definition governs.
3. Lines 4016–4018. Frame invariance excludes dependence on absolute free-stream velocity. It does not by itself exclude a velocity relative to a moving source or select the arguments of T. The proof uses the explicit common magnitude rule H1 and the local variables of §4.
4. Sections 2–5. With j=0,1 and I=∫₀^ξ tʲf(t)dt, continuity and U_s proportional to width raised to −(j+1)/2 give (ξʲg)′=S(j+1)(If)′/2 in the jets. The wake deficit balance gives g′=S(ξf)′. Axis flux vanishes. These agree with sigma.py:1154–1162 without added normal stress. Positive spreading follows from the normalized drop and down-gradient transport. Thus the jet coefficient relative to ξf is strictly between S/4 and S/2 off axis. For S_w≥S/2 a negative component of d=f_jet−f_w would have (exp(−Lξ)d)′>0 from its zero left endpoint by H2 at fixed S_w. Hence d≥0, inconsistent with d(1)=0 and d′(1)>0. Applying the same argument to −d excludes S_w≤S/4. No uniqueness of a jet solution is needed. At the axis strict separation of derivatives is unnecessary.
5. Sections 6–9. The fractions come from geometry and half width. There are no calibrated constants. For constant N the normalized Gaussian, sech² and inverse squared quadratic give S/N of 2 ln 2, 4 asinh²(1) and 8(√2−1). The seen bands (scorecard.py:102–113, R55 history 98f7ea5, prior sketch 14ae57c) imply ratios at least 6/11 and 10/17, each above 1/2. Changing the bands can undo this application without falsifying the theorem. No blind prediction or standard-model discrimination. A tolerance difference is not a certified numerical error bound.

6. Ran python3 tools/verify_logs.py --jobs 2 on the D45, D48 and D51 scripts at dc83066 (same tree as b0c43c6). D45 matched its log. All 60 random examples stayed inside both bounds at the reported tolerances, with maximum ratio change 1.08e−5. These samples cannot prove the theorem. D51 matched separately in this batch. I stopped the independent D48 process after about two minutes given the prior 610-second interruption at 5952494. No D48 replay success is claimed.

WHAT THE RESULT MAY CLAIM: In the stated high-Re similarity equations with the small-deficit plane wake, any existing normalized class C pair fails the joint bands, independent of constants.

WHAT IT MAY NOT CLAIM: A uniform improvement of the lower bound, an exhaustive classification of all local rules, or exclusion for finite-deficit marches, functional scales, transported fields or wall flows.

NOT CHECKED: Priority, raw measurement reductions and convergence of actual benchmark simulations. The comparison relies only on the equations and committed bands.

## Differences from the first judge

I agree with report 2 on the comparison. Its axis-zero issue is addressed in this revision. Finding 2 concerns a different row immediately below it, where loss of Lipschitz regularity of N alone is taken to violate H2. I also distinguish strictness for each member from a claim about the infimum of the class.
