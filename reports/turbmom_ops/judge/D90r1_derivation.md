JUDGE REPORT  mode=DERIVATION  item=D90 revision 1, fully rough walls  commit=7ea3dd99
VERDICT: SOUND WITH LIMITS, and it holds for 47a48178.
The fully rough form follows from its assumptions. It has a validity window, and its prediction does not test it.

**Diff to 47a48178:** the entry changes only in the "no source" sentence. Prediction, claims and `src/` are unchanged. The page also gained a paragraph rejecting a ribbed channel. `rough_drag_balance.md` was not judged.
All eight `turbmom_rough_*` scripts reproduce at 7ea3dd99.

**FINDINGS**

1. **decides scope. R4 (your Q2).** This is a validity window, not a per-flow switch: no constant or formula changes between flows.
   - Whether a wall gets a form rests on the source calling it "fully rough". That is a label, which R4 does not allow. R10 is not met either.
   - The code has no guard: it returns 0.57 at k_s+ 5 and 4.03 at 20.
   - Two readers can therefore differ on what decides: the source's word, or the benchmark's row class. The freeze must name one.
   - Under SPEC section 9 it may still enter a version 2 and be scored. A flow without a form is "cannot run" and counts as failed. That version cannot be a full pass or claim R4.

2. **limits. B_s = 8.5 (Q1).** Your ruling is right in substance, but incomplete.
   - SPEC says no constant is "chosen on" a flow outside the list without the owner. The exception must be written into SPEC section 9 under your delegated authority. Rule 3 also needs a registry label; I found none.
   - The calibration set is too small. The two Yang channel rows take k_s from a fit to Nikuradse's asymptote. The benchmark's note N2 marks them "cal" for k-ω and SST for that reason. The same standard makes **all seven rows calibration** here, not five.

3. **limits. E90r.2 is not fully exact.** It assumes a log law with one κ on smooth and rough walls. Meyer reports that the rough slope varies. With the rule's own κ and B0 inserted, it is a statement about the rule.

4. **limits. Prediction (Q3).** It can fail in principle, but not at present, since no source exists.
   - A miss would not single out this form, and a pass would not support it. The entry says so.
   - The band arithmetic is right. The band is honest as disclosed, but not a full uncertainty: the 0.2 u_τ has no basis, and the entry itself works through 0.5. Zero stress at the velocity maximum and A134 are left out.
   - "More than the B_s band" is true only for the one-sided error (3% against 1.6 to 1.7%). The shared error (1.0 to 1.3%) is smaller.

5. **limits. S-ROUGH-B (Q4).** Applied as committed: the plan is unchanged since 123cde5, and so are the cube function, the factor range and the 0.3 line. The failure stands.
   - One statement is wrong: "only the input law was tested". The compared number comes from the channel solver, so it includes the form's own shortfall: −0.08 at C06 to −0.46 at C36.
   - Own check without the channel: sand still fails (largest residual 0.64), and so do all four rivals. So A137 is the broken assumption.
   - That the fully rough definition is untouched is correct. That the *form* is untouched is not shown: at C36 the formula gives 6.65, the channel about 6.2, the source 6.7. The origin of that k_s is unknown, so this is a warning, not a refutation.

6. **limits. Register.** `versions.md` at 7ea3dd99 has no line for S-ROUGH-A (20) or S-ROUGH-B (55, plus 30 proposed). SPEC wants each line in before the next screen.

7. **minor.** `D90r1.json` gives its source as `#D90`, the old entry.

**The four weak points it names** (not distinguished from rivals, R9 not met, no test source, transition open) are stated fairly.

WHAT IT MAY CLAIM: given k_s, a zero plane and a wall declared fully rough, a defined form with one imported constant, in two agreeing codes.
WHAT IT MAY NOT CLAIM: R4, R9 or R10 met; any of the seven rows as prediction; support from P90r or from friction data; that S-ROUGH-B leaves the form untested.
STILL OWED BEFORE SCORING: the prediction for the seven rows (SPEC, Entry) and a GATE.
NOT CHECKED: any scored row or score; the cube table against the paper; Ligrani & Moffat, Afzal and Rotta at first hand; the 47a48178 drag-balance script; the second code line by line.



