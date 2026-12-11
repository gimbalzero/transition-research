# Judge GATE report: R102 (verbatim)

JUDGE REPORT  mode=GATE  item=R102  commit=bd1f391c85ce644eb7d49cb0876f7a202c12f842
VERDICT: NOT TESTABLE
Reason: the identity holds for this solver, but the reservation says no attribution of this kind exists. That is false: Result 73 already split the principle's Couette drag error by band on the same DNS files with almost the same bands. So the "blind" prediction peeked at committed numbers without declaring it, and the verdict rules also have forks.

FINDINGS (most serious first)
1. Undeclared peeking and a false statement. R102.md says: "No attribution exists for this solver; the cpflow D7 attributions (R98 to R101) belong to another closure". But commit 3ad216b (R73 step 1) has `validation/turbmom_wall_residuals_r73.log`. Its lines 9-14 split the principle's Couette drag into bands y+<30 | 30<=y+, eta<0.2 | 0.2-0.6 | >=0.6 for all six scorecard rows. At Re_tau 509 the split is +1.05 / -3.85 / -1.01 / -3.33 out of a total of -7.14%. The R73 write-up (R73.md:23-27) and the findings synthesis (line 90) already say "The Couette deficit is in the core". This is the same diagnostic on the same closure and data, so neither the CORE prediction nor "B4 share 0.6" nor "|B1|<0.2" is "frozen before any number is computed". R73 also shows the log band carrying about 54% at Re_tau 509, which bears directly on the LOG verdict. The reservation must cite R73, carry a SEEN list, and say what R102 adds beyond it.
2. The verdict rules overlap. Signed shares sum to 1, so CORE (B4 >= 50%) and LOG (B2+B3 >= 50%) can both hold when B1 is negative. R73 makes this likely: B1 is about -0.15 and both sides are near 0.5 at Re_tau 509. No precedence is given, and the sign convention for shares is not stated.
3. Which Re_tau and which centreline value: a fork that matters for C2. The reservation names Re_tau 171/260/507/986/1000/2000 (Lee & Moser 501). The scorecard (`data.py:_couette`, re_tau = yp[-1]/(y/h)[-1]) solves at 170/258/509/989/1033/1975 and compares with U_DNS at the last cell centre. In the Pirozzoli files that is y/h = 0.994 (the Lee & Moser file also ends at 0.9937), not y/h = 1.
   - Reading A: nominal Re_tau, U at y/h = 1 by extrapolation.
   - Reading B: scorecard Re_tau, last tabulated U.
   - "Linear interpolation" at the band edge y/h = 1 is impossible for those files. By my estimate the readings differ by roughly 0.1 to 0.2 drag point, which is the size of C2's 0.2-point tolerance.
4. Grid not defined. C3's "default grid" is not named (rans1d.grid n=600 geomspace from y+ 0.05? the scorecard's par_n?), and neither is how U_model at band edges between nodes is taken.
5. "Exact" is overstated in one sentence. The telescoping sum ΔU_c = Σ ΔU_b is exact for any model. It holds because ν_t = l²|S| is local (re-derived: l²S² + S = 1 gives S = (√(1+4l²)−1)/(2l²)). That locality holds for `sigma.parallel` closure 'principle' only with fe=None and no Bp_adv; the scorecard's Principle entry is {'path':'sigma','closure':'principle'}, so this is satisfied. With τ̂=1 and rw=1, `sigma.length` reduces to κ y D(y+), as P1 states. The scorecard runs Couette as a half gap with symmetry, τ=1, Uc = U[-1]; drag error is (Uc_DNS/Uc_model)²−1 (`rans1d.compare`). All of that agrees with the reservation. But "replacing l by the DNS mixing length in one band removes exactly ΔU_b" is exact only if l_DNS is defined from U alone, as l² = (1−S)/S². With l_DNS = √(−uv)/S it is not exact: the README says total stress is 1 only within 0.4%. l_DNS is not defined.
6. No discriminator DESIGN report for R102 in reports/turbmom_ops/discriminator/. CLAUDE.md asks for one before a result is reserved.
7. Wrong labels: the Hoyas & Oberlack rows are Re_tau 1033 and 1975 in the data, not 1000 and 2000. The Re-trend prediction ("±40%") does not say what it is relative to.

Misread as evidence for a law: the file says it "counts as evidence for no law", and the outcome text sends any next step to a derivation, so the file itself is acceptable on this point. The LOG branch's statement that it "would strain one κ for all wall flows" goes beyond what a band attribution can show.

Ingredients: none new. κ 0.401, A 25.2, p 0.639 (inactive at τ=1) are taken from principle.py.

WHAT THE RESULT MAY CLAIM (once fixed): an exact, local band split of the principle's Couette Uc deficit on these files. It confirms or refines R73 and adds the Lee & Moser 501 source as a cross-check.
WHAT IT MAY NOT CLAIM: a blind prediction; a first attribution; any support for a law or for a "Couette core term"; that one κ fails across wall flows.

NOT CHECKED: the R102 script and log (not yet written); I did not re-run the R73 or scorecard scripts. The R73 band numbers are quoted from the committed log, and I did not verify that they reproduce. I did not run any ad hoc computation of the band shares.

## Parent decision
Accepted. R102 is WITHDRAWN as a duplicate of R73 (verified PASS, 2026-12-10). The only addition it could make is a Lee & Moser 501 cross-check, which does not justify a result. The script was never run and is removed. blame.json now cites R73 as the measured attribution for the principle's Couette deficit.
