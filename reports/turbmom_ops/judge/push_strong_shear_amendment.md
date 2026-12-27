JUDGE REPORT  mode=GATE (amendment)  item=push/strong-shear-test/  commit=1ff1e364  (Osgood)

**VERDICT: a word is still possible against the saved draws, by the fixed rule below and no other.** Until then: NO DECISION. "Dead" printed by the first reading is void.

**What I have seen.** The main reading at cut 5 in full (E .60 to .66 and .64 to .72 to 2 tau0; .26 to .32 to 1.5 tau0), S = 0, net, half step, known answers, status page, programs. Not opened: `cuts.log`, C3, C1. So this rule comes from someone who knows what cut 5 says. It is stricter than the frozen line and moves no line.

## 1. May a wider cut give a word?
Yes. The exact draws are fixed, passed their checks and stay as they are. The form has nothing to choose except how finely it is solved, and the plan asked for a settled solve. A fresh setting isn't needed. What would spoil it is choosing the cut by its result; so there is one reading cut, named now.

## 2. The rule, in exact words
1. "Same saved draws, `form.c`, setting, lines. Cuts 6, 7, 8, 9 and 10 are all solved at 48 ages for both partner averages and all are printed. **The word is read at cut 10 only.** Smaller cuts give no word, whatever they show. 10 is the exact program's own set of waves."
2. "Settled means, over the exact peak, for both averages, as largest stretch of the difference over **all** ages from 0 to 2 tau0: 8 to 9 <= .05; 9 to 10 <= .05; at cut 10, 80 against 48 ages <= .05; at cut 10, waves beyond moving linearly against waves beyond dead (their G_m = 0 in S and j, h kept) <= .05. All four, or it isn't settled."
3. "E by condition 2, at cut 10 with 80 ages, linear motion beyond, both averages, all ages to 2 tau0. The word must stay the same when E's ends are moved either way by the net error plus the largest of the four numbers in 2. Conditions 3 to 6 and 9 hold unchanged."
4. "Not settled at 10, or not finished there: 'No decision', and it ends there for this setting. No cut beyond 10, no shorter range of ages, no other outer treatment, no single average may give a word. The table by age may be shown."
5. "Beside any word: 'Read at a wider wave cut, by a rule fixed after the reading at cut 5 was known.'"
6. "C1 is read by the same rule with its own form solves, and adds a sentence only."

The two outer treatments err on opposite sides (too alive, dead), so agreement means that what lies beyond doesn't matter. Two small steps alone wouldn't show that. By my timing cut 10 is affordable: about 10 minutes a solve at 80 ages on 4 cores, about 9 GB, so one solve at a time.

## 3. If it doesn't settle
**How the cut behaves where I may look** (form alone, k = (1,0,1), held, 48 ages; `am/cut.py`, `am/cut2.py`). Change of the answer, last age:

| S tau0 | average | cut 5 to 6 | 6 to 7 | linear against dead at 7 |
|---|---|---|---|---|
| 0 (24 ages) | both | .000 | not run | .000 (at 6) |
| 2 | G R | .006 | .002 | .006 |
| 2 | given | .057 | .039 | .048 |

Up to 1.5 tau0 all these are .008 or less from cut 6 on. So shear and late ages bring the trouble, mostly with the average as given; there 24 ages gave 2.7 where 48 gave .03. It is not only a matter of S tau0 = 8.
- **Not a property of the equation by itself.** Earned sentence: "On all waves up to 10, where the exact answer is settled, the form as solved gave no settled answer in this setting." Not: that the equation has no answer, blows up, or fails. That needs an argument or growth with the cut under both outer treatments.
- **No shared truncation.** The exact answer is settled in its own net (24³ to 32³: .034), so the uncut problem is the one to meet. Dropping all pairs that reach beyond the cut looks like "the same on both sides" but isn't: (3) to (8) need carrying to cancel between waves, and a hard edge breaks that. Tried at S tau0 = 2, given average, it reached 33 at cut 7. Don't use it.

## 4. What else the reading program leaves out
1. **Condition 3, second half [decides in general]:** the word must not change when E's ends are moved by the net error. `verdict.py` only drops ages above .15. By hand at cut 5 it would have made no difference (.604 - .034 > .5).
2. **Condition 4:** not computed, only mentioned. By hand it is met: S = 0 upper ends .189 and .128.
3. **Condition 5, C4:** both words are printed, the rule joining them isn't coded. It can cancel only "not killed".
4. **Half step (.01):** in another log, run after the word was printed. Met: 2e-5.
5. **C1:** the queue calls the reading without a net error and prints a "WORD"; C1 has none to give. Its form is solved at cut 5, so it has the same fault.
6. **C3** (no form in it, so the cut doesn't touch it): no net error of its own is applied. Its sentence should survive a shift by the main line's.

Before the word is read, the program must carry 1 to 3 and rule 2, print each check as met or missed, and print no word if one is missed or absent.

## Not checked
The form at S tau0 = 4 or 8 (not run, as told); cuts beyond 7; whether cut 10 will settle; `exact.c` line by line. My 9 GB and 10 minutes are scaled from smaller solves. An 80- or 96-age test beyond cut 5 wasn't done (cut 5, given: 48 against 96 ages .033 and .034). Repository unchanged. Only my own processes were stopped.
