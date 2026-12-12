JUDGE REPORT  mode=AUDIT  item=wake_proof import (README, Spectrum, Coupled, Feedback, Generated, Return)  commit=1e693fa
(Checks ran at HEAD 4ba218e on research/turbmom-phase-import. `git diff 1e693fa 4ba218e` touches only papers.md, prior_art.md and a prior-art report. wake_proof/ and validation/ are byte-identical to 1e693fa.)

VERDICT: UPHELD WITH LIMITS
Every headline number I could recompute with my own code matches exactly. What overreaches is the wording about how general and how relevant the results are, not the mathematics. None of the six documents constrains a rule for statistically stationary benchmark flows whose inputs are geometry, fluid properties and a deterministic mean drive.

INDEPENDENT RECOMPUTATION (my scripts, in /tmp/claude-0/s/755704392552/scratchpad/judge_phase1/)
- README: readme_F.py solves an angular-Fourier moment ODE. It matches F(τ) to 1e-12 at τ = 0.05, 0.25, 1 and 3. F = τ⁴ − 8τ⁵ + …, F(∞) = 13/1512, ΔM₄(test point) = 0.0375869730, which lies inside the stated bracket. halfwidth.py (Hermite reconstruction from moments up to degree 20) gives h₊ = 1.52510245, h₋ = 1.52990883, difference 0.00480638, all inside the bracket.py enclosures. I re-derived the half-width estimates (H''''(0) ≤ −3/2, sup|H⁽⁶⁾| ≤ 45/2, the 2π/3 rotation argument, E[X³Y] ≥ A³C/(8·4⁴), 0.576 < 1.5) and the long-time slope −c(6−c²)ΔM₄/(24L³). All valid.
- Coupled: coupled.py is an exact rational Taylor recursion with phase-charge bookkeeping. It gives T'(0) basis weights 30, −18, −12, so T'(0) = 135 in ensemble I and −54 in II. The S t² coefficients are 34 and −398, with S(0) = −10 and no S t¹ term. The cubic coefficient is 440, 218, 122/25, −119/2, −448 at m = 0, 1, 7/5, 3/2, 2, which is 440 − 222m², and 160 for every m with the original modes only.
- Spectrum: spectrum.py confirms W(1), W(4), W(9), the joint value −17325652/41405 (additive), 16771/75 against an additive 5882/25, and 440 − 222m². ctime.py integrates the ε-degree expansion in time with ν = 1. It matches the full C(t) and C_R(t) to about 1e-10 at t = 0.05, 0.2, 0.223, 0.224, 0.5, 1 and 2, and the sign change falls in (0.223, 0.224). The ε⁴ term is zero (≤ 1e-15).
- Feedback: feedback.py gives a steady cubic force of −2.306667 (s = +1) and +0.582222 (s = −1). The degree-5 coefficients 1.8510413 and 3.4785406 equal the P(c, ε) rationals. exp(4t)ΔF/ε³ matches −2 − 2x/3 + 8x²/3 at t = 0.25, 1 and 3.
- Generated: gen.py (sympy) confirms the C_D ODE, B(D), R_b, C₃(0) = −194/225, B(0) = 1/2 and the initial rate 4/(D+2)². I re-derived E|Z|⁴ ≤ 12/(D+2)² by hand.
- Return: ret.py gives T₁ = 2J₁²/t = J₁(J₀+J₂). The viscous ν = 1e-4 values M = −0.2597705306, F = −0.3390453192, T₁ = 0.0767168358 match the document. The 21ν and 33ν integrals are correct.
- `tools/verify_logs.py --jobs 2` on validation/turbmom_{wake_memory, wake_feedback, stationary_feedback, force_phase, generated_phase}.py: all OK. Its tolerance is 1e-2 relative; I did not run the exact-diff check scripts.
- All six .lean files compile under Lean 4.19.0 with no sorry or axiom.

FINDINGS
1. Spectrum and Coupled: the cubic-order result holds only for a special amplitude choice and the text does not say so. The ε⁴ term vanishes only because the triad amplitudes are equal (30−18−12 = 0), which is a codimension-2 condition. With A_p = 1.01, ctime.py gives an ε⁴ term of 0.018ε⁴ at t = 0.1, against 0.007ε⁶ for the six-leaf term. That term is identical in the full and restricted (Galerkin) systems. For ε ≤ 1e-9, any imbalance δ ≫ ε² sets the sign in both, which removes both the single sign reversal and the contrast with the Galerkin system. Coupled.md:52-59 calls this "a second result" without saying it is non-generic. Spectrum.md:57-59 says the same.
2. Freeze order cannot be verified. 3e49350 squashes 27 commits. Return.md:78 cites "frozen in d4bdcc5", which is not an object in this repository. The documents also declare several choices made after seeing results:
   - Coupled: the example was selected by search_coupled.py, and the cubic test came after the quadratic results.
   - Feedback: μ = 1/2 and the stationary follow-up came after the first check, and the rounding unit was tightened from 1e-15 to 1e-20 after a failure.
   - Spectrum: m = 3/2 was chosen after the threshold 220/111 and the t⁴ coefficient were known.
   - README: the bracket endpoints were chosen after seeing the numerical roots.
   For exact statements this affects only how the "predictions" may be described, not whether the statements are true.
3. The Lean files prove integer and arithmetic lemmas. Not one of them links the integers to the Navier–Stokes claim.
   - Wake.lean:
     - word selection: length ≤ 3 gives no survivors, length 4 gives 8, each with one upper letter;
     - the general theorem first_possible (length ≥ m+1);
     - the suffix bound net² ≤ 3·Σw²;
     - schedule counts 4, 2, 2;
     - the long-time value 13/1512;
     - the recurrence majorant 19ⁿ (coeff_bound) and first_one;
     - finite_certificate;
     - 45·2048 < 3·200².
   - Spectrum.lean: the integer moments of the given C(t) (values for n ≤ 6), the n = 7 inequality and the tail constants. It does not show that C(t) comes from Navier–Stokes.
   - Coupled.lean: the pair weights, the triad 360/216/144, the averages, the tails and the cubic enumeration (native_decide, which trusts the compiler). The enumeration's completeness rests on a written argument about which |k|² can occur (filter 12 % |k|² == 0, plus second24).
   - Feedback.lean: the three cubic paths, the six steady paths (194/225), the parity statements, residual_ball, the endpoint arithmetic and derivative_weight.
   - Generated.lean: trivial polynomial and parity facts and tail arithmetic only. H(D), the recurrence and the reset-versus-diffusion inequalities are Python only.
   - Return.lean: truncated Bessel series bounds and margins.
   Not formalized anywhere: the Catalan majorants, the 2n² heat-factor bound and its 16/36 sharpening, the remainder bounds B, the uniqueness argument in Spectrum, the Brownian representation and every analytic link. I re-derived the Catalan/Duhamel recursion (b ≥ 2√2L), the heat bounds 2n², 16 and 36, B < 1/20000, the n ≥ 8 grafting count and the derivative estimate on [1/5, 1/2]. I found no error. These remain written proofs.
4. Relevance to the benchmark.
   - README, Coupled, Spectrum and Return: unforced initial-value transients. The two members of each pair differ only in initial phases or the joint law of amplitudes.
   - Feedback: the paired stationary flows have different deterministic forcing. They are laminar and energy-stable.
   - Generated: drivers with identical second-order statistics differ at relative order ε² ≤ 1e-12, an absolute effect of about 1e-30.
   None of the six bears on whether stationary turbulent statistics are functions of geometry, fluid properties and a mean drive.
5. Return: M = J₀(t) depends only on the first propagator column. The generated correlation T₁ does not enter the mean equation, so the title overstates the link between the two. The mean reversal is the classical inviscid shear-wave (Bessel) recurrence in a passive family. Return.md:43 partly discloses this.
6. Text in README:1 and 165-198: "wake" for a laminar spanwise-periodic shear with no feedback and infinite transverse energy. Feedback.md:3 reads "Private calculation" in a public repository.
7. The wake_proof/*.py checks have no committed .log, so verify_logs cannot reproduce them. This breaks the hard rule that every validation script has a committed log.

PER DOCUMENT: strongest statement that survives, and what it rules out
- README: UPHELD WITH LIMITS. For every finite K there exist pairs of exact laminar NS solutions with equal modal energies and equal moment histories through K, but a strictly positive (m+1)-moment and flux difference; their half-widths are ordered. Rules out: an exact flux closure that reads only finitely many mean-profile moments plus modal energies in transients.
- Spectrum: UPHELD WITH LIMITS (fix 1). For equal triad amplitudes, A_s = 3/2 and ε ≤ 1e-9, the full T changes sign exactly once while the four-mode restriction stays positive. Rules out: nothing generic.
- Coupled: UPHELD WITH LIMITS. Two-point statistics do not fix the sign of the short-time triple slope or the stress curvature. This is the classical closure problem.
- Feedback: UPHELD WITH LIMITS. With mean plus two-point forcing statistics only, the worst-case error on this family is at least 1.436 normalized. Rules out: driving described only to second order. It does not apply to a rule given the full forcing.
- Generated: UPHELD WITH LIMITS. Forcing covariance does not determine the mean force at O(ε⁵).
- Return: UPHELD WITH LIMITS (fix 5).

WHAT IT MAY CLAIM: the exact identities and bounds above, for the stated families, amplitudes and ranges. These are statements about which inputs suffice for an exact closure.
WHAT IT MAY NOT CLAIM: genericity; effects of practical size; blind or frozen predictions; relevance to stationary turbulence; that any requirements.md entry refutes rules driven by geometry, fluid properties and a mean drive.

REQUIRED TEXT FIXES:
- (a) Spectrum and Coupled: state that the cubic-order results hold only on the equal-triad set, and that an imbalance δ adds a same-sign ε⁴δ term in both the full and restricted systems.
- (b) Return.md:78: point to a commit that exists here, or remove "frozen".
- (c) In every document, mark the "fixed before" sections as unverifiable after the squash.
- (d) Return: say that the mean reversal does not depend on T₁.
- (e) README: retitle or qualify "wake"; Feedback.md:3: remove "Private".
- (f) Add committed logs for the wake_proof scripts.
- (g) Any requirements.md entry must be worded as an input-sufficiency statement for transient or phase-forced flows.

NOT CHECKED: the H(D) degree-27/29 sign proofs and the reset-versus-diffusion inequalities (reproduced only through the author's log); the dense unit-cube value −7166972/2025 and the O(N) count; R_s < 0.0035; bracket.py and the other wake_proof scripts (no logs); the non-wake_proof files in the import; prior art.
