JUDGE REPORT  mode=AUDIT  item=push who-else, our reading of the von Karman constant in arXiv 2603.18913  commit=none given (page being committed)
Judge: Wihtburh. Page: reports/turbmom_ops/push/who-else/sevilla.md, sha256 7916cbdc29c3d8f20b21cf534459ba31c2f402e3c696f894cbed15e332657e03
Paper: HTML of version 3 (the file carries 2603.18913v3), sha256 6ef5a438...2d0e; text sha256 0d001ac4...645f

VERDICT: UPHELD WITH LIMITS.
The headline stands: neither .39 nor .40 follows from what the paper prints. Point 3 of our page contains an error of its own and a wrong equation citation, and the author's claim is reported incompletely.

## Verdict per point
(1) UPHELD. No number in the paper gives .39 or .40.
(2) UPHELD WITH LIMITS. sqrt 2 is the plain reading and a fair one, but it is not the only factor-one reading.
(3) NOT UPHELD as worded. The mismatch it points at is real. The sentence on the viscous length has to change.
(4) UPHELD WITH LIMITS. What we report is true but leaves out both the author's strongest claim and his own caveat.
(5) Sentences listed below.

## Findings
1. [decides, for the headline] The missing number is really missing. I read the main text and the supplement in s.txt, and ran a search over all 856 formulas in the HTML.
   - Every decimal number in any formula: 0.39, 0.40, 0.41, 1.4, 1.6, 1.75, 2.5. The 0.40-0.41 and 1.4-1.6 are quoted measurements; 1.75 is the Kolmogorov constant.
   - c_Omega occurs only in (44) and the line under it, c_Gamma only in (50) and the line under it, c_kappa only in (57) and the line under it. Each is called "a dimensionless coefficient determined by" a projection of the kernel. None has a value, and no ratio is given.
   - C_A has "O(1)" and "simeq 1" (before (304)) and no other value. It returns without a value in the channel part, (329), (331), (353), (362)-(366).
   - Homogeneous shear: kappa^-1 = Pi_S = F(Lambda, chi, Gamma), (283)-(285), F not evaluated; kappa^-1 = B, (293), B not evaluated. Constraint (206) is one relation between unvalued coefficients.
   - Kolmogorov part: chi_0 = sqrt3/4 gives C_K = 1.75. The paper writes kappa = kappa(C_K), (286), but never gives that function, so 1.75 does not lead to kappa. This Gamma (180) is also a different quantity from the damping rate Gamma.
   - The channel part inherits kappa ("already determined", after (369)) and does not compute it.
   Arithmetic: 2/sqrt(pi) = 1.1284; .39/1.1284 = .3456 (.341 to .350 for anything rounding to .39). Our ".346" is right.
2. [decides, for point 3] "the viscous length (nu/S)^(1/3)" is not a length when S is a shear rate. nu/S is a length squared; its cube root has units m^(2/3). The viscous length would be (nu/S)^(1/2). The slip is in the paper: (39) balances nu/l^2 (1/s) against S l (m/s), and the text calls S "the local shear rate" (after (38)). (nu S^2)^(1/3) is likewise not a rate. Our page copies the expression, gives it a name of its own and does not notice. The common factor still cancels in Omega0/Gamma, so finding 1 is untouched.
3. [limits] Wrong citation in the same sentence. (55) sets l ~ sqrt K/Omega0 and says nothing of a viscous length. The identification is made by (59), (60) and the line before (62), "Using k_A^-1 ~ sqrt K/Omega0". "Without an argument" is right for that line. (55) is offered as the "intrinsic kernel relation", which restates (23).
4. [limits] "at a wall at high speed the first grows with y and the second doesn't in that way" is vague, and shows no working.
   - Taking the paper's formulas literally with S = u_tau/(kappa y) and sqrt K ~ u_tau: sqrt K/Omega0 goes as y^(2/3) with the main text's Omega0, or as y with the supplement's Omega = sqrt K/l and l ~ y. (nu/S)^(1/3) goes as y^(1/3). Both grow, with different powers. So the sentence is right in substance, but a reader may take it to say the second does not grow.
   - The clash does not need a wall, which matters because the author derives kappa in homogeneous shear. From (39)-(41), Omega0 ~ nu/l_A^2. Setting l_A ~ sqrt K/Omega0 then gives sqrt K l_A/nu ~ 1: a turbulence Reynolds number of order one. It cannot hold at high Reynolds number with order-one factors.
5. [limits] "Read with a factor 1 that gives kappa = sqrt 2". The steps: (297)-(300) with C_A = 1 give S/Omega = 1/sqrt 2, which the paper itself writes as (304). Then kappa = Omega/S = 1.414.
   - Fair to the author? Yes, and our page understates it. (307) has "~", but the paper also writes the relation with "=": S/Omega = kappa^-1 in (68) and (369), and "we therefore define" kappa^-1 = Pi_S in (285). With (304) that is sqrt 2 against the boxed 0.40. Under "~" alone, 1.41 and 0.40 are not contradictory: an unstated factor of 3.54 is allowed, and then 0.40 is not a prediction.
   - Not unique. The channel form (329)/(362) uses S_xy = U'/2, where (298) uses S. Done exactly with C_A = 1, it gives S/Omega = 1 and kappa = 1. Carrying sqrt K/u_tau from the paper's own stress relation, instead of setting it to 1, gives kappa = 1.68 in the (298)/(301) form and 1 in the (362) form (l = y in both). No factor-one reading I tried gives 0.40; they give 1 to 1.7.
   - S/Omega = 2.5 in (300) would need C_A = 0.08, against the stated "simeq 1".
   - "The factor of about 3.5 ... is not derived or mentioned": correct (2.5 sqrt 2 = 3.536).
