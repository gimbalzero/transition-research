JUDGE REPORT  mode=DERIVATION  item="possible averages"  commit=9823971  (Zenobia)

VERDICT: **SOUND WITH LIMITS** for claims 1, 2, 3, 5, 6, 7 in the wordings below. **UNSOUND as worded** for claims 4 and 8; each has a sound narrower form.
Reason: the algebra holds wherever I redid it. Several sentences drop a condition that the proof uses, and the cost reason for parking W isn't supported.
Paths are relative to reports/turbmom_ops/push/possible-averages/. My scripts: z1.py, z2.py, z3.py, each with its .log, beside this report.

## The eight claims
**1. SOUND WITH LIMITS.** Own code, 300 complex three-shape nets: the lam formula equals the lowest eigenvalue of the full trio average to 2e-15; lam over the size of N2 is 0.006 to 1.0, median 0.17.
- [limits] Missing: **leg a isn't stirred** (reply.md step 5, "Q_a = 0"). With Q_a > 0 the door condition is f^H(N+Q)f >= 0, and the bound can go. Also missing: lam is for unit modes, and N is divided by e².
- [limits] Narrower than the proof: steps 3 to 6 never use "present averages". The bound holds for every possible N, exact motion included (N = 0 there at that moment). So claim 1 alone measures how wrong N2 is at an unsettled start. It is no defect of the rule.
- May be used: "At a start e(bb^H + cc^H) with leg a empty and unstirred, b and c along decaying modes, any N that keeps averages possible has N_aa/e² at least lam > 0 away from the settled expression N2, unless the push is zero or an eigenvector of L_a. N2 isn't the exact N at that start."
- May not: "present-average rules are wrong by at least lam"; "from the exact answer".

**2. SOUND WITH LIMITS.** The limit was checked (q_a = 1e-8: N2 is within 9e-6 lam of its border value).
- [limits] The jump exists only in the limit e -> 0 first, then q_a -> 0. At fixed strength the rule may be smooth (a_witness.log: one-sided and two-sided slopes agree). Needed: white Gaussian stirring on every leg, stable fixed L, and extras that may keep their settled values while R_a = 0.
- [limits] "A cap is one way" isn't shown. a_witness shows the *other* way. 1c's non-negative averages are "argued, not proven" (judge/exact_motion_form_1c_derivation.md:18).
- May be used: "If such a rule is also right in weakly stirred settled flow, then in the limit of weak motion N/e² differs by at least lam between that start and settled states arbitrarily near it. Exact motion avoids this because the average of three is zero there. A smooth rule that does it exists; a cap acts at the same place, but isn't proven to keep averages possible."
- May not: "must be singular"; "a cap is needed"; "jumps" without "in the limit of weak motion".

**3. SOUND WITH LIMITS.** Confirmed: g' = -g*g gives J1(2x)/x (series, 8 digits); integral 0.69435.
- [decides the wording] "Doesn't depend on averages" isn't enough. The proof needs one kernel that also doesn't depend on **viscosity, stirring or L** (reply.md section D admits the viscosity).
- [limits] 0.694 needs three *equally fast* legs. k + p + q = 0, so for V along one line this never happens. With one leg across V and the other two at kV the bound is 0.849/(kV). It holds for V drawn alike in all directions, rms V per component, |k| = |p| = |q|.
- May be used: "Many copies, one coupling memory per trio that depends on neither averages, stirring, linear motion nor viscosity: being exact in weak settled flow over a range of viscosities forces it to be constant. Then an isotropic swirl velocity, rms V per component, cuts the memory of an equal-sided trio to at most 0.694/(kV); exact motion isn't affected. At the level of counting."
- May not: "many-copies closures fail"; "keeping the past fails"; "like-size, any V: 0.694".

**4. UNSOUND as worded; sound for one placement of the memory.** The trace identity is right.
- [decides] "With white signs ... every X_s = kV A_s^H A_s" is false in general. W1 has white signs and X_s = a number, so it leaves R alone although A^H A doesn't commute with R (z2; Ambrosia's A11: zero).
- [limits] "Lopsided states" is too wide: the axis-symmetric lopsided state shows no floor (fall 99.8) and seed 1204 only a tiny one (c_carry.log).
- [limits] "Small" depends on the yardstick: at most 1.15% of k²V²(memory), but 0.6 to 4.9% of N at equal energy (a12b), and at V = 3u' N moves 6 to 62% and R 5 to 20% (a11). reply.md's "at most about 1%" quotes the mildest one.
- "Ruling covers the fading only": supported (judge/version2_equation_7_derivation.md:13, 36).
- May be used: "In the seventh form (W0), where the memory acts on the carried swirls, a held uniform swirl velocity leaves R alone if and only if A_s^H A_s commutes with R at every age. Where it doesn't, very long swirls keep an effect that doesn't fade with their size: up to about 1% of k²V²(memory) in five small-box states, and up to 5% of N at equal energy."
- May not: "white-sign models", "in lopsided states" without "some", or "small" without yardstick.

