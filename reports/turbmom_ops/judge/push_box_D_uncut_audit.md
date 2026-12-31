JUDGE REPORT  mode=AUDIT  item="form 1c without its cut on box D" (`push/exact-check/uncut.md`)  commit=cf77108  (Ermengard)
**VERDICT: UPHELD WITH LIMITS.** The six sentences follow from the log and N1 to N8 are met. The limit: r and d moving little doesn't show that the exchange moves little.

## Findings
1. **[limits] Small in r and d isn't small in the exchange.** Both measure N against the *exact* side; two changes can offset. For the whole matrix (a true length) the printed r and d, 1.378 / 0.662 with the cut and 1.299 / 0.576 without, allow a change of the exchange itself anywhere from 6 to 70% of form 1c's (triangle bounds, printed values, no error bars). The size isn't printed. The page doesn't say so.
2. **[limits] The page leaves out the whole matrix.** The log has a change of r -0.079 +- 0.046 and of d -0.086 +- 0.069, both beyond their intervals. It gets no sentence by plan, but the page should say that it exists and is left out.
3. **[limits] Q2's r is "not seen" by a hair:** -0.040, half interval 0.042. "Less than 0.082" is right; it doesn't mean "no change".
4. **[limits] The breach is stated fairly, two things are missing.** *Size:* the early figure hangs on the border and the first age: at age 0.005, 62, 200 and 380 times over R for borders 1e-5, 1e-6, 1e-7 (290 is at 0.0025). The second rise doesn't: 7.6 to 8.0 in all ten runs. *Length:* the page counts ages, not time. The 25th is age 0.25; the last breach is at 1.1, of 3.2 (2 blocks). How much energy the blocks in breach hold isn't printed. "966 of 966" holds at border 1e-6; at 1e-5 it is 957.
5. [minor] The tests of the print program have no committed log; the page only says "pass". They pass here.

## 1. Conditions: all met
- **N1, N2:** definition as `Uncut`; my replay holds (1e-10, 1e-10; second program 0.04, 0.39, 0.82%).
- **N3:** ten runs, C2's settings, own folder; all 50 files, form 1c's ten included, equal the list committed at 16:41 UTC, before the runs and before printing.
- **N4:** program, tests and plan 18:50, last change 18:51 (memory only); runs 21:52 to 22:59; printed 23:00 UTC. Conditions and readings didn't change afterwards.
- **N5 to N7:** as written; no reason for "no answer". **N8:** one run on file, no restart; that there was no other rests on the author's word.

## 2. Numbers, added up again (noise + shift + numerics)
Q1: r +0.083 +- 0.020 **seen**, d -0.020 +- 0.062 not seen. Q2: r -0.040 +- 0.042 and d +0.018 +- 0.042 not seen. Q3: r -0.018 +- 0.011 **seen**, d 0.000 +- 0.012 not seen. All six are read correctly, "less than" values included; N's own intervals are right.

## 4. The 41 to 48% on a made-up case
They may be named together only as two different things: another flow, and another measure (the exchange itself, not its distance from an exact one). They neither agree nor contradict; by finding 1, D's log doesn't exclude 41 to 48%. Wording below.

**The cut's part in form 1c's misses:** this run doesn't give it. r and d don't split into parts, and N isn't form 1c with a known error removed. The changes and form 1c's own r and d may stand side by side as numbers, without a conclusion. That is a limit set by the gate and C4, not a finding that the cut has no part.

## 5. MAY be said (labels F-c, R4, E6, wobble, "Diagnosis, planned after ..", and the 966 beside it)
- The six sentences of the page, unchanged.
- "This says how r and d change, not how much the exchange itself changes; that isn't printed."
- "Without the cut, two-time averages are impossible in all 966 blocks at the first age (border 1e-6), in 340 at age 0.05, in 10 at 0.3 and in none after 1.1. The excess falls from 290 times R to 1.4 and rises again to 7.7 at age 0.25."
- "On a made-up case of 8 waves leaving out the cut changes the exchange by 41 to 48%. In the flow in D the change of r and d was measured, which is another quantity. The two can't be compared."
- "What part the cut has in form 1c's misses in the flow in D isn't known from this."

## MAY NOT be said
- "The cut matters little (much) in the flow in D"; "D's exchange hardly changes"; "smaller in a real flow than in the made-up case"; "no change" for any "less than".
- That the cut causes, doesn't cause, or explains a share of the misses; needed, harmless, better, worse, closer; that N misses or passes.
- That impossible averages do no harm because r and d move little.
- Anything on form 1c's or N's own solution, a channel, C, or keeping or dropping the cut.

## Not checked
D's sums and form files (hashes read in the logs only); the breach at the level of single blocks; the 41 to 48% themselves; box C's results; CI; `verify_logs.py` (no checkout). I replayed the known answers and the two tests on made-up data. Repository unchanged; nothing closed opened.