6. [limits] Something the page does not see, bearing on the title question. In (30) and (51) Omega0^2 is the stiffness. Complex poles then need Omega0/Gamma > 1/2, so (63) with c_l = 2/sqrt(pi) gives kappa > .564. A ratio of .346 would be overdamped: no oscillation. In (29) Omega0 is instead the imaginary part of the pole, and .346 is allowed; but then (30) and (52) no longer hold as written. If the time (52) and the length (62) are redone consistently with that meaning, kappa >= 1.128. So .346 fits the paper's oscillator only if Omega0 means two different things. This is my algebra, not the author's.
7. [limits] "using the Airy scaling": the printed operator (35)/(38), with real S and a decaying solution on a half line vanishing at its end, has only real negative s, so it does not by itself supply a ratio. The author says the poles "do not correspond to discrete eigenvalues of the full operator" (after (37)) and gives no other calculation.
8. [limits] c_l = 2/sqrt(pi) is not checkable either. The weight A(k) in (58) is never specified and the integrals are not shown. Our page lets the value pass. Also (57) names c_kappa as unknown; (63) replaces it by c_l alone, silently setting the factors of (52) and (55) to one. Our page omits c_kappa.
9. [limits] "most steps are ~ and not =": true of the supplement (11 of 14 numbered lines 295-308) and of both together (18 of 29), not of the main route (7 of 15 in 50-64). "So each hides a free factor" is too strong: unstated, not shown to be free; and the main text names some of its factors openly.
10. [limits] "(23) takes the response time as 1/Omega, (52) as Gamma/Omega0^2": true. But the author says so openly and gives a reason (after (51): the relevant time "is not set by Omega0^-1 or Gamma^-1 separately"). Listing it among hidden factors without that is unfair.
11. [minor] "The number is given twice": .39 and 0.40 are two numbers, each given once. "from the integrals" stands in quotation marks but is not the paper's wording, which is "Evaluating the corresponding integrals for the dominant angular sector yields". The list "(50) to (64)" leaves out (44), where Omega0 is defined. The page says the rest was "only skimmed" yet states "that number isn't in the paper"; my full search now supports that statement. The version (v3) is not named.

## What the author claims exactly
- Main text, after (64): "the leading-order prediction of the reduced kernel after fixing both its temporal response and its dominant spatial projection. It is not an empirical fit, but neither is it yet a fully exact consequence of the complete nonlocal propagator."
- Supplement: its purpose is to derive "from first principles" the kernel structure and "the associated leading-order predictions of universal constants"; "We now derive the leading-order value" (XII.7); "no free parameters remain" (after (294)). After (308): "More refined values require the full evaluation of the operator normalization, but the present result shows that the correct numerical range is already captured at the minimal level."
Our "the author calls it a leading-order estimate" is true ((64) says "leading-order estimate") but weaker than what he claims, and it drops his caveat. Both belong on the page. The claim "not an empirical fit" cannot be confirmed from the text. Nor does the text show that it was a fit, and nobody may say it was.

## Sentences that MAY be said
- "Version 3 prints no value for c_Omega, c_Gamma, their ratio, or c_kappa; its .39 cannot be reproduced from the printed steps. It would need Omega0/Gamma = .346."
- "The supplement's (304), with its own definition kappa^-1 = S/Omega (285), gives 1.41; the box says 0.40. The factor 3.5 is not explained."
- "Other factor-one readings give between 1 and 1.7; none we tried gives 0.40."
- "The main text identifies sqrt K/Omega0 with the shear-viscous scale k_A^-1 (line before (62)) without an argument; with order-one factors this means a turbulence Reynolds number of order one."
- "As printed, (nu/S)^(1/3) is not a length if S is a shear rate."
- "The author presents .39 as a leading-order prediction, not an empirical fit, and not yet a fully exact consequence."

## Sentences that MAY NOT be said
- "the viscous length (nu/S)^(1/3)"; "(55) sets ... equal to the viscous length".
- "the second doesn't grow with y", or the wall sentence as it stands.
- "each [step] hides a free factor"; "most steps are ~" about the main route.
- "The paper's kappa is sqrt 2", or that sqrt 2 is the only reading.
- That the number was fitted, tuned or chosen to match; that the oscillator form is wrong; that kappa cannot be derived this way.
- "No answer to our question" without "as this version is written".

## Not checked
The PDF, earlier versions, any code or later paper; whether the HTML conversion dropped something the PDF has; the reduction to the (2,4) sector; the Kolmogorov estimate beyond its arithmetic; the measured kappa values and references; novelty; the project ledger (outside the folders named). The page was not committed when read: the verdict holds for the sha256 above only.

Ledger: idea "kappa from a damped oscillator for the stress (arXiv 2603.18913v3)"; tested: whether .39/.40 follows from the printed steps, by full text and formula search and by redoing the algebra; outcome: no, c_Omega/c_Gamma has no value (needs .346), and the supplement's own (304) with (285) gives 1.41, not 0.40; why: the coefficients are named but never evaluated, and a factor 3.5 is unexplained; shown for the printed text of v3, not for the idea; open: whether the kernel projection, actually evaluated, gives a ratio, and which one.