**5. SOUND WITH LIMITS.** My own three-leg process, strength depending on the copies' own averages, one leg empty at the start: rms error times sqrt(M) = 0.73, 0.70, 0.72, 0.77 at M = 6, 12, 24, 48.
- [decides the wording] "Any memory that is a Lipschitz function of R" is too wide. A = 1 at all ages is Lipschitz and gives infinite rates. Needed: products of memories, and their differences in R, integrable over age. W0, W1 and W2 have that through viscosity.
- [limits] Card step 1 (energy bounded in every draw) is written without stirring and for bounded starts. With Gaussian stirring or starts a cut-off argument is needed. It looks routine; it isn't on the page.
- [limits] The team's runs don't show the 1/sqrt(M) law: beyond t = 2 step error hides it (note 4). Start (ii) at t = 5 is neither pass nor kill; t = 10 and 20 weren't run. A2's "pass" uses tolerance 1e-7 where the line asks 1e-11, and 392 of 450 fixed-step runs didn't finish. The paper proof carries the claim, not these runs.
- May be used: the claim with "a memory that fades integrably over age, uniformly on bounded R, and is locally Lipschitz in R there", "starts and stirring with bounded moments", "constants grow with the time".
- May not: "any memory"; anything on infinitely many waves, viscosity to zero, long times or steady states.

**6. SOUND WITH LIMITS.** The limit is right for s > 0 where the memory is compact; the logged values settle (0.4739; exchange 59.8 to 59.9).
- [decides the wording] "Other singular values pass D0 to D5 as well" isn't shown. W itself fails D1(b), and W2 was run on none of the lines. By the author's word W2 lets uncoupled groups in one wave feel each other, which is a miss of line A13.4. A third singular value doesn't exist in the box, where a wave has two shapes.
- [limits] "Leaves uniform carrying without effect" holds for the number on the carried legs. For W2 as a whole it needs the vorticity dimming, which no program has tested; d_number.py uses velocity dimming.
- May be used: "Between walls the largest singular value of A has a limit as shapes are added, and as a number on the carried swirls it commutes with every R. The arguments that allow it allow the second one too, so nothing given singles it out: it is a choice."
- May not: "W2 meets the demands".

**7. SOUND WITH LIMITS.** Both bounds follow; h_s never falls with age (ideas/v2_equation_7.md:29).
- [limits] It fades **by construction**, since shear was left out of the memory. "In every state, sheared" may not be read as a finding about sheared flow.
- [limits] Dropped: the trio-time bound is for R **held fixed**, and needs the least eigenvalue of h at least eta at an age s0, *the same for all viscosities*. A solution's R changes with viscosity.
- May be used: the claim with these two conditions and "because the memory leaves out shear". May not: "W's exchange stays finite at high speed", or anything for infinitely many shapes.

**8. UNSOUND as worded.**
- [decides] "Never increases the error of the averages it replaces" is true only for the *whole distance* in which "nearest" is measured. Exact diag(0.7, 0), estimate diag(1, -0.5): the distance falls 0.58 -> 0.30, while the error of the total energy *rises* 0.20 -> 0.30. With energy held, one named average (uv) got worse in 29% of 16412 repaired draws. uv is what this project needs.
- [decides] "No general price in accuracy" reads against claims 1 and 2 and against D1(b) being given up. Two harmless operations aren't a proof about closures.
- [limits] The second half needs D2 positive *definite* and a finite net. Between walls, with endless shapes, its least eigenvalue goes to zero.
- May be used: "Replacing an estimate by the nearest possible point doesn't increase its total distance to the exact averages in that same measure; single averages, uv or energy included, may get worse. On a finite net a gain whose leading part is positive definite can be made possible at any order without losing that order."
- May not: "possibility has no price".

