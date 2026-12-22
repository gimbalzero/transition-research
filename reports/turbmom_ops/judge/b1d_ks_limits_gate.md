JUDGE REPORT  mode=GATE  item=D90 corrections and k_s limits  commit=15289b6a
VERDICT: Part 1: applied, but fix five items, the first before any merge. Part 2: NOT TESTABLE as a limit ("not yet"). No band changes.

**1. DIFFERENCE CHECK** (both scripts reproduce)

1. **decides.** The rewrite of "No new fitted constant" landed in the wrong entry. `turbmom_derivations.md:9011` is **D72**, a judged entry, which now carries D90's text on 8.5, Colebrook and R9. D90 section 4 still has the bare old sentence. Restore D72.
2. **limits.** Claim D90.P90w lists A135, A136 and B_s as its assumptions. Two textbook log laws need B_s, but not A135 or A136.
3. **minor.** `judge/D90_derivation.md` is cited three times but is not on the branch.
4. **minor.** "The cause is" the shift identity: it gives −0.146 of −0.175, so most of the miss, not all.
5. **minor.** The page now says Hanjalić & Launder 1972 "report" the offset; the label "from memory" was dropped.

The other corrections are true, including M = 129.

**2. GATE on `ks_uncertainty.md`**

1. **Figures.** The arithmetic reproduces, but the inputs are weak.
   - **Grit, 0.36 and 0.43:** both k_s values (about 1.0 and 0.87 S_z) come from the same simulations. My check on the two highest points gives 0.95-0.99 with κ 0.41 and 0.88-0.91 with κ 0.40. The gap is mostly the choice of matching line, not measurement scatter. At k_s+ 13 the source's curve bends: its two segments give 0.27 and 0.45.
   - **Graphite, 0.22 and 0.48:** the 15% is borrowed from grit. Graphite's own points give 1.19-1.23 with κ 0.40, against the stated 4/3, so 8 to 12%. At k_s+ 20 the slope is one-sided; the next segment gives 0.38.
   - **Barros, 0.07 and 0.09:** the source says ±3.8% or ±0.15, *whichever is greater*. For p05 at ΔU+ 5.0 that is 0.19, so 0.09, not 0.07. p15 stands. Both carry one point's uncertainty over to a fitted k_s.
   - All six use the source's slope. A model's response to k_s follows its own slope.
2. **Admissible under SPEC section 5? No.**
   - Part a: no source states a k_s uncertainty.
   - Part b: needs another group and another code or facility.
   - Part c: compares values of the scored quantity. Section 5 takes rounded inputs "at printed digits" and does not count them as c.
   - Coverage: none can be assigned to two readings of one data set.
   - An input part would be a new rule, owed to every row with an uncertain input, not to these six alone.
3. **Add or replace?** Neither now. Section 5 takes the largest part and never sums.
4. **Limits stay:** Barros 0.15 and 0.15; grit 0.3 and 0.3; graphite 0.3 and 0.3.
5. **My earlier ruling, narrowed.** It is still an input uncertainty and not an input error. "Belongs in the limit" was about its kind; this evidence does not support a number.

**SPEC wording, section 13, under "Transitional roughness":**

> **Limits not confirmed: all six transitional rows.** Each row's k_s is an input whose uncertainty no source states, and the limit does not contain it. For grit, one group gives about 1.0 and 0.87 S_z from the same simulations, mainly because the matching line differs. On the source's own curve that is about 0.3 to 0.45 in ΔU⁺, as large as the limit (0.3). For graphite and Barros no second value exists. A pass or a miss on these rows is quoted with this sentence, and a miss by less than 0.45 on a grit row is not evidence against a model's transition. Status and count are unchanged. This holds for every model.

WHAT THE PAGE MAY CLAIM: k_s is uncertain by an amount comparable with the limit on the grit rows.
WHAT IT MAY NOT CLAIM: a measured spread, a 95% figure, or any graphite or Barros figure as a source's value.
NOT CHECKED: a section 13 list titled "limits not confirmed" (I found none in SPEC at this commit); the two G24 rows' fitted k_s; `check_repo.py`; any model result.
