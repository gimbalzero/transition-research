# What does the loss do in version 2.2's first correction? The result (Oddny, 30 December 2026)
**JUDGED: UPHELD WITH LIMITS; section 3 as first written NOT UPHELD** (Svanhvit, [report](../../judge/v9_loss_audit.md)); corrected as asked, section 6. Plan: [loss_lines.md](loss_lines.md), gated. Numbers: [loss.log.txt](loss.log.txt), read by [loss_read.py.txt](loss_read.py.txt), output [loss_read.log.txt](loss_read.log.txt); [loss_free.py.txt](loss_free.py.txt) and its [log](loss_free.log.txt), written after the numbers. *loss.log.txt is put together:* the first runs ([loss_first_nan.log.txt](loss_first_nan.log.txt)) with D taken from the repeated ones ([loss_D.log.txt](loss_D.log.txt)) by [loss_merge.py.txt](loss_merge.py.txt). 1.21 core hours here, about 2.4 of Ada's 3 in all. Not read: what versions 3 and 2.2 find in exact runs.

**In short.** By the lines: **not decided.** Four cells read "the rest", three aren't settled, one has no loss part. *Free of the choice of an equal loss, but not of where D is put:* in the two C lines D, the piece 2.2 drops in C = G R, is 6 to 26% of 2.2's miss and changes it by -10 to +14%; in all three memories it is 10 to 124% and changes it by -30 to +92%. **In neither way does it remove more than 30% of the miss in these cells.** What does cause the miss isn't known, and these numbers can't tell it.

## 1. By the lines (n = 8; lengths in parts of |P|)
| trio | energy | 2.2's miss | at equal losses | loss part | D | everything else | word |
|---|---|---|---|---|---|---|---|
| 1 | U1 | .028 | .043 | .036 | .002 | .034 | the rest |
| | U2 | .014 | .034 | .020 | .004 | .022 | *not settled* |
| 2 | U1 | .279 | .834 | .555 | .017 | .572 | the rest |
| | U2 | .020 | .016 | .004 | .003 | .007 | *not settled* |
| 3 | U1 | .918 | .265 | .652 | .053 | .695 | the rest |
| | U2 | .021 | .016 | .035 | .003 | .036 | the rest |
| 4 | U1 | .226 | .212 | .014 | .019 | .005 | *no loss part* |
| | U2 | .044 | .044 | .001 | .005 | .004 | *not settled* |

"The rest" needed six. *Not settled:* the equal-loss miss still moves by 2 to 25% from radius 5 to 6; in 2 U2 and 4 U2 the k² crowd alone also breaks the 3% line, since the loss part there is so small. Measured by 2.2's own miss, the k² miss moves by 1.4% at most and D by .02%.
*At half and twice the mean loss* fifteen of the sixteen words are "the rest", one "both" (1, U2); not tested for settling. *D in all three memories instead:* 2.2's miss gets smaller in trios 1 U2 and 4 and larger in the other five, and only one cell's word stays "the rest"; all together still not decided.

**The first reading failed:** D overflowed in trios 1 to 3 (lines, section 7). It was mended and run again after I had seen trio 4 and the misses, but not D in the others. Trio 4 came out identical.

## 2. Free of the equal loss, D in the two C lines
| trio | energy | D / miss | miss with D put in / miss |
|---|---|---|---|
| 1 | U1, U2 | .09, .26 | 1.04, 1.03 |
| 2 | U1, U2 | .06, .14 | .94, 1.14 |
| 3 | U1, U2 | .06, .15 | 1.05, 1.04 |
| 4 | U1, U2 | .09, .10 | .91, .90 |

No line was written for this table; it was announced as a report. *The judge's wider look* (after the fact, no radius test): in the C lines D / miss is .02 to .26 over trios 1 to 6 and two losses, 24 cells. In all three memories, trios 5 and 6 with loss k² keep only .31, .13, .35 and .45 of the miss. **So where D belongs matters, and there C = G R isn't cleared.** My reason for the C lines (each term is one answer times two averages) is a reason, not a proof.

