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

