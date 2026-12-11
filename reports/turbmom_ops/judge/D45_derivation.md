# Judge report: D45 (DERIVATION mode)

Stored verbatim. Derivation by the `wildcard` line, branch `line/wildcard`, commit 50331cc.

## Report 1 (2026-12-11)

```
JUDGE REPORT  mode=DERIVATION  item=D45  commit=50331cc
VERDICT: SOUND WITH LIMITS
The comparison/Gronwall proof holds under the stated hypotheses, and the corollary follows from the committed bands. The required fixes are to the text: how the class is defined and how its members are labelled. None of them is to the proof.

I tried to build a counterexample inside C as defined (q in (0,1], one T for all three flows) and did not find one. The only escape I found goes through the sign convention for q (finding 1).

FINDINGS (most serious first)
1. Membership check has a sign fork (derivations.md §4, "Membership check: write the rule's stress in the variables (U − U_ext)/U_s"). §2 defines the wake as U = U∞ − U_s f, so U_s > 0.
   - Reading A: q = (U−U_ext)/U_s is −f in the wake and +f in the jets. A smooth Galilean-invariant local rule such as N = exp(c·q) then evaluates different functions in the two flows. It passes the check as written, and the ratio is no longer bounded.
   - Reading B: U_s is the signed axis-minus-external difference (or T is even in q). Then q = f in both flows and the theorem holds.
   - The same convention is behind the E1 table: by my re-derivation, g = τ/U_s² = −S_j F f/2 for the jet (τ < 0 for ξ > 0) and +S_w ξ f for the wake. So "g = T(ξ, f, −f′)" holds only for g = |τ|/U_s², or with an explicit sign convention.
   - Fix: state the reflection invariance (T independent of the sign of the excess, with the stress sign following the gradient) as a hypothesis of class C.
2. The member list is wider than the hypotheses (§4, "every eddy viscosity ν_t = U_s y_½ N(ξ, f) with N > 0"). The proof needs q ↦ Φ to be Lipschitz, and in particular needs N (or L) Lipschitz in f, bounded below, and positive at ξ = 0. N > 0 and continuous is not enough.
   - The Lipschitz step matters near the axis. Without it, the first-crossing argument allows d < 0 on (0,1) with an upward crossing at ξ = 1, which is exactly the case Gronwall rules out.
   - Fix: restrict the stated members accordingly. Forms with ν_t → 0 on the axis (N(0, f) = 0) are outside C and should be listed as not covered.
3. Classical forms are mislabelled (§9, "the Schlichting pairing"; §1). Schlichting's l = βb uses the edge width b, and Prandtl 1942's b is the mixing-zone width; so does the common l = 0.09δ.
   - By the entry's own table ("a width at another velocity fraction") these are outside C.
   - The script tests l = β y_½ and ν_t = N U_s y_½, which are members, but they are not the published forms.
   - Fix: say explicitly that the textbook mixing-length and Prandtl-1942 forms built on an edge width are not covered. I did not check whether they reach 0.5 (see NOT CHECKED).
4. D46 dependence. The proof (§5) uses only E1 and E2 and does not depend on D46. However, the §1 sentence "the wake/plane-jet row is the statement S_temporal/S_spatial ≥ 0.57", and the reading of θ as a temporal/spatial factor, rest on D46. The number 0.57 does not match the row edge (0.55) or the band-edge ratio (0.545). Fix: mark the sentence as context pending D46 and correct or source the number.
5. Sharpness of ½ is shown only numerically.
   - "Not attained" is proved.
   - "Approached" rests on part 4 reaching 0.4989 and 0.4981, run at one tolerance only, with no two-tolerance check (unlike part 3).
   - §9 says "so the upper end is sharp". This should read "numerically approached". The rows do not use sharpness.
   - The lower-side remarks (infimum near 0.36, heuristic) are unproved and correctly not claimed.
6. Coverage of the scored rows. The scorecard also has S:wake_march (scorecard.py:106: marched, initial deficit 0.1, ν = 1e-7). The theorem does not cover that row, and the corollary should say so. The general "finite deficit" line in the not-covered table does not name it.
7. The numerical check only samples the theorem.
   - All 60 random members are separable, N(ξ, f)|p|^m. There are no non-separable T, no T with mixed powers of p, and 12 draws per family.
   - It checks the conclusion, not the intermediate lemma (f_j ≥ f_w on [0,1] when S_w = S_j/2).
   - It is adequate as an error detector, not as evidence that the samples span C.

WHAT I VERIFIED
- E1 for the wake, plane jet and round jet: by hand, up to the sign in finding 1.
- E2 strictness.
- The E3 closed forms by hand: S_w = 2 ln2 N, S_j = 4 asinh²(1) N, S_r = 8(√2−1) N.
- The Gronwall step and the endpoint contradiction at ξ = 1, in both directions.
- Positivity and monotonicity of f on [0,1]: any return to ½ after f reaches 0 is impossible.
- The round-jet case with θ_r.
- The jet/jet bound ½ < S_r/S_j < 2.
- The functional-scale extension in §8 for multiplicative factors.
- Bands, from src/turbmom/scorecard.py:102-104 (plane jet 0.100–0.110, round jet 0.086–0.102, plane wake 0.060–0.105) and data/plane_wake_moser1998/README.md:11-17 (S = (U∞/U_s) dy½/dx, unforced DNS 0.060). The S definitions match sigma.py `similarity`. 0.060/0.110 = 0.545 and 0.060/0.102 = 0.588.
- Comparing band edges is the right test for "passes both rows": a member of C gives one S per flow, with no dependence on initial conditions. The margins are 9% and 18%.
- `verify_logs.py validation/turbmom_d45_class_bound.py`, run single-threaded in a scratch clone: OK.

WHAT THE RESULT MAY CLAIM
For every T in C (once fixes 1 and 2 are written into the definition), 1/4 < S_w/S_j < 1/2 and 1/4 < S_w/S_r < 1/2 strictly, for any constants. Therefore no member passes S:plane_wake together with S:plane_jet or S:round_jet, and every member fails ratio:wake_jet, under benchmark v3 bands. Calibrated constants: none.

WHAT IT MAY NOT CLAIM
- Anything about forms built on an edge or 99% width, transported, non-local, functional-scale or advection-sensing rules, including R61.
- The marched wake row, the mixing layers or the wall jet.
- A proved sharp ½.
- Anything about measured flows beyond the committed bands.
- Any support from D46.

NOT CHECKED
- Whether edge-width mixing length (Schlichting/Tollmien) exceeds 0.5. I ran no code of my own.
- The plane-jet band's own dependence on initial conditions beyond scorecard.py, because the Results 18/36/41 sources were not read.
- D46, by instruction.
- The wildcard sketch a1_class_bound.py.

Files: /home/user/transition-research/reports/turbmom_derivations.md (D45, lines 3952 onward at 50331cc), /home/user/transition-research/validation/turbmom_d45_class_bound.py and .log, /home/user/transition-research/src/turbmom/scorecard.py, /home/user/transition-research/data/plane_wake_moser1998/README.md.
```

