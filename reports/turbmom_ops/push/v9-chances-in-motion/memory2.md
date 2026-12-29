# The examiner of memory: what came out (Oddny, 29 December 2026)
**JUDGED: UPHELD WITH LIMITS; the amendment ACCEPTED** (Jorunn, [report](../../judge/v9_examiner_of_memory_audit.md), whose wordings bind). Corrected below by the report; section 5 lists what I had wrong.

**In short.** Read by its lines the test *stops itself*: with truths from random paths where the ladder hasn't settled, the verdict at R = 4 is "depends on how the energies are held" for 8 of 10 kinds, "can't tell" for 2, "right" for none. *On the ladder alone R = 4 is unexamined:* 3 kinds of 10, all "depends". So this way of asking doesn't say which kinds of trio the pair closure gets wrong.
My guess was wrong too: I expected all right at R = 1, and at R = 4 too much for trios with an unstirred wave and right for the others.
*rho is a ratio of transfers, not a memory time;* nothing here measures how long eddies keep anything.

## 1. Verdicts by the lines
Ten kinds; ways W and A must agree ([read2.log.txt](read2.log.txt) has every kind with its range of rho, chi, trios, triangles and stirrings).

| | right | depends on how held | can't tell | not examined |
|---|---|---|---|---|
| R = 1, with paths | 4: L-s, Sv-s, Ne-s, Nv-s | 4: L-h, Se-s, Ne-h, Nv-h | 2: Se-h, Sv-h | 0 |
| R = 2, with paths | 1: L-s | 7 | 2: Se-h, Sv-h | 0 |
| R = 4, with paths | 0 | 8 | 2: Se-h, Sv-h | 0 |
| R = 1, ladder only | 0 | 3: L-h, Ne-h, Nv-h | 2: Se-h, Sv-h | 5 |
| R = 2, ladder only | 0 | 3: L-h, Ne-h, Nv-h | 2: Se-h, Sv-h | 5 |
| R = 4, ladder only | 0 | 3: L-h, Se-h, Ne-h | 0 | 7 |

**Rows of section 6 that apply.** (1) "Depends" in more than half of the examined kinds, with the paths at R = 2 and 4 and without them at every R: *version 9 stops this way of asking, and says that a closure's trio can't be examined apart from how its pairs live in time.* (2) Without the paths, three kinds of ten are examined at R = 4, fewer than six: strong exchange is then *unexamined*. (3) "Right both ways" at R = 1 with paths: like-sized trios with all legs stirred (L-s, Ne-s, Nv-s) and long trios with uneven losses, all legs stirred (Sv-s), within 10%, and L-s at R = 2 as well; the closure's miss in energies isn't judged by that.
**Close to the bound.** Se-s at R = 1 reads "depends" through one number, 1.107 against 1.1; the judge's new random runs give 1.096 and 1.097. It can't be told apart from "right". Several of the "right" verdicts are within 2% of the bound. At R = 4 the "depends" are not marginal: the largest rho in way A is at least 1.15 in every kind.
**Made-up stirring below zero** (way W): on 28 of 324 waves, in 22 of the 54 cases, all *holes*; lowest -.075.
R = 8 wasn't run.

## 2. The two ways
| 212 trios; closure step .04 | R = 1 (72) | R = 2 (68) | R = 4 (72) |
|---|---|---|---|
| W, made-up white stirring: rho; largest chi | .865 to 1.046; .19 | .823 to 1.065; .24 | .791 to 1.081; .30 |
| A, answer carries the average: rho; largest chi | .917 to 1.168; .21 | .877 to 1.229; .30 | .832 to 1.300; .41 |
| trios with rho within 10% and chi under .1: W / A | 70 / 39 | 66 / 24 | 69 / 18 |

A lies above 1 in 69, 66 and 68 of them, W on both sides. **One trio is off both ways at every R:** the longest one of S, (1,0,0) with two waves of k² 10 and 11, when its slowest wave is unstirred (*holes 1*): at R = 4 rho .82 and .79 in W, .89 and .83 in A, chi .21 to .41, with equal and viscous losses. It is one triangle under one stirring, so by the lines it gives no verdict on a kind. At R = 4 a second is off both ways: *holes 2*, S viscous, trio (0,1,2), rho .88 in W, 1.19 in A.

