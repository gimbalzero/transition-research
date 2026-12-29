JUDGE REPORT  mode=GATE  item=v6 S1 plan  commit=0c8c2067b628b34bd48090be31b9146605e6af85
VERDICT: MAY RUN AFTER LISTED CHANGES (as written: not testable)
The least-squares fit is a faithful reading of S1, but the scored numbers do not isolate the claim, D can read low on sampling noise, and V and the scored degree are not defined.

(Plan = reports/turbmom_ops/push/v6-one-particle/round_2/plan_s1.md; card = signy.md beside it. My programs, all t = 0 Gaussian fields only, spectrum k^4 exp(-2(k/2.5)^2), waves <= 10, 32^3, 48 draws: yngvild_out/t0.py, t0b.py, t0c.py. I did not run the flow.)

FINDINGS (most serious first)

1. [decides] D compares with the wrong reference for the claim. The claim is what the sum h + h' adds to G. D divides by |quasi-normal - exact| (plan "Numbers read"). The outcome row says "the pair-made non-Gaussian part is no better than none"; "none" is G, not quasi-normal. G is computed and then read by no number and no outcome. G = quasi-normal when (v, v') is Gaussian, but not otherwise (G uses the true fourth averages of the pair). So D can pass on G alone with h + h' useless or harmful, or fail because of G. The card lists "G as reference off Gaussian" as not forced, so D >= 1 cannot tell "only a sum is wrong" from "this reference is wrong". The row's sentence "The claim 'only a sum' is wrong for a real flow" is more than the number can carry (rule 6: a failed test kills the equation, not the physical claim).

2. [decides] S1 can score well for reasons unrelated to the claim.
 (a) Noise. At t = 0 exact, quasi-normal, G and S1 are equal in the population, so D is 0/0. On 48 draws my t0c.py (degree 2) gives: |QN - exact|/|exact| 6.1%, |G - exact| 5.8%, |S1 - exact| 4.3%, hence D = 0.71. The fit is made in the same draws and absorbs part of the sampling error. The plan has no control that |QN - exact| at t = 1, 2 stands clear of this floor. The t = 0 control ("agree within the scatter") does not do that. (QN here from pooled sample pair averages; another reading gives another floor.)
 (b) Small r. F's mean square at t = 0 sits at r = 2..5 (78%, t0b.py), where the longitudinal correlation of v and v' is 0.88 to 0.46. There v v' is largely a sum of a function of v and one of v'. For a Gaussian scalar pair the fraction held by such sums is 4 rho^2/(1+rho^2)^2: 0.99 at rho 0.9, 0.78 at 0.6, 0.07 at 0.13. What such a sum holds, S1 reproduces exactly by its normal equations, whatever the claim is worth. At large r the reverse holds and S1 falls back to G. So D depends heavily on the choice r = 2..10 and on an unweighted rms over it. Neither is in "Choices that nothing forces" (rule 11). The formula is a scalar guide, not a computation of D.
 Near-Gaussianity itself does not give a low D (numerator and denominator both shrink), but it makes D the noise ratio of (a).

3. [decides] V cannot be computed as written. F is computed "at separations r along the three axes" only. d_k F_ijk at the second place needs derivatives across the axis. Forks: (A) F on the full separation field, differentiated spectrally; (B) off-axis neighbours and finite differences; (C) isotropic tensor form rebuilt from on-axis components. They give different V (B also differs from zero for the exact flow by truncation). "Over that of its single terms" and the r range for V are also unstated.

4. [decides] Which degree is scored is not said. "d = 2, 3, 4", then one D, V, E. The control asks only d = 3 and 4 to agree in D within 0.1, which is a fifth of the line 0.5: D = 0.45 and 0.55 passes the control and gives two outcomes. Agreement of V between degrees is not asked at all.

5. [decides] Two controls cannot fail for the faults they should catch.
 "First degree: S1 returns <a_i v_j> and <a_i v'_j>": v and v' are in the fitting space, so this is an identity of the sample normal equations (to round-off, whatever G is). Also both averages are zero in isotropic incompressible turbulence (pressure with velocity); t0.py gives 1.8% and 1.0% of a_rms u_rms, which is box noise. A wrong sign or factor in the pressure would pass.