## Report 2 (2026-12-11, revision 1 at ba17a63)

```
JUDGE REPORT  mode=DERIVATION  item=D45  commit=ba17a63 (revision 1, second narrow judgement)
VERDICT: SOUND WITH LIMITS
All seven fixes from report 1 were made, and the proof now uses only the stated hypotheses. Two small text problems remain (findings 1 and 2). Neither changes the theorem or the corollary.

FINDINGS (most serious first)
1. The sign convention is still inconsistent in one place. §2 (derivations.md, the "Governing equations" paragraph) still says "scaled stress g(ξ) = τ/U_s²", which is signed. With τ = −⟨u′v′⟩, τ is negative in the jet for ξ > 0, but the E1 table gives g = S_j F f/2 > 0. §4 then redefines g as "|τ|/U_s² = g(ξ) = T(...)". So E1 and the proof are consistent with the §4 magnitude definition, but §2 contradicts it. This is the residue of report-1 finding 1. It does not affect the proof, because the proof uses only §4.
2. One reason in the not-members table is wrong. The row "a shape with ν_t → 0 ... on the axis" says "H2 fails at ξ = 0". Take N(ξ, f) = ξ: then Φ(ξ, q, cξq) = cq, which is Lipschitz, so H2 holds. That form is excluded by a different hypothesis: T(0, q, p) ≡ 0 breaks "T strictly increasing in p" at ξ = 0. H2 does fail for N ∝ ξ², for example. The error only narrows the class, so no claim is widened, but the stated reason is wrong for some members of that row.
3. The part-5 numbers (0.355 and 0.280) have no two-tolerance check. The repository rule says every reported number needs one, and parts 3 and 4 now have it. Part 5 runs at a single rtol of 1e-11, edge threshold 1e-12. Cross-check: the wake's b/y_½ = 2.26739 matches Schlichting's (1 − η^{3/2})² profile (I re-derived η_½ = 0.4411). The numbers are informational only (see c).
4. Part 3 is unchanged. Its random members are still all separable, N(ξ, f)|p|^m (the docstring and the smooth() code show this), and the intermediate lemma f_j ≥ f_w is still not checked numerically. §9 now says plainly "an error detector for the proof, not a sample spanning C", so fix 7 is met by labelling. A minor slip: §9 says "four Fourier terms", but smooth() also carries a fifth, linear term A[4]·ξ.

Rulings
(a) Fixes.
- Fix 1: done. H1 is stated as a hypothesis, f and p are defined as magnitudes, and the stress sign follows the down-gradient rule. E1 and the proof are consistent, apart from §2 (finding 1).
- Fix 2: done. The members are restricted to N or L continuous, Lipschitz in f and bounded below (including at ξ = 0), plus powers N pᵐ. H2 is the exact composite Lipschitz condition the proof uses: uniqueness of the wake solution, and L with c = S_w in both directions. I re-checked that each listed member family satisfies H2, and that the strict inequality and the monotonicity follow from T strictly increasing with T(·, ·, 0) = 0.
- Fix 3: done. The edge-width forms (Prandtl 1942, Schlichting) are listed as outside C.
- Fix 4: done. "0.57" is replaced by 0.55 (the row edge) and 0.545, and the paragraph is marked as context pending D46 and not used in the proof.
- Fix 5: done. The wording is now "numerically approached", with two tolerances.
- Fix 6: done. S:wake_march is named as not covered.
- Fix 7: done by labelling (finding 4).
(b) The rewording introduced no new error in the theorem, the proof or the corollary, and widened no claim. Finding 2 is a narrowing.
(c) Part 5 is labelled outside C in the log, the docstring, the table and §9. It is not cited in the theorem or the corollary. "At one β" is honest: one shared β cancels from the ratio, so the numbers are β-independent. The computation is consistent: S ∝ β²(b/y_½)².
(d) Part 4 now re-solves at rtol 1e-9 and 1e-7. Ratio changes are 3.4e-7 to 2.9e-6, well under 2%. This is a solver-tolerance check, which suits adaptive shooting. It supports "approached", not a proof of sharpness, and the entry claims no more than that.

What I ran: `tools/verify_logs.py --jobs 2 validation/turbmom_d45_class_bound.py` in the worktree at ba17a63, with OMP_NUM_THREADS=1: OK. I also diffed the script and log between 50331cc and ba17a63.

WHAT THE RESULT MAY CLAIM: For every T in C (H1, H2, continuity, strict monotonicity in p), 1/4 < S_w/S_j < 1/2 and 1/4 < S_w/S_r < 1/2 strictly, for any constants. Therefore no member passes S:plane_wake together with S:plane_jet or S:round_jet, and every member fails ratio:wake_jet, under benchmark v3 bands. There are no calibrated constants. The margins are 9% (plane jet) and 18% (round jet).

WHAT IT MAY NOT CLAIM: Anything about rules built on an edge width or a profile functional, or about transported, non-local or advection-sensing rules (R61 included). Part 5 is one illustrative form, not a theorem about edge-width rules. It may also not claim:
- S:wake_march, the mixing layers or the wall jet;
- a proved sharp ½, or any sharpness at ¼;
- any support from D46;
- the "impossibility result" status before the second-opinion judge from a different model family, which the entry itself marks pending.

NOT CHECKED: D46 (by instruction). Steps that report 1 verified and the text has not changed: E3, E2, the round-jet case and the bands. The wildcard sketch. Schlichting's jet edge ratios b/y_½ 2.531 and 2.770 against the published solutions. I compared the text only against what I read in the worktree.

Files: /tmp/claude-0/s/755704392552/scratchpad/wt_d45/reports/turbmom_derivations.md (D45, line 3952 onward), /tmp/claude-0/s/755704392552/scratchpad/wt_d45/validation/turbmom_d45_class_bound.py and .log, /home/user/transition-research/reports/turbmom_ops/judge/D45_derivation.md.
```