## 3. Seen beside the lines: no verdict rests on this
- **On its own feet,** given the true stirring and nothing else, the closure's energies are off by at most 2.3% on the 54 nets, and rho lies between .855 and 1.048 (212 trios; largest chi .21). The same long trio is its worst.
- **Could the test have failed?** Thought of after the verdicts, so marked: with *no eddy damping*, answers dying by loss alone, rho is 1.09 to 1.61 at R = 1, 1.17 to 2.00 at R = 2, 1.29 to 2.46 at R = 4 ([bare2.log.txt](bare2.log.txt), all 216 trios). So the test could have failed a closure that leaves the eddies' damping out. It doesn't show that it resolves errors as small as those between W and A.
- **W and A aren't on an equal footing,** which I didn't see when I wrote the lines. The nets are stirred by white noise, and W holds the energies by a constant matrix in the same place, a real white noise only where it isn't below zero; A denies any stirring. That W does well is thus nearly the same fact as the closure doing well on its own feet, not a second one. It gives a *reason to ask again* on other nets with lines of their own; it doesn't lift the stop, and it doesn't make W the right way.

- **Inside the one trio that is off** (looked at after the judge's report, unjudged; [slow2.log.txt](slow2.log.txt)). Waves of k² 1, 10 and 11; the slow one isn't stirred. *The slow wave gets nearly the right energy from it:* .98 to 1.03 of the truth in W, 1.05 to 1.15 in A, .99 to 1.02 on its own feet. *The fault is between the two fast ones:* in truth the wave at 10 pays for everything and the wave at 11 gains a little; the closure makes both pay, in every way, at every R, with both kinds of loss. So rho below 1 there is *not* a slow wave underfed.

## 4. Controls and limits
- *Truth.* 26 nets by the ladder, 28 by random paths. Of those, 27 pass the 3% rule. **One fails** (S, equal losses, *uneven 1*, R = 2: twice the noise is 3.5% on one trio, even with 48000 paths) and its four trios are left out; read in, they change no verdict and widen no range of rho or chi in section 2.
- *Closure.* Step halved moves rho by at most .8% (W), .6% (A); range, starts, last value of G, trio sums far inside their limits. On its own feet the step moves it by up to 1.2%, over the 1% limit on six nets, and one of its four settings (S viscous *holes 2*, R = 4, start 2) gave no answer. No verdict uses that way.
- *Independent check, section 4 of the lines:* paths against ladder at R = 2, *holes 1* on S and *uneven 1* on L: energies within .50% and .62%, transfers within 1.6% and 2.1% (computed by the judge). The second net isn't settled on the ladder, so there it checks no settled value. On *S equal uneven 1*, R = 1, settled, the judge's paths differ from the ladder by up to 4.4% of a trio's length: "agree within the noise" in section 10 was said too strongly.
- *Range* was taken from 9 to 14, not doubled as the lines say; the judge's runs at 18 give the same rho to four figures.
- *Couplings, balances, R = .02:* pass, as in section 10 of the lines. No trio fell under the 5% line.
- *Path truths were run twice:* the first printed no direction matrices. Same seeds, except for three nets, run with more paths ([first runs](memory2_truth_paths_first.log.txt)).
- *Cost:* not metered; at most about 9 core hours by the clock (four cores from 20:58 to 23:08 UTC, and the controls before).
- *Reach:* direct interaction at fixed places, six waves, white stirring, R up to 4. With so few waves nothing here speaks for a real flow, for Kaneda's form or for version 2.2. **No number here may set, choose or mend anything in a form.**

Programs: `memory2`, `closure2`, `examine2`, `read2`, `bare2` (`.py.txt`). Logs: `memory2_exact`, `memory2_truth_paths`, `memory2_closure`, `read2`, `bare2`.

## 5. What I had wrong before the judge
"In short" left out "with paths". I wrote "memory" where my own lines allow only "rho", and drew a statement about memory from the control. I left out the sentence the lines bind me to, L-s at R = 2, the made-up stirring below zero, the independent check, half of my wrong guess, and the first path runs.

## 6. Entry for the lab book (Ada enters it)
*Question.* Given the true energies, which kinds of trio does the pair closure get wrong? *Reasoning.* Pi_t is a push by equal-time averages times how it is kept; hold the averages true and the push cancels. *Outcome.* Judged, with limits: the answer hangs on how the averages are held, by white stirring or by "the answer carries the average". *What broke:* the belief that a trio of a closure can be examined apart from how its pairs live in time. *What it taught.* Outside the lines: given the true stirring alone, the closure's energies are within 2.3% on 54 nets of six waves up to R = 4; without eddy damping the transfers are far too large. *Left open:* in one long trio with a slow unstirred wave the closure shares the payment between the two fast waves wrongly, both ways, at every R.
