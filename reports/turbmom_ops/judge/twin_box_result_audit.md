JUDGE REPORT  mode=AUDIT  item=push/twin-box (sign twins)  commit=56a288f (program 8b430a8)  (Fabrice, 2026-12-26)
**VERDICT: UPHELD WITH LIMITS.** The words "A no decision, B small here, joint no decision" follow from the printed numbers and the frozen rules. Four sentences around them say too much and must change (K1 to K4).

## 1. Same program, one run?
- ec736ca to 8b430a8: code changes are C1, C2, C3 as the gate wrote them, and the count line in `checks.py`. In `seeds.txt` only the draws of runs 5-12, 32-35, 44, 45 changed. `kernel.c` is untouched. Program folder identical at 8b430a8 and 56a288f.
- The five hashes in run.log equal those of the committed files. I regenerated `seeds.txt`: same page. 888 records, in the program's own order, no hash twice, no FAIL. The checks printed in the run equal the committed `checks.log`.
- One launch line (05:25:38, mode fresh, exit 0), 2 minutes after the gate was committed. No sign of a second run or of a choice after a number. Files can't exclude an unlogged run.
- [minor] The program README said "One production run, nothing rerun" in 8b430a8, seconds *before* the launch, under a title saying "no production run yet". It was then a rule, not evidence.

## 2. The words, worked out from the printed numbers (and through `word_a`, `word_b`, `joint`; Z entered only as "large enough", as printed)
| Step | Finding |
|---|---|
| A, which strengths (W3) | Re 4 and 8 count on both nets, Re 16 on neither: two left, so A may have a word |
| A, checks (W5, C2) | renamed -0.016 to 0.022, step at Re 8 -0.025 to 0.013: both pass, C2 not triggered |
| A, "matter" | needs intervals beyond 0.10; the highest end is 0.066: no |
| A, "small" | needs all four inside +-0.05; Re 4 is (0.046, 0.043), Re 8 isn't (0.066, 0.059): no |
| A | **no decision** (nets differ by 0.002 and 0.013, so that rule plays no part) |
| B (W2) | Y inside +-0.10 on both nets, Z yes, -uv above 0, put-back, step -0.030 to 0.026, budget: all pass: **small here** |
| Joint (W3) | "small" needs both: **no decision** |
**"Small" in B is earned as defined.** W4's intervals fit the printed scatter roughly; they can't be recomputed, since the records are sealed.

## 3. Findings
1. **[limits] "So in box A the signs do have an effect": not as a conclusion.** The plan bars "nearly", not the printing of an interval that leaves out zero, and all four counting intervals do so clearly. But "is it zero?" was no question of the plan, and "no decision" changes nothing. It may stay only as an unmarked observation about this one reading. See K1.
2. **[limits] The lab book names a cause.** "Ring signs do something" goes against W7 and against the report's own list: rings can't be told from carrying by swirls of nearly like size. See K2.
3. **[limits] "The effect in box A falls between the lines" is false** and sounds like "nearly". At Re 4 both intervals lie inside 0.05; at Re 8 both cross 0.05. See K2.
4. **[limits] X's meaning is too wide.** "Act like a change of all couplings" holds for one number only: the viscous loss in the unstirred waves. The slope is an average over factors 0.8 to 1.25, so exp(X) is a first-order equivalent. It isn't the change of the loss, and nothing shows the twin acts like a stronger-coupled flow otherwise. The formula in the book is right. See K1.
5. **[limits] B: "-uv changes by about 1%" is too strong.** Both intervals hold 0. Y and X also have different units: Y is a change of -uv, X of coupling. Printed is only that B's sensitivity is over 0.25, so a Y of 0.01 could stand for up to 0.04 in coupling, the size of A's X, and Y's upper end 0.023 for up to 0.09.
   So B doesn't show that signs matter less in shear than in A. The report also leaves out the plan's rival "put-back cuts memory", which pushes Y to 0. "Small" can't exclude it. See K3.
