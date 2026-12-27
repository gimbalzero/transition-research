JUDGE REPORT  mode=GATE (short check)  item=push/fast-sum/follow/amendment2.md, along.py, class Step  commit=007ed43d  (Gawain, 2026-12-26)
**VERDICT: FROZEN WITH CONDITIONS.** The path gets past a turning of E, and the program does what the page says but for one rider. **The run may start once conditions A to E are committed, with word tests for A and B; no new ruling is needed.**

## Does it pass the turning? Yes, on my flow
Rebuilt right: same operator as mine. Their curve, read at my q, gives my E to 0.03% at all ten points compared. Largest E on it: 4.15 (c = 9), 5.50 (c = 12); mine about 4.1 and 5.5. Five kept states beyond it for c = 9, four for c = 12, no jump, then the guard, as the page says.

## My conditions 1 to 7
| | Text | Code |
|---|---|---|
| 1, 2, 3, 4, 6, 7 | word for word | met; words 15 of 15 replayed. In a closer look jumps aren't tested (minor) |
| 5 | word for word | **not quite:** the rider "reached through states that aren't form 1c's" looks at the two neighbours only, not at the way. Condition A |

## What is new and open
1. [decides] **Rider missing** when averages were negative earlier on the path, the likeliest place being q < 0 before a second return. The count is printed, the sentence lacks it.
2. [decides] **Doubling back** can't happen within a step: the new state must lie forward along the last direction. Over two or more sharp steps it can, and nothing looks for it. A path that ran back would cross the same zero again and call it "return 2". I saw no case of it. Condition B.
3. [decides] **"No return" has no repeats in the table,** though the page asks for them, and a near miss within the error of the ages can't be called a miss. Condition C.
4. [limits] **The length's measure is sound:** no unit in it, renewed at every step. But few large motions rule |R|, so a change in weak waves goes unseen. A dip of q that begins and ends inside one step is seen by no closer look: "saw no return" is the right wording.
5. [limits] **Step control works but is dear at sharp turnings.** I put a hidden stirring near the largest E at c = 9 (`t/x54.log`). The first zero was found (E = 3.566, between its neighbours). Then the step fell from 0.19 to 0.012 near the smallest q, with five failed solves for two kept states; my time ended before the second zero. That case misses the line "work against loss" only because the hand-made shear breaks the energy budget. So a settled return on shear remains untested.
6. [limits] If E turns between the two states around a zero, the program often can't know it yet, and says "no answer there". Safe.

## Barnaby's age-step error
It was measured on another small flow (fixed mean flow): 0.7% and 3.3% for even steps, 1.6% for ages by ratio. **The solver's lines stay:** they say how well the equations on the given ages are solved. **The words are touched:** a zero "to 1e-4" is exact for those ages only, and shallow zeros or near misses can come from the ages. On the shear flow (c = 9, q = 0.1 to 3) plan.md's ages and "fine" agree to 0.1% in E, <uv>, shape and q. At Re_tau 150 the size is unknown, so the "fine" repeat decides, and the 5% line is no proof of convergence. The amendment doesn't mention any of this: condition D.

## Conditions
**A.** "The rider 'reached through states that aren't form 1c's' is given when ANY state of the path before the return, closer looks included, is beyond the line for negative averages."
**B.** "A return whose energy and largest <uv> are both within 1% of an earlier one is the same state: the word is 'the path doubled back', it isn't counted, and the run ends."
**C.** "'This program saw no return ...' needs the same word from all repeats. If the smallest |q| at a turning is below 5% of the supply there, the sentence adds: 'it came within x% of zero, which the ages or the net could decide'. The same is said of two returns with no |q| above 5% of the supply between them. Before the repeats: 'one net saw no return; not repeated'."
**D.** "Every number at a return is given with its change under ages 'fine', once that is run; until then with 'error of the ages not known'. Agreement within 5% is called agreement, not convergence."
**E. Cost and stop:** "Net A stops at a sixth halving, 150 states, 12 hours of running, or 27 December 07:30 UTC, whichever comes first; the last two are 'not finished', with the last kept E and q. State saved after every solve. It is started once. Repeats start only after net A's word, each on its own machine, and none after a stop by the guard."
The page's 3 to 8 hours leave out failed solves: search 5 took 3 to 10 minutes a solve in only one or two rounds, and a failed one may use 25.

**What may be said:** amendment2.md, section 4, with A to D. After a stop, a jump or the clock: "no answer".
NOT CHECKED: anything at Re_tau 150; where the guard stops (dropped); the closer look, resume and near miss by replay (logs read); negative averages in a real case; net B1. The 5%, 1% and 12 hours are my choices.