## 3. After the numbers: what the loss does to both misses
At the same first-order transfer P, from the trio-mean loss alike for all to k² (parts of |P|):

| trio | energy | pairs' miss | 2.2's miss |
|---|---|---|---|
| 1 | U1 | .082 -> .018 | .043 -> .028 |
| | U2 | .043 -> .018 | *.034 -> .014* |
| 2 | U1 | .615 -> .039 | .834 -> .279 |
| | U2 | .070 -> .014 | *.016 -> .020* |
| 3 | U1 | .311 -> .814 | .265 -> .918 |
| | U2 | .033 -> .060 | .016 -> .021 |
| 4 | U1 | .078 -> .171 | .212 -> .226 |
| | U2 | .007 -> .010 | *.044 -> .044* |

*(Italic: 2.2's equal-loss value isn't settled in radius; the pairs' equal-loss values of 1 U2, 2 U2 and 4 U2 move by 4, 5 and 13%.)* **2.2's miss over the pairs' rises in four cells (one unsettled), stays in one, falls in three. No pattern by likeness of wave sizes.** That ratio doesn't hang on the equal loss; whether a miss by itself shrinks or grows does.
*Withdrawn:* that in trios of like-sized waves 2.2's help goes because the pairs' miss shrinks. 1 U2 is a tie, in 2 U1 there was no help to lose, and trio 4, the most alike, goes the other way.

## 4. What may be said (the judge's wording)
1. By the fixed lines, with D in the two C lines and the trio's mean as the equal loss: not decided (four the rest, three not settled, one without loss part).
2. Trios 1 to 4, U1 and U2, given energies, no shear, loss k², first order beyond pairs: put in the two C lines, D is 6 to 26% of 2.2's miss and changes it by -10 to +14%. Put in all three memories it is 10 to 124% and changes it by -30 to +92%. In neither placing does it remove more than 30% of the miss.
3. Which other assumption breaks is not told, and these numbers cannot tell it. "Everything else" is one subtraction; its parts (answers multiplied, Gaussian source, foursomes at the start, viscous terms on paths) aren't computed one by one.
4. D overflowed in the first run; the function was rewritten in an equal form and D alone run again, after the misses and trio 4 had been seen.
5. Two-time averages on paths agree with G R + D at this order within 2.2 standard errors (26 waves, by draws).

**Safe to pass on:** *On paper only, at the first order beyond pairs with no shear and given energies, for four test trios with loss k², adding the piece of the two-time average that 2.2 drops removes at most 30% of its miss in either of two ways of putting it in, and what does cause the miss is not known.*

**Not:** that D is small wherever it is put; that C = G R is cleared in general or on other trios; which assumption fails; real strength, shear, walls, whole waves.

## 5. What I expected
"The rest": in four cells, not six.

## 6. What the judge changed
*Not upheld:* section 3's reading that the pairs' miss is what shrinks. *Narrowed:* "C = G R isn't what makes 2.2 miss here" and "holds without any choice": it hangs on where D is put. *Added:* the wider look, the merge and the free table's program, the unsettled values of the pairs.

## 7. Entry for the lab book (Ada enters it)
*Question.* With unequal losses 2.2's first correction misses; which line of its derivation does it? *Reasoning.* Exact two-time averages on paths are C = G R + D; D needs unequal losses and is known in closed form. Put it in and see what is left. *Outcome.* Judged, with limits: not decided by the lines; D removes at most 30% of the miss on four trios, whichever of two ways it goes in. *What broke:* the plan to name one line: all but D is one subtraction. *What it taught:* a dropped piece has to be put back where the exact expansion has it, and 2.2's product form doesn't say where. *Left open:* the other four assumptions one by one; where D belongs.