6. **[limits] "No sign that broken carrying makes the effect"** rests on Re 8 only and has no mark (W3). Guarded signs protect only carriers at most 0.71 times as long in wave number, so carrying by nearly like-sized swirls is in both twins. See K4.
7. **[limits] "Random signs on trios" in A are tied, guarded signs:** under half of the rings change (45%, 44%), and one coin sets 1366 of 4086 free trios on net 2. The page doesn't say so.
8. **[minor] "Renamed twin gives zero"** was run on net 1, Re 8 only, and must be zero by exact symmetry. It tests the program, not the fluid. The step check, too, was on net 1 only and not at Re 4, one of the two strengths that count.
9. **[minor] The book lacks W7's "always said"**; the report has it word for word. "Bit for bit" for form 1c means 12 steps, net 1, two sign draws.
10. **[minor] No baseline:** no squares-only form was run beside it, and W8 forbids it for B. So nothing here scores any form.

## 4. Corrections, exact wording
- **K1** (report: box A bullet, and first bullet of "Read against the plan's rivals"): "Box A: no decision. With guarded random signs, the loss in the unstirred waves differs from the true run by as much as multiplying all true couplings by exp(X) would change it, to first order; X is +0.034 to +0.055 at the four points that count. Their intervals leave out zero. The plan attached no word to that; it describes this one reading in this box and decides nothing."
- **K2** (book, "Broke on" and first line of "Taught"): "No word in box A: at Re 4 both intervals lie inside 0.05, at Re 8 both reach past it, none reaches 0.10." and "In box A the guarded sign change moved the loss in the unstirred waves measurably (unmarked, cause unknown). The twin hands down more, the reverse of the plan's guess."
- **K3** (report box B, and book): "Small here, as the plan defines it: no change of -uv was measured, Y = +0.01 with 0 inside both intervals and no end beyond 0.023. Y isn't in units of coupling and can't be set beside X. Put-back ends a trio's life after about 6 time units, which may itself push Y to 0."
- **K4** (third bullet of the rivals, and book): "Plain and guarded signs gave no measurable difference at Re 8, the only strength compared; no mark. Carrying by swirls of nearly like size is in both and stays a possible cause."
- Both pages: add W7's "always said" to the book; status line "Judged: upheld with limits (Fabrice)".

## 5. What may be said
- **Box A:** "In a small computed box of stirred swirls of similar size, randomly reversing the sign of the exchange within groups of three gave no decision: by limits fixed beforehand, the change in the energy handed to the unstirred swirls was neither large enough to count as 'they matter' nor surely small enough to count as 'small'."
- **Box B:** "In the same kind of box with a weak steady shear, such sign changes left the momentum transport the same within about 3 per cent, which the plan calls small; this holds for one shear, one strength and swirls whose history is cut short by the method."
- **Both:** "Taken together the test gives no decision on whether an equation that can't see these signs loses something important."
**May not be said:** nearly either word; "signs matter" or "signs don't matter"; that shear removes the effect; that rings are the cause; that X is a correction factor or an error of any form; that strangers are proved or excluded; anything on form 1c, squares-only forms, real flows, walls, long carriers or a long range of sizes.
**For an idea team: nothing about the physics.** No form, number, direction or preference may be taken from it, B's "small" included: W7's consequences of "small" need the joint word. Even "matter" wouldn't have shown that a squares-only rule misses the true run (claim 8 of the no-go judgement). Lessons of method may be used: a sign must follow the moving trio; test a check's power before the run.

## 6. W8, C3 and the book
**Nothing forbidden is printed.** B's budget has no size; no h, D, Z, slope, energy or stress. "Hands down more" is only the sign of X at strengths that count. **The book is true except for K2 to K4**; its status "unjudged" is now out of date.

**NOT CHECKED:** the sealed records (not opened, not looked for), so X, Y and intervals aren't recomputed; the checks and the run weren't repeated here (`checks.py` was rerun by Casilda at ec736ca); the go file; the owner's own words (only `push_12_26.md`, which names box B as the exception); "made-up numbers showed it in a minute".