## (a) Do claims 1 and 2 have content for settled wall flow?
**Little, and indirect.** Settled flow doesn't visit the corner: with leg a unstirred its pair average is e²X, and X is the variance of a real second-order response, so never negative (my 300 nets: least eigenvalue over trace at least 5e-4). The witness shows that a possible present-average rule which is right in weak settled flow exists, so nothing is excluded there. Unstirred wall turbulence is moreover neither weak nor known to obey N2.
- *May be concluded:* no rule can be possible from every start, right in weakly stirred settled flow, and regular in the weak limit up to an empty swirl. A march of the uncapped weak expression from such a start goes negative at once. For a method that starts from, or passes through, nearly empty swirls this matters.
- *May not, for form 1c:* that it is refuted, supported, or that its negative averages in settled or wall states are explained.
- *May not, for the cap:* that it is necessary, sufficient, harmless or physical. It is idle at leading order only where every leg is stirred; with an unstirred leg it changes N by up to 1.9% (a_capL.log).
- *May not, for closures on present averages:* any exclusion. Dropping "from every start" stops the proof.

## (b) "W is parked, not dead"
**As one sentence on W: not supported.** By the committed lines W0 is FORM DEAD (A11, A12) and W1 is FORM DEAD between walls as written (A13.6). "Parked" fits the *idea*, and W2, which is untested. Reason by reason:
- *"No number singled out":* supported (claim 6). *"W1 has no limit between walls":* supported (shapes.log).
- *Weak shear, "no decision":* supported by the rules. C1 is 0.178/0.221 (W0) and 0.203/0.232 (W1), all below the kill line 0.28; the control Kaneda is too (0.268/0.266), and a failed control means no decision. It must be said with it: both forms lie below that control in both settings. It is no neutral result.
- *Cost, "far above the stop line":* **not supported** [decides]. No log or worked count exists: test.md:51 gives "about 5e12", and gaps.md G15 only announces a count. The 100 to 1000 rounds are assumed. At the same commit push/fast-sum/report.md has, for form 1c, a partner sum of 0.015 core hours (here 1.4 a round) and 5 to 22 evaluations a solve. At 1.4 hours a round, 5 to 22 rounds are 7 to 31 core hours, mostly under the line of 30. Whether that sum and those rounds carry over to W is unknown; so is "too dear". W2 wasn't counted at all.
- *May be written:* "W0 is dead by the carrying lines, W1 dead between walls as written; W2 is parked, untested, because its number is a choice and weak shear gave no decision (below the control in both settings). Its cost is not established."

## (c) A closed equation for the pair average and the average of three
**Only not excluded.** The proofs support one thing: an empty swirl forces the average of three to zero, so *this* contradiction can't start. Nothing shows that a possible closed equation exists.
- [decides] The plainest member of the route fails. Pair average plus average of three, exact linear motion on all legs, source from pairs only, possible Gaussian starts (z2.log): averages go negative in 19 of 20 nets (two shapes a leg, no shear), 20 of 20 (with shear), 8 of 20 (one number a leg, two trios sharing a swirl), 0 of 20 (one lone scalar trio). Ambrosia's fail control says the same (qn.log). Something must be added, and the proofs don't say what, or that it is free of choices.
- [limits] The bound in the question, |T|² <= R_a R_b R_c, **isn't a consequence of possibility**. For a = bc with c = ±b, <abc>² = 9 and the product is 3. Possibility gives R_a <|b|²|c|²>, an average of four. The bound is a closure assumption and must be named as one.
- *May be written:* "Theorem A doesn't apply to this route; whether it can be possible is open, and without a further ingredient it isn't."

## Numbers against logs
Those I compared agree, except: (1) A5 "5 to 114%" at t = 40: a5.log has 0.03, so 3 to 114% [minor, verdict unchanged]; (2) A17 has no log [decides b]; (3) A3, net 1003, t = 2: interval [0.009, 0.035] excludes zero and isn't mentioned [minor]. The noise factor (2 ds) is consistent: a14.log gives Ko 1.722, against 2.733 as the card prints it.

## NOT CHECKED
Walls: no program of mine; the table of lowest eigenvalues, d_number and shapes were read only. A11 to A16 weren't rerun; I compared the text with the logs. Ambrosia's process code; the test object's own process; h_s from its formula; convergence of W2 with a varying h_s; whether the fast partner sum fits W. No paper was opened, so the prior-art statements are untested. tools/verify_logs.py wasn't used: the scripts are stored as .txt.
No closed file or branch was opened, nothing in the repository was changed, and at most one core was used.