6. [decides for reproducibility] Not fixed before the run; each is a fork:
 - viscosity: "fixed beforehand", no value; and what happens if the 1e-4 spectrum condition fails at some time (change nu after seeing?); "peak" of which spectrum (shell or mode).
 - start: "one round spectrum, peak at wave 2 to 3": no shape, no peak, no energy, no seeds.
 - turnover time: "box length of the peak wave" (which peak) over "rms speed" (one component or the vector: factor 1.7 in every read time).
 - time scheme and step; cut |k| <= 10 spherical or each component; push truncated to waves <= 10 or the full pressure of u u (to 20), and the same on the S1 side.
 - B, <VV>, <uu(z)> and the quasi-normal pair averages: per draw, per group or pooled; isotropised or not.
 - fit: per group or pooled; the solver for the rank-deficient system (the constant is in both h and h'), and any cutoff it uses. The sum h + h' is unique, so this is otherwise harmless at r >= 2.
 - rms "over components": 27 components, of which 20 vanish by symmetry and then carry noise into both halves of D.

7. [limits] No net check. The only refinement is "half the step" (time step or net step: unstated). Rule 7 and the coordinators' page ask for the exact run on a net shown good enough, two resolutions within 2%. A spectrum threshold of 1e-4 is not that test for D or V. No committed .log / verify_logs is mentioned.

8. [limits] Draws and scatter. "Scatter" is undefined (sd of four, standard error, range). Four values fix an sd only to about 40%; with a factor 4 margin that is usable if scatter means sd of group values, but noise bias in a ratio of rms values does not show in it (finding 2a). The rule is not "on the scatter alone": the distance to the nearest line depends on D. Steps of adding draws, and the outcome if 192 is still not enough, are missing. V, which has its own line, has no scatter rule. My t = 0 group errors in F are 10 to 13% per group of 12, 6% pooled.

9. [minor] E and the t = 0.5 reading decide nothing. Label of the result (screen-grade, an assumption test of an unjudged card, not evidence) is not stated.

YOUR SIX QUESTIONS
1. Same thing? Yes for the pressure part: the two containment equations are exactly the normal equations of projecting uu(z) - G on functions of v plus functions of v', and they need only two-place averages (conditioning on v, on v', the law of (v, v'), B and C). Not covered: m ("the same way") and the viscous term. Polynomials are a fair stand-in near Gaussian; the controls on them are not enough (finding 4). Overlap at small r: no harm to the sum, but it makes S1 near-exact there (finding 2b).
2. Right numbers? No: findings 1, 2, 3. V does test the named weak point once defined; G alone also violates it, quasi-normal does not.
3. Tight enough? No: findings 4, 6, 8.
4. Flow good enough? Not shown: findings 6, 7. "The flow is small and slow" is correctly stated.
5. Decisions: D >= 1, pass, and V-fail each change one; "can't tell" (0.5 < D < 1) changes none and is where pure noise landed in my t = 0 check. A cheaper test appears to exist: from the Gaussian start the odd terms vanish, so the non-Gaussian part of <a v v'> begins at order t^2, computable from Gaussian fields without time stepping, viscosity or read times (G, the fit's cross term of first-order pieces and V all enter at that order). It can put S1 out at early times, not clear it. I did not carry it out. The card's test 3 covers only pair averages, not this.
6. Rules: no number from the run enters an equation and no closed file is needed. Breaks or gaps: unlisted choices that move the outcome (r range and weighting, comparator, scored degree, 48/4, 0.1, 0.02, the quarter) against rule 11; no two-resolution check against rule 7; overstated verdict sentence against rule 6. "Back to paper for a form that keeps both" must stay a finding of a gap: rule 11 forbids changing a form because of how a run came out.

CHANGES REQUIRED BEFORE LAUNCH (what must be settled in the file; the content is the author's)
 a. A scored comparison that isolates h + h' from G, or outcome wording cut to what D against quasi-normal can say (finding 1).
 b. A committed condition that the signal stands above the sampling floor, including the in-sample advantage (2a); r range and weighting declared as choices with per-r values reported (2b).
 c. V defined completely (3); the scored degree named and an agreement demand on D and V that cannot straddle a line (4).
 d. A control that can fail for a wrong pressure/G computation (5).
 e. Every fork in finding 6 written down; a second net or a stated reason why none is needed and what then may not be claimed (7); scatter, draw steps and the 192 end case defined, for D and V (8).

WHAT THE RESULT MAY CLAIM (after the changes): on one small, slow, decaying periodic flow, at the read times and separations, how the S1 pressure part of one third-degree-in-velocity pair average, <a v v'>, compares with the stated references.
WHAT IT MAY NOT CLAIM: that "only a sum" is true or false in general; anything on other averages of S1, its viscous part, positivity of Q - mm, a settled state, high speed or walls; a pass as evidence for a law.
NOT CHECKED: the flow run itself and any t > 0 value; degree 3 and 4; the order t^2 test; the card's tests 1 to 7 and its derivation; lines_gauss_rest.md and gauss_rest.py.txt (not needed). No closed, scores or sealed file was opened. Nothing in the worktree was changed; no other process was touched.

Report file: /tmp/claude-0/s/546368170825/scratchpad/yngvild_out/v6_s1_plan_gate.md