---

JUDGE REPORT  mode=GATE  item=SPEC section 9, imported rough-wall constant  commit=92614f8
VERDICT: NOT TESTABLE as worded; FROZEN WITH LIMITS with the text below verbatim.

1. **decides.** "Today these are the seven" contradicts its own test: the six transitional rows' k_s rests on the same line, and `rows_f7_f5t.json` already marks them "cal" for k-ω.
2. **limits.** "No other number" leaves functions and choices open.
3. **limits.** Off-row walls have no row class.
4. Version 1 and the reference models: unchanged, now stated.

> One exception, from version 2 on (coordinator, under the owner's authority, 2026-12-22): a version may import B_s = 8.5, which defines k_s: one value for every wall, labelled imported and counted. No other number, function or choice may come from rough-wall data. All 13 roughness rows are then calibration rows of that version. A fully rough form applies to rows with flow `rough_wall` only; `rough_wall_transitional` rows without their own form are "cannot run". A version needing this declaration has a validity window and is never a full pass. Version 1 and the reference models are unaffected.

NOT CHECKED: scores.



---

JUDGE REPORT  mode=DERIVATION  item=D90 revision 2, fully rough walls  commit=87bbeda0
VERDICT: SOUND WITH LIMITS
The algebra, the force balance and the two codes hold. The stated reason for the change is incomplete: it needs a second assumption about the zero plane, which the entry does not list. Findings 1 and 2 must be corrected in the text before a freeze.

All 12 `turbmom_rough_*` check scripts I ran reproduce. "Own check" is mine, on off-row cases only.

**FINDINGS**

1. **decides. Is the change earned by the definition of k_s alone (points 1 and 4)? No.**
   - k_s is defined far above the elements. There revision 1's error δ/(κy) vanishes, so revision 1 does not contradict that definition.
   - In a constant-stress layer, revision 1 *is* revision 2 with the zero plane moved down by δ. The two differ in where the log law starts, not in k_s.
   - Revision 2 follows only if the supplied zero plane **is the log law's origin**.
   - The entry does use one plane for both jobs: section 2 makes it the plane where the stress is τ_w, and E90s.1 makes it the log origin. It is **not listed as an assumption**. Section 8 mentions only an error in the plane.
   - The helper's later page (2da180bb) says the force balance fixes the mean height for τ_w and does not show it to be the log origin. So this is a real closure assumption.

2. **limits. "Agrees with the definition of k_s at every height above δ" is false.** Own check, constant stress, U⁺ minus the defining law:

   | k_s⁺ | at y = δ | at 3δ | at y = k_s | revision 1 at y = k_s |
   |---|---|---|---|---|
   | 100 | −2.58 | −0.43 | +0.02 | +0.24 |
   | 300 | −1.22 | −0.08 | +0.01 | +0.14 |

   Just above δ the smooth wall's viscous and damped layer remains. The agreement starts at about y = k_s. E90s.2, "in the log layer", is right.

3. **limits. C36.** The exposure is disclosed fairly, and C36 may not be quoted as support. The choice rests on finding 1's assumption plus simplicity, not on proof.

4. **limits. Withdraw revision 1 (point 2)?** Supersede it; do not call it refuted. Its judged record stays. Only one form may enter a version, and it must be fixed before any prediction for the seven rows is made. "Contradicts the definition of k_s" should not stand.

5. **Momentum (point 3): correct.** I re-derived the balance for channel, pipe, annulus and Couette flow; the pipe and annulus residuals are zero to rounding. My own quadrature of a rough pipe returns the bulk velocity to 10⁻⁸. The slope jump at δ means a concentrated force τ(δ) there. That is an idealisation, not a missing force, and A135′ says so.

6. **limits. Sensitivity to the zero plane (point 4).** The formula, error/(κy), is right. The size is understated.
   - δ is only 0.05 to 0.13 k_s in the cases I checked. A plane error of 0.1 k_s has about the same effect as the whole change between revisions: 0.10 against 0.12 at Re_τ 600, k_s⁺ 57.
   - So data cannot choose between them unless the plane is known better than that.

7. **limits. Not said:** above δ, revision 2 is the smooth profile minus a constant. That is nearly the "slip" rival of S-ROUGH-A. Roughness no longer changes the length at all.

8. **Your seven-findings question (point 5).** Six are met: validity window, 13 calibration rows and registry draft, Aκ, band wording, the S-ROUGH-B statement, and the claims source. **Not met: the register.** `versions.md` on this branch has no line for S-ROUGH-A or B, nor for the new channel solves of two forms.

9. **SPEC exception (point 6): respected.** One constant, all 13 rows calibration, declaration by row class.
   - Limit: "no choice may come from rough-wall data" holds only while the reason is finding 1's assumption and not C36.
   - Minor: the code's guard is skipped when any other law function is passed in.

10. **limits. Prediction.** It is unchanged in substance. It differs by 0.0003 from revision 1, so it tests neither. The entry says this.

WHAT IT MAY CLAIM: given k_s, a wall of class `rough_wall`, and a zero plane that is both the τ_w plane and the log origin, a defined form with one imported constant, matching the k_s law from about y = k_s upward.
WHAT IT MAY NOT CLAIM: that the definition of k_s alone requires it; that revision 1 is refuted; support from C36; R4, R9 or R10 met; any roughness row as a prediction.
STILL OWED: the seven-row prediction and a GATE.
NOT CHECKED: any row or score; which plane each row's source uses, for the pipes and for Yang's d = 0.092 H; the rest of 2da180bb; the second code line by line.



---

JUDGE REPORT  mode=DERIVATION  item=D90 revision 2, check of the prior-art claim (8342310)  commit=87bbeda0
VERDICT: unchanged, SOUND WITH LIMITS. The shortfall does not apply to this form. The "origin moved" statement is right, with the wording in item 2.

**1. The shortfall: you are right, it does not arise.** The agent's arithmetic is correct, but for another form, with δ fixed at k_s/30. The entry solves U₀⁺(δ⁺) = ln(k_s⁺)/κ + B₀ − B_s for δ at each k_s⁺, so the input comes back by construction. My own check, constant stress:

| k_s⁺ | ΔU⁺, fixed δ = k_s/30 | ΔU⁺, entry | input | entry's δ/k_s |
|---|---|---|---|---|
| 70 | 2.33 | 7.15 | 7.15 | 0.113 |
| 300 | 8.41 | 10.78 | 10.78 | 0.054 |
| 1000 | 13.53 | 13.78 | 13.78 | 0.036 |
| 3000 | 16.56 | 16.52 | 16.52 | 0.033 |

- In the entry, k_s/30.2 is only the limit at large k_s⁺ (D90s.1). The report took that limit as the rule.
- What the entry does lose is small and stated in D90s.3: 0.027 at Re_τ 600, k_s⁺ 57.
- Because ΔU⁺ is put in, recovering it is not evidence for the form.

**2. "Revision 2 = revision 1 with the origin moved": right.**
- Exact in a constant-stress layer: revision 1 at height y equals revision 2 at height y + δ.
- In a channel, a no-slip wall placed at δ with length l(y + δ) and the stress of the true position reproduces revision 2 to 10⁻¹³ (my check). This is an identity, not an approximation.
- Against revision 1 itself, whose stress is counted from its own wall, a difference of order δ/h remains: 0.023 u_τ at Re_τ 600, k_s⁺ 57 and 0.013 at Re_τ 3000, k_s⁺ 300, over 0.2 to 0.3 h. Compared at the same height without the move, they differ by 0.099 and 0.043.

**Consequences**
- This confirms finding 1 of my report: the choice between the revisions is a choice of zero plane, not a consequence of k_s.
- It supports the entry's "nothing here is new". The form belongs to Rotta's family. What differs is only how δ is obtained: from the rule's own smooth profile and B_s, not from a fit of δ⁺ to rough-wall data.
- The prior-art report's "Failure" sentence should not be quoted against revision 2. It describes the fixed-δ form.

NOT CHECKED: Rotta or Cebeci & Chang at first hand; the rest of the prior-art report; pipe, annulus and Couette flow for the identity in item 2; any row or score.

